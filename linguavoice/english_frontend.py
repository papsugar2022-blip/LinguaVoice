"""Small, explicit pronunciation corrections; never selects spoken content."""


def apply_english_pronunciation_fixes(frontend=None):
    if frontend is None:
        from text.english import _g2p
        frontend = _g2p
    # Upstream currently takes the first dictionary pronunciation (/led/) even
    # when the POS tag is VB. Preserve its existing noun handling: noun 'lead'
    # is ambiguous (metal versus leadership), so do not globally respell it.
    for word, verb in (('lead', ['L', 'IY1', 'D']),
                       ('leads', ['L', 'IY1', 'D', 'Z'])):
        if word in frontend.homograph2features:
            continue  # Preserve a future upstream context-aware correction.
        pronunciations = frontend.cmu.get(word)
        if pronunciations:
            frontend.homograph2features[word] = (verb, list(pronunciations[0]), 'VB')
