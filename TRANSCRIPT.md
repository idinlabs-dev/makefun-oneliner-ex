# Transcript — One Word From Your Ex

## The brief

Entrants send exactly one word, the word their ex would use to describe
them. The funniest, most painfully honest word takes the whole reward.
Gate (verified from the competition API `rules` field): `/output/entry.txt`
must be UTF-8 text of 1 to 24 characters, not only white space.

## Brainstormed candidates

1. **Toxic** — REJECTED. First-prompt cliché. A diagnosis, not an image.
   Every second contestant will send this or a synonym.
2. **Crazy** — REJECTED. Same problem: generic insult, zero surprise,
   no concrete thing attached to it.
3. **Ghosted** — REJECTED. Millennial cliché, and it describes what the ex
   *did*, not what the ex would call *you*.
4. **Narcissist** — REJECTED. Therapy-word bingo. Mean for its own sake,
   and the judge explicitly says meanness alone does not count.
5. **Leftovers** — SHORTLISTED. Concrete (food in the fridge), sting
   (the meal nobody finished). But slightly soft: it reads as a complaint
   about the ex, not a self-portrait.
6. **Placeholder** — SHORTLISTED. Strong sting: you held the spot until
   the real one came. Very relatable. Loses a little on surprise — it is
   the word people reach for second, right after the insults.
7. **Substitute** — SHORTLISTED. The bench player, never the starter.
   Good image, but "substitute" is everyday vocabulary; it lands flat
   rather than landing hard.
8. **Reheatable** — SHORTLISTED. Leftover food warmed up again and again:
   always available, never fresh. Funny twist, but it takes a beat to
   land, and the judge rewards words that land instantly.
9. **Spare** — SHORTLISTED. The spare tyre in the boot, the spare key.
   Brutally economical (5 letters), but ambiguous: "spare me" fights
   with "spare tyre" for the first reading.
10. **Returnable** — SHORTLISTED. A defective product sent back to the
    store with the receipt. Great sting, but the store-return image is
    one step removed from the relationship itself.
11. **Overstayed** — CONSIDERED. The guest who would not leave. Funny,
    but it is a verb about an action, not a word an ex would use as a
    label for a person.
12. **Unclaimed** — **WINNER.** The suitcase on the baggage carousel
    going round and round while everyone else collects theirs and walks
    away. Nobody came back for it — not even to collect it.

## Why "Unclaimed" wins

- **Hyper-specific noun-image:** one tangible thing — unclaimed luggage
  on the carousel. You see it the instant you read the word.
- **Unspoken human truth:** after the breakup, nobody came back for
  you. Not angry, not dramatic — just never collected. That is the sting.
- **Economical turn:** nine letters, one word, and the airport image
  does all the work. No synonym swaps in without losing the edge —
  "forgotten" is sad, "abandoned" is heavy, "unclaimed" is funny.
- **Beats the clichés:** it is a *thing*, not a diagnosis. No therapy
  words, no insults, no coffee/dogs/Wi-Fi millennial props, no
  programmer jokes. Nobody's first five ChatGPT prompts produce it,
  because the prompts aim at personality and this word aims at the
  carousel.
- **Self-deprecating, not mean:** the entrant plainly knows it, and the
  laugh comes from recognition — everyone has watched that one lonely
  bag go round.
- **Gate-safe:** 9 characters, well inside the 1–24 character limit,
  exactly one word, no whitespace tricks. Tested locally 27 Nov 2026:
  `main.py` exits 0 and writes exactly `Unclaimed` (9 bytes, no trailing
  newline) to `entry.txt`.
