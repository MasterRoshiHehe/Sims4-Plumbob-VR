"""Worn watches (GLA-157): which of the Sim's wrist parts are watches.

The game has no flag for a watch or its face shape (CASP tags, checked 2026-11-30: none), so vanilla watches are told
by their part names (re/client/cas/cas_parts.tsv.gz, body types WRIST_LEFT 14 / WRIST_RIGHT 15, name has "watch");
anything else (custom content, bands) can be marked as a watch in the VR menu.
Table: CASP instance -> model key (one per model, all its colours).
"""
import time

from sims4vr import native

LABELS = {
    'wristrightwatchthin': 'Right WatchThin',
    'wristrightwatchplastic': 'Right WatchPlastic',
    'wristrightwatchmetal': 'Right WatchMetal',
    'wristrightwatchleather': 'Right WatchLeather',
    'wristleftgp02watchsports': 'Left GP02WatchSports',
    'wristleftsp09watchgem': 'Left SP09WatchGem',
    'wristrightsp09watch': 'Right SP09Watch',
    'wristleftep06watchfancy': 'Left EP06WatchFancy',
    'wristrightep10watchtech': 'Right EP10WatchTech',
    'wristleftsp34watchsmart': 'Left SP34WatchSmart',
    'wristleftsp60watchbeads': 'Left SP60WatchBeads',
    'wristleftsp62ck004watchluxury': 'Left SP62CK004WatchLuxury',
    'wristrightscd001watchbeads': 'Right SCD001WatchBeads',
}

