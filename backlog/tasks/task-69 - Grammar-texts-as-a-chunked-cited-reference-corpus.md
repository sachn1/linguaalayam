---
id: TASK-69
title: Grammar texts as a chunked, cited reference corpus
status: Proposed
assignee: []
created_date: '2026-12-30T21:03:32Z'
updated_date: '2026-12-31T23:39:10Z'
field_updated_at:
  content: '2026-12-31T23:39:10.203Z'
labels:
  - language
  - data
  - agentic
milestone: m-7
dependencies: []
references:
  - https://books.sayahna.org/ml/pdf/kerala-panineeyam-2.1.pdf
  - https://books.sayahna.org/ml/pdf/kerala-panineeyam-7.2.pdf
  - >-
    https://cdn.iiit.ac.in/cdn/ltrc.iiit.ac.in/icon/2014/proceedings/File71-p164.pdf
  - https://github.com/Devadath/MLP_Word_Segementation
type: spike
ordinal: 69000
workflow_history:
  - at: '2026-12-30T21:03:34Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Ingest open sandhi and samasam grammar texts (PDFs) as a separate reference corpus, chunked so the LLM and the splitter retrieve the relevant rule and cite it. Concerns: Malayalam PDFs often use legacy font encodings (extraction may need OCR), licensing of each source, chunking by rule or section so citations point to the right place, and separate retrieval from the dictionary table.

Source: maintainer idea; sandhi splitter plan.
Overlaps: OCR task; Groundedness eval set; Citation footer.

**Candidate source found (research, Jan 2026): *Kerala Panineeyam* (Kēraḷapāṇinīyam).** Malayalam grammar by A. R. Rajaraja Varma, first published 1917. Digital edition by the Sayahna Foundation (PDF and EPUB, 2017 and 2018), generated from Wikisource and typeset in LaTeX. One file per part and chapter: `https://books.sayahna.org/ml/pdf/kerala-panineeyam-<part>.<chapter>.pdf`.
- Sandhi: volume 2.1, Part 2 chapter 1 "Sandhivibhagam" (24 pages): lopa, agama, dvitva and adesha sandhi, each with worked examples. Volumes 2.2 and 2.3 are probably the rest of Part 2 (word division, root and affix); not opened yet.
- Samasam: volume 7.2, Part 7 chapter 2 "Samasaprakaranam" (12 pages). Volume 7.3 (word derivation) was also fetched.
- Licence: the front matter says Creative Commons Attribution-ShareAlike. Decide what that means for storing and showing excerpts before ingesting.
- Text quality: the PDFs have real Unicode text, so no OCR is needed. As extracted by `pdftotext`, a vowel sign comes before its consonant (for example "േലാപസന്ധി" for ലോപസന്ധി), so the text needs reordering and normalisation before it is chunked or matched against the dictionary. Spelling is 1917-style, with legacy chillu spellings.
- Worked examples in the text that can seed the gold set (TASK-33): മരത്തിൽ = മരം + ഇൽ (inside a word), പൊൽപ്പൂ = പൊൻ + പൂ (between words), മണിയറയിൽ = മണി + അറ + ഇൽ (both).

Related research, not a corpus: Devadath and Kurisinkel, "A Sandhi Splitter for Malayalam" (ICON 2014), with code at github.com/Devadath/MLP_Word_Segementation, and libindic/sandhi-splitter. Quality not checked; useful as a comparison for the splitter slices.

**How the spike is judged.** Run it with a capable agent harness (Claude or another strong LLM, kept provider-neutral) that retrieves rules from the chunked texts and answers with citations. Check how good those citations are: does each cited chunk really support the claim, and does the right rule come back for a given word? Build offline evals for this, and compare retrieval setups on them: multi-querying (several rewrites of one question), RRF to fuse the results, and a ranker or decision model on top. The result decides whether the corpus is worth keeping and how to retrieve from it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Candidate sources listed with licences
- [ ] #2 Extraction quality checked on a sample
- [ ] #3 Chunking scheme and citation format decided
- [ ] #4 Retrieval over the corpus tested on rule questions
- [ ] #5 An agent harness (Claude or another strong LLM) answers rule questions from the chunked texts with citations, and a citation-validity check is written
- [ ] #6 Offline evals compare plain retrieval, multi-querying, RRF fusion and a ranker or decision model, with hit rate and citation validity reported for each
- [ ] #7 Verdict recorded: keep the corpus or not, and which retrieval setup to use
<!-- AC:END -->
