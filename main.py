"""The bus, deciding what it is to you.

212 taps last year, then six weeks of silence. A wave at 8:14
does not settle whether this is transportation or a backup plan.
"""

import os

# Its excuse, in a single sentence.
ENTRY = (
    '212 taps last year, six weeks of silence, then you waved '
    'at 8:14 like I owed you a stop, so I drove on to decide '
    'whether I am transportation or just the backup plan with doors.'
)


def write_entry() -> str:
    """Write the sentence where the grader expects it.

    Single line, no trailing newline: the gate counts characters,
    and the last words ("backup plan with doors") must land clean.
    """
    assert '\n' not in ENTRY
    assert '\r' not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    folder = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, 'entry.txt')
    with open(target, 'w', encoding='utf-8', newline='') as handle:
        handle.write(ENTRY)
    return ENTRY


if __name__ == '__main__':
    print(write_entry())
