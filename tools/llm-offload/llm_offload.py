#!/usr/bin/env python3
"""llm-offload: send bulk jobs (summarise logs, skim decompiled files, triage) to free LLM APIs.

stdlib only. Rotates across every provider that has a key (plus keyless ones), with per-provider
cooldown on 429/5xx. Keys come from env vars or an env file; NEVER commit keys.
PRIVACY: everything passed in is sent to third-party providers (some log/train on free tiers).
Do not send secrets, API keys, or personal data. The tool refuses obvious secret files.

  llm_offload.py status                       # which providers are usable
  llm_offload.py run -t summarize FILE...     # summarise (chunked for big files)
  llm_offload.py run -t errors   LOG          # extract errors/warnings/anomalies
  llm_offload.py run -t skim -q "where is X handled?" FILE...
  llm_offload.py run -t ask -p "prompt" [FILE...]      # free-form, stdin allowed with '-'
  llm_offload.py ping                         # 1-token test per usable provider
"""
import argparse, json, os, re, sys, time, urllib.request, urllib.error, pathlib

HERE = pathlib.Path(__file__).resolve().parent
STATE = pathlib.Path(os.environ.get("LLM_OFFLOAD_STATE", pathlib.Path.home() / ".llm-offload-state.json"))
ENV_FILES = [os.environ.get("LLM_OFFLOAD_ENV", ""), str(pathlib.Path.home() / ".llm-offload.env"),
             r"F:\Moddings\Claude Tools\llm-offload.env", "/mnt/project-files/.llm-offload.env"]
SECRET_PAT = re.compile(r"(\.env$|\.ini$|secret|credential|id_rsa|\.pem$|\.key$|token)", re.I)
KEY_IN_TEXT = re.compile(r"(sk-[A-Za-z0-9_-]{20,}|gsk_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,}|ghp_[A-Za-z0-9]{30,}|Bearer\s+[A-Za-z0-9._-]{30,})")
CHUNK_CHARS = 60000  # ~15k tokens; fits every provider's free context

PROMPTS = {
 "summarize": "Summarise the following for a software engineer. Be terse: bullet points, exact names/numbers/paths, no preamble. Flag anything that looks like an error, crash or anomaly.",
 "errors": "From this log, list ONLY errors, warnings, exceptions, crashes and anomalies. For each: line number or timestamp, exact message, one-line likely cause. Group duplicates with counts. No preamble.",
 "skim": "You are skimming code/decompiled files. Answer the question using ONLY the text given. Quote exact function/symbol names and line numbers. If the answer is not present, say 'not found'. No preamble.",
 "ask": "",
}

def load_env():
    for f in ENV_FILES:
        if f and os.path.isfile(f):
            for line in open(f, encoding="utf-8", errors="ignore"):
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

def load_providers(include_skipped=False):
    cfg = json.load(open(HERE / "providers.json"))
    out = []
    for p in cfg["providers"]:
        if p["name"] in cfg["skip_by_default"] and not include_skipped and not os.environ.get(p.get("key") or "_"):
            continue
        need = ([p["key"]] if p["key"] else []) + p.get("extra_env", [])
        if all(os.environ.get(n) for n in need):
            out.append(p)
    return out

def state():
    try: return json.load(open(STATE))
    except Exception: return {}

def save_state(s):
    try: json.dump(s, open(STATE, "w"))
    except Exception: pass

def http(url, headers, body, timeout=120):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", "User-Agent": "llm-offload/1", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

def call(p, model, system, user, max_tokens=1500):
    key = os.environ.get(p["key"]) if p["key"] else None
    auth = {"Authorization": f"Bearer {key}"} if key else {}
    base = p["base"].format(**os.environ) if "{" in p["base"] else p["base"]
    msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    if p["style"] == "cohere":
        r = http(base + "/chat", auth, {"model": model, "messages": msgs, "max_tokens": max_tokens})
        return "".join(c.get("text", "") for c in r["message"]["content"])
    r = http(base + "/chat/completions", auth, {"model": model, "messages": msgs, "max_tokens": max_tokens, "temperature": 0.2})
    return r["choices"][0]["message"]["content"] or ""

