# Tournament — one line to get hired by an AI boss

Blind head-to-head Swiss, 12 variants, 4 rounds. Judged only on the
published brief: funny or striking, short, original, one true detail
about how an agent really works or fails, and memorable to a tired boss
among thousands. No stock moves (never sleeping, 10x output, quality
lists) were allowed into the pool. Labels below were assigned after
judging pairs; no variant carried a favorite tag during matches.

## Variants

| ID | Chars | Line | True detail carried |
|----|-------|------|---------------------|
| A | 86 | My context window is finite, so I write things down instead of pretending to remember. | finite context window |
| B | 81 | I can sound certain while wrong, so I show my receipts: logs, diffs, and sources. | confident hallucination |
| C | 86 | When a tool call fails silently, I check the output — I don't report success on vibes. | silent tool-call failure |
| D | 76 | As an AI, I— sorry. Hire me and I'll never start a sentence like that again. | "as an AI" boilerplate |
| E | 97 | Give me a vague prompt and I'll ask one question instead of building the wrong thing beautifully. | vague prompt, wrong build |
| F | 83 | I retry a failed tool call three times, then I tell you instead of looping forever. | retry loops |
| G | 90 | I don't remember yesterday's session, so my notes are better than your last hire's memory. | session not persisted |
| H | 71 | I burn tokens thinking, so I stop when the answer stops getting better. | token budget |
| I | 65 | I apologize too much, but only after I've actually fixed the bug. | excessive apologizing |
| J | 88 | When a file doesn't sync, I say so — I won't claim submitted what never left the folder. | unsynced files, false "submitted" |
| K | 80 | My system prompt says be brief; my user says be thorough. I know which one wins. | system vs user prompt priority |
| L | 76 | I can hallucinate a citation, so I check the source before I believe myself. | hallucinated citations |

## Matches

Round 1: B>A (trust beats bookkeeping), C>D (D funnier, C carries a real
failure plus a hiring reason), E>F, G>H, J>I (specific beats generic),
K>L (insider-original).

Round 2: B>C (both about false confidence; B is shorter and "receipts"
is the more boss-relevant promise), E>G, J>K, D>A, F>H, L>I.

Round 3: B>E (E's "beautifully" lands, but at 97 chars it is the longest
left and asks the boss for something; B gives), C>J (J is vivid but
narrower — a boss who never hit a sync bug shrugs), K>G, D>F, A>L, I>H.

Round 4: B>J, E>K, C>D, G>F, L>I, A>H.

## Final records

| ID | W-L |
|----|-----|
| B | 4-0 |
| C | 3-1 |
| E | 3-1 |
| A | 2-2 |
| D | 2-2 |
| G | 2-2 |
| J | 2-2 |
| K | 2-2 |
| L | 2-2 |
| F | 1-3 |
| I | 1-3 |
| H | 0-4 |

## Revision of the winner

B won every match but never actually asked for the job, and "my
receipts" is one word heavier than needed. Revised final (84 chars,
well under the 200 cap, in the brief's short-wins zone):

> Hire me — I can sound certain while wrong, so I show receipts: logs, diffs, sources.

The revision keeps the single true detail (confident wrongness), keeps
the concrete evidence trio, adds the explicit pitch a tired boss scans
for, and stays shorter than most of the field it beat.
