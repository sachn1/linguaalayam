# Morphology labels and their limits

LinguAalayam shows short morphology labels next to Malayalam headwords and in the search tip ("mlmorph sees അവൻ as: pronoun"). They come from [mlmorph](https://gitlab.com/smc/mlmorph) 1.4.0, a rule-based analyser. This page says what we show, what we deliberately do not, and where each limit comes from.

**Sources.** [README] is the [mlmorph README](https://gitlab.com/smc/mlmorph). [Blog] is the author's 2017 progress post, ["Towards a Malayalam morphology analyser"](https://thottingal.in/blog/2017/11/26/towards-a-malayalam-morphology-analyser/). [Paper] is Thottingal (2019), ["Finite State Transducer based Morphology analysis for Malayalam Language"](https://aclanthology.org/W19-6801), LoResMT 2019. "Our check" marks something we saw by running mlmorph 1.4.0 ourselves in December 2026; mlmorph does not state it.

## What we show

A label appears only when mlmorph's analysis has **one stem** (a single root, possibly inflected) and starts with a **part of speech we have verified**: noun, proper noun, verb, adjective, adverb, pronoun, conjunction, postposition, interjection, quantifier or numeral.

| Word | Label |
|---|---|
| അവൻ | pronoun |
| രാമൻ | noun, proper noun |
| നിന്ദിക്കുന്നു | present verb of നിന്ദിക്കുക |
| അവന് | dative pronoun of അവൻ |

Anything else gets no label. Showing nothing when unsure is intended.

## What mlmorph itself says

- It splits words into stems, inflections and tense, in both directions (analysis and generation), and applies the sound changes at the joins: `ആൽ + തറ + ഇൽ` becomes `ആൽത്തറയിൽ`. The author reports solving "arbitrary level agglutination with inflection". [Blog]
- It recognised 84% of 50,000 proofread words, but only 45% of 1.4 million Wikipedia words, which include misspellings, foreign words and many names. [Paper §5]
- Coverage "largely depends on lexicon size", and most failures are rare but valid names of people, places, brands and languages. [Paper §3.2, §6]
- Phonological rules, the sound changes where morphemes join, "are still being added". [README, Status]
- One word can have several analyses; "the analysis with less weight is the preferred analysis". [README]
- It uses its own tag schema (87 tags) because no standard exists for Malayalam. [Paper §3.3]

The 2017 post is a progress note ("in development") and the paper is a short system description. mlmorph publishes no list of limitations and no accuracy figure. Its evaluation counts whether a word gets *any* analysis, not whether the preferred analysis is *correct*. [Paper §5]

## Limits, with examples

| Example | What mlmorph returns | Why | Source |
|---|---|---|---|
| ഊ | `ഊ<fw>` ("foreign word") | A word it cannot analyse is echoed back with this tag. | Our check |
| ഇടി | `ഇ<dem>അടി<n>`, as well as the correct `ഇടി<n>` | Its noun model lets a demonstrative precede any noun, so words starting with അ or ഇ can be read as demonstrative + rest. | [Paper §3.1]; the output is our check |
| ആൽത്തറയിൽ | one analysis, `ആൽ<n><adj>തറ<n><locative>`, which is correct | Works as designed: one plausible parse. | [Blog]; our check |
| മഴക്കാലം | one analysis, `മഴ<n><adj>കാലം<n>` (two stems), which is correct | Compounding gives multi-part analyses by design. | [Paper §2]; our check |
| കാലജ്ഞൻ | four analyses with nearly equal weights (271, 271, 273, 275); the correct `കാലം + ജ്ഞൻ` is third | When several parses fit, the ranking cannot be trusted. | Our check; Datuk and Sayahna give the correct split |
| മകൾ | the correct `മകൾ<n>`, and also `മ<np><pl>` (the letter മ as a plural proper noun) | A second, wrong analysis with a valid-looking tag. Cause not established. | Our check |
| മണി | `മണി<n>`, `മണി<eng>` and `മണി<np>` | `<eng>` marks an English loanword, but we cannot tell which reading applies, so we do not show it. | Our check |

Weights only rank the analyses of one word. The paper never mentions them, so we do not treat them as probabilities or compare them across words.

## Where the line is drawn

| | Morphology labels (this page) | Sandhi / samasam splitting |
|---|---|---|
| Question | What kind of word is this, and which form of which root? | How is this word built from parts, and what changes at the joins? |
| Source | mlmorph, single-stem analyses only | candidate splits checked against the dictionary, grammar rules and a judge |
| Shown as | the inline label and search tip | a separate, cited element, only when verified |

A multi-part mlmorph analysis is never shown as a morphology label. mlmorph is a good source of *candidate* splits, since it is reliable when a word has one plausible parse; the splitter will use it, and treat words with several close-weighted parses as unverified.

## Known gaps

- `get_lemma()` still returns the first stem of a compound as its lemma, which affects search ranking. Tracked on the project board.
- Wrong analyses that look structurally valid, such as `മ<np><pl>` for `മകൾ`, are not caught.