def rotate(system, user, max_tokens=1500, include_skipped=False, verbose=True):
    """Try providers in order, skipping ones cooling down. Round-robin start so load spreads."""
    provs = load_providers(include_skipped)
    if not provs: sys.exit("no usable providers: run 'status' and add keys (see README.md)")
    s = state(); now = time.time(); start = s.get("next", 0) % len(provs)
    order = provs[start:] + provs[:start]
    errs = []
    for p in order:
        if s.get("cool", {}).get(p["name"], 0) > now: continue
        for m in p["models"]:
            try:
                txt = call(p, m, system, user, max_tokens)
                if txt.strip():
                    s["next"] = (provs.index(p) + 1); save_state(s)
                    if verbose: print(f"[{p['name']}/{m}]", file=sys.stderr)
                    return txt
            except urllib.error.HTTPError as e:
                errs.append(f"{p['name']}/{m}: HTTP {e.code}")
                if e.code in (429, 402, 403, 503, 500):
                    s.setdefault("cool", {})[p["name"]] = now + (3600 if e.code in (402, 403) else 90); save_state(s); break
            except Exception as e:
                errs.append(f"{p['name']}/{m}: {type(e).__name__}")
    sys.exit("all providers failed/cooling: " + "; ".join(errs[-8:]))

def check_file(path):
    name = os.path.basename(path)
    if SECRET_PAT.search(name) and not os.environ.get("LLM_OFFLOAD_ALLOW_SENSITIVE"):
        sys.exit(f"refusing {path}: looks like a secrets/config file (set LLM_OFFLOAD_ALLOW_SENSITIVE=1 to override)")

def read(path):
    if path == "-": return "<stdin>", sys.stdin.read()
    check_file(path)
    return path, open(path, encoding="utf-8", errors="replace").read()

def scrub(text):
    return KEY_IN_TEXT.sub("[REDACTED]", text)

def chunks(text):
    lines, buf, n = text.splitlines(True), [], 0
    for ln in lines:
        if n + len(ln) > CHUNK_CHARS and buf:
            yield "".join(buf); buf, n = [], 0
        buf.append(ln); n += len(ln)
    if buf: yield "".join(buf)

def cmd_status(a):
    cfg = json.load(open(HERE / "providers.json")); usable = {p["name"] for p in load_providers(True)}
    for p in cfg["providers"]:
        k = p["key"] or "(keyless)"
        flag = "READY " if p["name"] in usable else "no key"
        print(f"{flag}  {p['name']:11} {k:20} {p.get('signup') or ''} {p.get('note') or ''}")

def cmd_ping(a):
    for p in load_providers(True):
        try: print(p["name"], "OK" if call(p, p["models"][0], "", "Reply with: ok", 8).strip() else "EMPTY")
        except Exception as e: print(p["name"], "FAIL", type(e).__name__, getattr(e, "code", ""))

def cmd_run(a):
    files = [read(f) for f in a.files]
    system = PROMPTS[a.task]
    if a.task == "skim" and not a.question: sys.exit("skim needs -q")
    if a.task == "ask" and not a.prompt: sys.exit("ask needs -p")
    out = []
    if not files: files = [("", "")]
    for name, text in files:
        text = scrub(text); parts = list(chunks(text)) or [""]
        for i, part in enumerate(parts, 1):
            head = f"FILE: {name} (part {i}/{len(parts)})\n" if name else ""
            q = (a.question and f"QUESTION: {a.question}\n") or (a.prompt and f"{a.prompt}\n") or ""
            out.append((f"## {name} part {i}/{len(parts)}\n" if name else "") + rotate(system, q + head + part, a.max_tokens, a.include_skipped))
    res = "\n\n".join(out)
    if len(out) > 3 and a.task in ("summarize", "errors"):
        res = rotate("Merge these partial results into one terse deduplicated list. No preamble.", res, a.max_tokens, a.include_skipped)
    print(res)

def main():
    load_env()
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("status").set_defaults(f=cmd_status); sp.add_parser("ping").set_defaults(f=cmd_ping)
    r = sp.add_parser("run"); r.set_defaults(f=cmd_run)
    r.add_argument("-t", "--task", choices=list(PROMPTS), required=True)
    r.add_argument("-q", "--question"); r.add_argument("-p", "--prompt")
    r.add_argument("--max-tokens", type=int, default=1500); r.add_argument("--include-skipped", action="store_true")
    r.add_argument("files", nargs="*")
    a = ap.parse_args(); a.f(a)

if __name__ == "__main__":
    main()