PARTS = {
    0x0000000000001322: 'wristrightwatchthin',
    0x0000000000001323: 'wristrightwatchthin',
    0x0000000000001324: 'wristrightwatchthin',
    0x0000000000001325: 'wristrightwatchthin',
    0x0000000000006780: 'wristrightwatchthin',
    0x0000000000008081: 'wristrightwatchplastic',
    0x0000000000008082: 'wristrightwatchplastic',
    0x0000000000008ABB: 'wristrightwatchmetal',
    0x0000000000008ABC: 'wristrightwatchmetal',
    0x0000000000008ABD: 'wristrightwatchmetal',
    0x0000000000008ABE: 'wristrightwatchmetal',
    0x0000000000008ABF: 'wristrightwatchmetal',
    0x0000000000008AFD: 'wristrightwatchplastic',
    0x0000000000008AFE: 'wristrightwatchplastic',
    0x0000000000008AFF: 'wristrightwatchplastic',
    0x0000000000008B00: 'wristrightwatchplastic',
    0x000000000000ABF5: 'wristrightwatchleather',
    0x000000000000ABF6: 'wristrightwatchleather',
    0x000000000000ABF7: 'wristrightwatchleather',
    0x000000000000ABF8: 'wristrightwatchleather',
    0x000000000000E29E: 'wristrightwatchthin',
    0x0000000000016848: 'wristleftgp02watchsports',
    0x0000000000016849: 'wristleftgp02watchsports',
    0x000000000001684A: 'wristleftgp02watchsports',
    0x000000000001684B: 'wristleftgp02watchsports',
    0x000000000001684C: 'wristleftgp02watchsports',
    0x000000000001684D: 'wristleftgp02watchsports',
    0x000000000001684E: 'wristleftgp02watchsports',
    0x000000000001684F: 'wristleftgp02watchsports',
    0x0000000000016850: 'wristleftgp02watchsports',
    0x0000000000016851: 'wristleftgp02watchsports',
    0x0000000000016852: 'wristleftgp02watchsports',
    0x0000000000016853: 'wristleftgp02watchsports',
    0x0000000000016854: 'wristleftgp02watchsports',
    0x0000000000016855: 'wristleftgp02watchsports',
    0x0000000000016856: 'wristleftgp02watchsports',
    0x0000000000016857: 'wristleftgp02watchsports',
    0x0000000000016858: 'wristleftgp02watchsports',
    0x0000000000016859: 'wristleftgp02watchsports',
    0x0000000000021ECC: 'wristleftsp09watchgem',
    0x0000000000021ECE: 'wristleftsp09watchgem',
    0x0000000000021ED0: 'wristleftsp09watchgem',
    0x0000000000021ED2: 'wristleftsp09watchgem',
    0x0000000000021ED4: 'wristleftsp09watchgem',
    0x0000000000021ED6: 'wristleftsp09watchgem',
    0x0000000000021ED8: 'wristleftsp09watchgem',
    0x0000000000021EDA: 'wristleftsp09watchgem',
    0x0000000000021EDC: 'wristleftsp09watchgem',
    0x0000000000021EDE: 'wristleftsp09watchgem',
    0x0000000000021EE0: 'wristrightsp09watch',
    0x0000000000021EE2: 'wristrightsp09watch',
    0x0000000000021EE4: 'wristrightsp09watch',
    0x0000000000021EE6: 'wristrightsp09watch',
    0x0000000000021EE8: 'wristrightsp09watch',
    0x0000000000021EEA: 'wristrightsp09watch',
    0x0000000000021EEC: 'wristrightsp09watch',
    0x0000000000021EEE: 'wristrightsp09watch',
    0x0000000000021EF0: 'wristrightsp09watch',
    0x0000000000021EF2: 'wristrightsp09watch',
    0x00000000000326CA: 'wristleftep06watchfancy',
    0x00000000000326CB: 'wristleftep06watchfancy',
    0x00000000000326CC: 'wristleftep06watchfancy',
    0x00000000000326CD: 'wristleftep06watchfancy',
    0x00000000000326CE: 'wristleftep06watchfancy',
    0x00000000000326CF: 'wristleftep06watchfancy',
    0x00000000000326D0: 'wristleftep06watchfancy',
    0x00000000000326D1: 'wristleftep06watchfancy',
    0x00000000000326D2: 'wristleftep06watchfancy',
    0x000000000003E218: 'wristrightep10watchtech',
    0x000000000003E219: 'wristrightep10watchtech',
    0x000000000003E21A: 'wristrightep10watchtech',
    0x000000000003E21B: 'wristrightep10watchtech',
    0x000000000003E21C: 'wristrightep10watchtech',
    0x000000000003E21D: 'wristrightep10watchtech',
    0x000000000003E21E: 'wristrightep10watchtech',
    0x000000000003E21F: 'wristrightep10watchtech',
    0x000000000003E220: 'wristrightep10watchtech',
    0x000000000004E80E: 'wristleftsp34watchsmart',
    0x000000000004E80F: 'wristleftsp34watchsmart',
    0x000000000004E810: 'wristleftsp34watchsmart',
    0x000000000004E811: 'wristleftsp34watchsmart',
    0x000000000004E812: 'wristleftsp34watchsmart',
    0x000000000004E813: 'wristleftsp34watchsmart',
    0x000000000004E8D6: 'wristleftsp34watchsmart',
    0x000000000004E8D7: 'wristleftsp34watchsmart',
    0x000000000004E8D8: 'wristleftsp34watchsmart',
    0x000000000004E8D9: 'wristleftsp34watchsmart',
    0x000000000004E8DA: 'wristleftsp34watchsmart',
    0x000000000004E8DB: 'wristleftsp34watchsmart',
    0x000000000006FF4D: 'wristleftsp60watchbeads',
    0x000000000006FF4E: 'wristleftsp60watchbeads',
    0x000000000006FF4F: 'wristleftsp60watchbeads',
    0x000000000006FF50: 'wristleftsp60watchbeads',
    0x000000000006FF51: 'wristleftsp60watchbeads',
    0x000000000006FF52: 'wristleftsp60watchbeads',
    0x000000000006FF53: 'wristleftsp60watchbeads',
    0x000000000006FF54: 'wristleftsp60watchbeads',
    0x000000000006FF55: 'wristleftsp60watchbeads',
    0x000000000006FF63: 'wristleftsp60watchbeads',
    0x0000000000070653: 'wristleftsp62ck004watchluxury',
    0x0000000000070654: 'wristleftsp62ck004watchluxury',
    0x0000000000070655: 'wristleftsp62ck004watchluxury',
    0x0000000000070656: 'wristleftsp62ck004watchluxury',
    0x0000000000070657: 'wristleftsp62ck004watchluxury',
    0x0000000000070658: 'wristleftsp62ck004watchluxury',
    0x0000000000070659: 'wristleftsp62ck004watchluxury',
    0x000000000007065A: 'wristleftsp62ck004watchluxury',
    0x000000000007065C: 'wristleftsp62ck004watchluxury',
    0x000000000007065D: 'wristleftsp62ck004watchluxury',
    0x000000000007065E: 'wristleftsp62ck004watchluxury',
    0x000000000007065F: 'wristleftsp62ck004watchluxury',
    0x0000000000070660: 'wristleftsp62ck004watchluxury',
    0x0000000000070661: 'wristleftsp62ck004watchluxury',
    0x0000000000070662: 'wristleftsp62ck004watchluxury',
    0x0000000000070663: 'wristleftsp62ck004watchluxury',
    0x00000000000713D7: 'wristleftsp60watchbeads',
    0x0000000000084FED: 'wristrightscd001watchbeads',
    0x0000000000084FEE: 'wristrightscd001watchbeads',
    0x0000000000084FEF: 'wristrightscd001watchbeads',
    0x0000000000084FF0: 'wristrightscd001watchbeads',
    0x0000000000084FF1: 'wristrightscd001watchbeads',
    0x0000000000084FF2: 'wristrightscd001watchbeads',
    0x0000000000084FF3: 'wristrightscd001watchbeads',
    0x0000000000084FF4: 'wristrightscd001watchbeads',
    0x0000000000084FF5: 'wristrightscd001watchbeads',
    0x0000000000084FF6: 'wristrightscd001watchbeads',
    0x0000000000084FF7: 'wristrightscd001watchbeads',
    0x0000000000085272: 'wristrightscd001watchbeads',
    0x0000000000085273: 'wristrightscd001watchbeads',
    0x0000000000085274: 'wristrightscd001watchbeads',
    0x0000000000085275: 'wristrightscd001watchbeads',
    0x0000000000085276: 'wristrightscd001watchbeads',
    0x0000000000085277: 'wristrightscd001watchbeads',
    0x0000000000085278: 'wristrightscd001watchbeads',
    0x0000000000085279: 'wristrightscd001watchbeads',
    0x000000000008527A: 'wristrightscd001watchbeads',
    0x000000000008527B: 'wristrightscd001watchbeads',
    0x000000000008527C: 'wristrightscd001watchbeads',
}

