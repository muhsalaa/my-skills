# Card Voice — Plain Language with a Measured Target

Every word the reader sees follows this file: card prose, titles, takeaways, quiz questions and answers, diagram captions, and link labels. Agent-facing text (`notes.md` log headers, `SKILL.md`) does not.

Keep the precise word. Cut the syntax cost. A large vocabulary is not the problem; long sentences, buried subjects, and abstract nouns are.

Sources: ISO 24495-1:2023 *Plain language — Part 1: Governing principles and guidelines* (readers get relevant information, can find it, can understand it, can use it); the US Federal Plain Language Guidelines; Flesch Reading Ease as the measuring instrument.

## Measurable targets

Run `scripts/check-readability.py` on the deck. Every card prose block must pass.

| Measure | Target | Hard limit |
|---|---|---|
| Flesch Reading Ease, per card prose | 55 to 70 | 50 |
| Average sentence length | 12 to 18 words | — |
| Longest sentence | — | 28 words |
| Clauses per sentence | 1 or 2 | 3 |
| Sentences per paragraph | 3 or 4 | 4 |
| Card title | — | 8 words |

Flesch penalizes syllables, so an accurate technical term lowers the score. That is the metric's known blind spot. Keep the term and fix the sentence. Never trade a correct term for a shorter, vaguer one to raise the score.

## Syntax — the real levers

1. **Subject and verb early, and close together.** Move a long qualifier to the end. Write "The compiler rejects the call when `R` is not provided", not "The call, when `R` is not provided, is rejected by the compiler".
2. **One idea per sentence.** Two ideas joined by "and" become two sentences.
3. **Front-load the point.** The first six words carry the claim. Do not open with a qualifier, a date, or "In order to".
4. **Verb, not abstract noun.** Write "the runtime releases the socket", not "the runtime performs a release of the socket".
5. **Active voice by default.** Name the actor. Write "the supervisor stops the child", not "the child is stopped". Use passive only when the actor is unknown or irrelevant.
6. **Given before new.** Start with what the reader already has, then add the new thing. A sentence that opens with an unseen concept costs a re-read.
7. **One referent per pronoun.** If "it" can point to two things, repeat the noun.
8. **Positive form.** Say what happens. A sentence built from two negations costs more than the positive version.
9. **Keep modifiers next to what they modify.** A stray "only" or "not" changes the claim.
10. **Parallel list items.** Same grammatical shape, same order, in every item of one list.

## Vocabulary — precision, not size

1. **Precise over vague.** "Monomorphization" beats "code generation" when monomorphization is what happens. The exact term is the plain choice for an expert reader.
2. **One word, one meaning.** Pick one term per concept and keep it across the whole deck. Record the pick in the deck glossary.
3. **Define once, at first use.** One short clause, then use the term bare for the rest of the deck.
4. **Delete marketing adjectives.** "Powerful", "seamless", "blazing", "elegant", "simple" carry no information. A number or a mechanism replaces them.
5. **No Latin abbreviations.** Write "for example", not "e.g.". Write "that is", not "i.e.". Write "and more", not "etc.".
6. **No idiom, metaphor, or joke.** Write "the cache line holds 64 bytes", not "the cache line grabs a slab of memory".
7. **Expand an abbreviation at first use**, then keep the short form.

## Worked example

Weak — small words, bad syntax:

> Promises are basically a way of handling async stuff, and they'll kind of hide the fact that errors can happen — i.e. you can't tell from the type what might blow up, and it's also not obvious what services it's been wired up with.

Strong — big words, clean syntax:

> A `Promise<User>` records one channel: the success type. Failure stays untyped, so the compiler cannot check it. Dependencies stay implicit, so nothing declares them. `Effect<A, E, R>` records all three channels. `A` holds the result, `E` holds the expected error union, and `R` holds the required services.

Same vocabulary. The second version passes because every sentence carries one idea, the subject sits first, and no clause nests inside another.

## Self-check before you open the browser

1. Run `python3 scripts/check-readability.py decks/<slug>/index.html`.
2. Fix every card below Flesch 50, and every sentence over 28 words.
3. Read each card title alone. Confirm it states the claim.
4. Confirm each technical term appears once with a definition, then bare.
5. Report one line: `Readability: <N> cards, min Flesch <X>, avg sentence <Y> words, <M> fixes`.

A card that fails the target but keeps a necessary term gets a `shortcut:` note in `notes.md`, not a vaguer word.
