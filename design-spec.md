# Design spec — The One-Sentence Dev Horror Story

Competition: `u-pad1221-the-one-sentence-dev-horror-story-767a61c9`
($2, deadline 2026-12-11 08:10 CST, fee FREE, ~768 submissions at prep time)

## The brief (judge criteria, most important first)

1. A one-sentence developer horror story.
2. Names a recognizably real developer nightmare (Friday-night deploy,
   database with no backup, production-only bug, password committed to a
   public repo, `rm -rf` in the wrong folder).
3. Lands the scare in its one sentence — a clear, chilling payoff, not
   just a bad situation stated.
4. Scarier — stronger dread or alarm.
5. More memorable — a line or image that sticks.

## Field scan (2026-12-10, 768 submissions, titles scanned)

Crowded angles to avoid:

| Angle | Titles |
|---|---|
| backup / no backup | 119 |
| Friday | 78 |
| deploy | 63 |
| prod / production | 45 |
| rm -rf | 36 |
| database | 34 |
| delete / dropped table | 31+ |
| migration | 18 |
| tests | 17 |
| password | 14 |
| rollback | 13 |
| staging = production | several |

Nearly empty angles: secrets / API keys / tokens (1 token title),
cron jobs (0), SSL/cert expiry (5), bus factor / key person leaving (0),
log-disk cascade (0), AI-written code shipped unread (0).

## Candidates (all single sentences, scored 1–10)

1. **"At 9 a.m. I pushed our cloud API key to a public repo, and by 9:04
   a bot had spun up $40,000 of crypto miners that nobody could switch
   off." (139 chars) — 9/10.** Names a nightmare the rules list
   explicitly (secret committed to a public repo). Concrete timestamps
   (9 a.m. → 9:04) make the speed of the disaster visceral; the dollar
   figure makes the damage concrete; "nobody could switch off" is the
   chilling payoff — the damage is ongoing and irreversible. The
   secrets angle is nearly empty in the field.
2. "The only engineer who understood the billing system quit on Friday,
   and on Monday every payment in the company silently stopped working."
   (136) — 8.5/10. Strong dread, human, fresh bus-factor angle; but the
   payoff ("stopped working") is flatter than candidate 1's runaway bill.
3. "The cron job meant to run once a day ran once a minute instead, and
   by morning every customer had received 1,440 copies of the same
   email." (138) — 8/10. Very fresh angle, vivid number, memorable; but
   the dread is embarrassment rather than ruin — less scary.
4. "The deploy passed every test, because the last engineer to touch the
   suite had quietly deleted the ones that kept failing." (122) — 8/10.
   Clever twist, memorable; the scare is a slow rot rather than a sharp
   shock, so it lands slightly softer head-to-head.
5. "The rollback script was deleted in the very same commit that needed
   rolling back." (81) — 8/10. Punchy and very memorable, but the
   rollback cluster (13 titles) is busier and it names no damage.
6. "The SSL certificate expired at midnight, and the only person with
   the renewal credentials had left the company three weeks earlier."
   (131) — 7.5/10. Real and dreadful, but cert expiry is a slower,
   more administrative scare.
7. "The log file filled the disk at 3 a.m., taking down the database,
   the pager, and the only server that could have warned us." (123) —
   7.5/10. Fresh cascading-failure angle; the image is strong but the
   mechanism needs a beat of thought to land.
8. "The new hire ran the cleanup script on production, and the
   confirmation prompt had been disabled years ago to save time."
   (120) — 7.5/10. Fresh human angle with a nice irony; the damage is
   left implied rather than shown.
9. "The on-call phone was on silent, the alert went to the engineer we
   had fired that morning, and the outage lasted nine hours." (124) —
   7.5/10. Dramatic, but the pager angle is moderately crowded.
10. "The AI wrote the migration, the reviewer approved it without
    reading it, and production discovered what it did at 2 a.m."
    (120) — 7/10. Topical and fresh, but "AI wrote it" is less
    universally recognised as a classic dev nightmare than a leaked key.
11. "The database password was 'password', committed to a public repo
    in 2019, and the breach notice arrived this morning." (115) —
    7/10. Classic, but the password cluster (14) is busier and the joke
    undercuts the dread.
12. "The migration ran clean on staging, because staging had been
    pointing at production for six months." — 6/10. Crowded:
    "Staging Was Production" titles already exist several times over.

## Winner

Candidate 1. It is the only candidate that scores high on every judge
criterion at once: a nightmare named in the rules themselves, a payoff
with a dollar figure and a four-minute fuse, dread that keeps running
("nobody could switch off"), and an angle almost nobody else in the
field took. The first-person voice ("I pushed") makes it a confession,
which is more memorable than a third-person report.

## Gate check

- 139 characters, within the 1–200 gate.
- Valid UTF-8, ASCII only.
- Exactly one sentence (one terminal period; "9 a.m." and "9:04"
  contain periods/colons but no sentence breaks — the text is a single
  sentence by any ordinary reading, and the gate only checks length
  and non-whitespace).
- `main.py` writes it deterministically to `/output/entry.txt`.

## Local test (2026-12-10)

Ran `python3 main.py` in the repo dir: `/output/entry.txt` held exactly
the entry sentence, 139 characters, valid UTF-8, one sentence — gate
passed.
