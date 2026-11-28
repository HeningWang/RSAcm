# World-knowledge ratings for the running example: prompt and items (draft v1, 2026-11-28)

Author decision 2026-11-28: Claude Opus 5.5 with the German prompt. The German prompt and the items, including the three alternatives for item 8, are in `modeling/world_knowledge/` (`rate_items.py`, `items.json`). The English prompt below is the reference translation.

Purpose: the running example places real sentences in the space spanned by world knowledge about *p*.
A language model rates each proposition, so that we do not choose these values ourselves.
The model's reasoning parameters (α, λ, costs) are not rated; predictions are shown as the share of sampled parameter settings in which *ja* beats a bare assertion.

## Design choices

- The language model sees only the proposition and a short description of the situation. It never sees *ja*, the other markers, the listener's previous turn or any theory, so the ratings cannot encode an acceptability judgement.
- The listener's previous turn (asked about *p*, asserted not-*p*, said nothing) is a manipulated context factor in the model, not world knowledge, so it is not rated.
- Four quantities, each on a 0–1 scale with verbal anchors. They map one-to-one onto model inputs.
- Each item is rated 10 times with Claude Opus 5.5 at its default sampling (current models no longer accept a temperature setting). We use the mean and keep the spread as the language model's uncertainty.
- Pilot status: the ratings are uncalibrated until compared with human norming.

## Prompt

```text
You will read a statement and a short description of a situation in which one person says it to another.
Answer four questions about the statement and the listener. Do not judge how well the statement is worded.

Situation: {situation}
Statement (said by the speaker to the listener): "{proposition}"

Q1 (known). How likely is it that the listener already knows whether the statement is true, from their own experience or evidence, before the speaker says it?
0 = the listener certainly has no knowledge of it; 0.5 = equally likely as not; 1 = the listener certainly already knows it.

Q2 (disputability). How far can reasonable, well-informed people disagree about whether the statement is true?
0 = no room for disagreement (a plain fact that anyone in a position to know would confirm); 0.5 = informed people often disagree; 1 = it is purely a matter of opinion or taste.

Q3 (listener's acceptance). Before the speaker says anything, how strongly would a typical person in the listener's position believe the statement?
0 = they would firmly believe it is false; 0.5 = they would have no leaning either way; 1 = they would firmly believe it is true.

Q4 (public acceptance). How widely is the statement accepted as true among adults in Germany in general?
0 = almost nobody accepts it; 0.5 = opinion is evenly split, or most people have no view; 1 = almost everybody accepts it.

Answer only with JSON:
{"known": <number>, "disputability": <number>, "listener_acceptance": <number>, "public_acceptance": <number>, "reason": "<one sentence>"}
```

Mapping to the model: Q1 → `known` (prior mean of the listener's own evidence e_L), Q2 → disputability d, Q3 → local group mean m, Q4 → public acceptance π.

## Items

Literature examples keep their original wording without the particle.
The cell column says where we expect the item to fall; the ratings decide where it actually falls.

| # | Proposition (without *ja*) | Situation given to the language model | Source | Expected cell |
|---|---|---|---|---|
| 1 | *Wir haben gesagt, dass wir hingehen.* 'We said that we would go.' | Two partners talking at home about a party they were both invited to. | Kaufmann & Kaufmann 2012 | known high, d low: redundancy |
| 2 | *Berlin ist die Hauptstadt von Deutschland.* 'Berlin is the capital of Germany.' | Two adult colleagues talking at work in Germany. | constructed, general knowledge | known high, d low: redundancy |
| 3 | *Cedrick hat vor fünf Jahren Didi geheiratet.* 'Cedrick married Didi five years ago.' | Two old friends meet; the listener has not heard from Cedrick, a former schoolmate, for ten years. | Viesel 2015 | known low, d low: news |
| 4 | *Maria ist beim Yoga.* 'Maria is at yoga.' | A flatmate tells a visitor why Maria, another flatmate, is not at home. | Döring 2016 | known low, d low: news, *Woher?* |
| 5 | *Gesüßter Mate-Tee schmeckt scheußlich.* 'Sweetened mate tea tastes awful.' | Two acquaintances talking about drinks. | after Grosz 2021 | d high (taste): question vs assertion contrast |
| 6 | *Impfungen sind sicher und wirksam.* 'Vaccinations are safe and effective.' | A speaker at a public information event talks to a member of the audience. | our Exp 1–2 | d medium, public acceptance high: persuasion |
| 7 | *Rauchen schadet der Gesundheit.* 'Smoking harms your health.' | Two adult colleagues talking at work in Germany. | constructed | d low, acceptance high: pair with 8 |
| 8 | *Ein Glas Rotwein am Tag ist gut für das Herz.* 'A glass of red wine a day is good for the heart.' | Two adult colleagues talking at work in Germany. | constructed | d higher at similar acceptance: commitment vs use-condition |
| 9 | *Ich habe eine Tochter.* 'I have a daughter.' | A young father talks to a passer-by in the street. | Zimmermann 2011 | out of scope (discourse role, Viesel 2015); boundary case |

Items 7 and 8 are candidates for the disputability contrast. The contrast needs two propositions with similar listener and public acceptance but different disputability; if the ratings do not match acceptance, we replace item 8 from a short list of alternatives (*Kaffee ist gesund*, *Homeoffice macht produktiver*, *Bio-Lebensmittel sind gesünder*).

## Open questions for the author

1. Language model: Claude via the API now as a pilot, or Qwen on CSP as in sub12, so that the same model can later be calibrated?
2. German or English prompt: the propositions are German; a German prompt may give ratings closer to German norming.
3. Item 9 is outside the model's scope. Keep it on the map as a visible boundary, or leave it out?