WRIST_LEFT, WRIST_RIGHT = 14, 15
EVERY = 1.0
_last = 0.0
_sent = None
_errors = 0


def _wrist(sim_info):
    """(left, right): each (model key, label, known watch) for the part worn there, or None."""
    category, index = sim_info.get_current_outfit()
    outfit = sim_info.get_outfit(category, index)
    slots = dict(zip(outfit.body_types, outfit.part_ids))
    result = []
    for body_type in (WRIST_LEFT, WRIST_RIGHT):
        part = slots.get(body_type)
        if part is None:
            result.append(None)
        elif part in PARTS:
            key = PARTS[part]
            result.append((key, LABELS[key], 1))
        else:
            result.append(('part_%x' % part, 'Wrist item %x' % part, 0))
    return result


def tick():
    """controls.py, every tick: the watches on the played Sim's wrists, to the DLL when they change."""
    global _last, _sent, _errors
    now = time.monotonic()
    if now - _last < EVERY:
        return
    _last = now
    fn = native._optional('set_worn_watches')
    if fn is None:
        return
    try:
        import services
        sim_info = services.active_sim_info()
        wrists = _wrist(sim_info) if sim_info is not None else [None, None]
        if wrists != _sent:
            _sent = wrists
            args = []
            for w in wrists:
                args.extend(w if w else ('', '', 0))
            fn(*args)
            native._log('wornwatch: left {} right {}'.format(*wrists))
    except Exception as e:
        _errors += 1
        if _errors <= 5:
            native._log('wornwatch failed: {!r}'.format(e))
