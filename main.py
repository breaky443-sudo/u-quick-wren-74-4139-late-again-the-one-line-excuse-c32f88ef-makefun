#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off (make.fun).

Gate: /output/entry.txt, UTF-8, 1-140 chars, one sentence: the
funniest excuse for arriving late. Judge weighs, in order: (1) a
single line giving an excuse for arriving late; (2) a real laugh on
the first read, from a genuine surprise or a sharp turn of phrase,
not a spelled-out pun; (3) plausible: someone walking in late could
actually say it, and the reason holds up at second glance; (4)
fresh and specific, stock traffic/alarm/bus lines twisted new;
(5) the joke lands fast, inside one short sentence.

Candidates scored against that brief:
1. "The elevator held me hostage between floors for twenty minutes,
   and frankly it had some good points." -- BEST: a real, specific
   delay (stuck elevator) with a sharp second-beat turn -- the
   elevator's argument was convincing -- and the laugh lands inside
   one short sentence.
2. "The bus was on time, I was on time, but somehow we were both on
   time in completely different places." -- clean paradox twist on
   the bus trope and fast, but the laugh is a logic puzzle more than
   a turn of phrase.
3. "I got dressed, I got ready, and then my bed staged a peaceful
   protest I couldn't in good conscience break up." -- funny image,
   but 'peaceful protest' is a familiar trope and the excuse is
   openly not plausible.
4. "My alarm clock filed a formal complaint about my snooze habit and
   went on strike this morning." -- fresh twist on the alarm trope,
   but 'filed a formal complaint' is wordy and the laugh is soft.
5. "Traffic was fine; my car and I had a long talk about my life
   choices and we both agreed I needed a slower morning." -- cute,
   but long, and the laugh is a shrug rather than a surprise.
6. "I left on time, but my front door and I got into an argument
   about whether I really needed to go, and it won." -- funny, but
   the door 'winning' is odd at second glance; plausibility wobbles.
7. "I was early, actually -- early for tomorrow. Today I am
   fashionably on time for yesterday's meeting." -- clever wordplay,
   but more quip than excuse; nobody would say it walking in late.
8. "My GPS rerouted me through my own regrets and it took a while to
   get out of there." -- metaphorical; the laugh is soft and it is
   not really an excuse at all.

Revision 1 of the winner: 'between floors' -> 'between the third
and fourth floors': a named, specific place makes the excuse fresher
and more concrete, which is what criterion 4 rewards.
Revision 2: 'and frankly it had' -> 'and frankly, it had': the comma
is the pause that lets the turn land -- the listener hears 'frankly'
and braces for an apology, then gets the elevator's side instead.
Final line: 122 characters, within the 1-140 gate (verified by running).
"""

LINE = (
    "The elevator held me hostage between the third and fourth floors "
    "for twenty minutes, and frankly, it had some good points."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
