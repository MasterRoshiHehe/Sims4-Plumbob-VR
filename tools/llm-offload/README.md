# llm-offload
Sends bulk text jobs (log summaries, decompiled-file skims, grep triage) to free LLM APIs so Claude tokens go to decisions. Stdlib Python 3, no install.

**Privacy:** input is sent to third-party providers; free tiers may log or train on it. Never send secrets, keys or personal data. Files named like .env/.ini/token/secret are refused; key-shaped strings are redacted.

## Keys
Put `NAME=value` lines in ONE local file (never commit): `%USERPROFILE%\.llm-offload.env` or `F:\Moddings\Claude Tools\llm-offload.env` (or path in `LLM_OFFLOAD_ENV`). Or set env vars (cloud env secrets). `python llm_offload.py status` lists providers, env names, signup links.
Keyless (work with no signup): kilo, llm7, ovh. Rotation: round-robin over providers with keys, 90 s cooldown on 429/5xx, 1 h on 402/403.

## Use
```
python tools/llm-offload/llm_offload.py status
python tools/llm-offload/llm_offload.py run -t errors sims4vr.log
python tools/llm-offload/llm_offload.py run -t summarize big.log
python tools/llm-offload/llm_offload.py run -t skim -q "where is X set?" re/python128/foo.py
cat x | python tools/llm-offload/llm_offload.py run -t ask -p "classify" -
```
Output is a lead, not proof: verify claims in the file (DECOMPILE RULE) before acting.
