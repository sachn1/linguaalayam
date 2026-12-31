---
id: TASK-37
title: Ingest the Gundert Malayalam-to-English dictionary
status: Proposed
assignee: []
created_date: '2026-12-30T18:01:41Z'
updated_date: '2026-12-31T23:47:04Z'
field_updated_at:
  content: '2026-12-31T23:47:04.619Z'
labels:
  - data
  - language
milestone: m-7
dependencies: []
references:
  - https://ml.wikisource.org/wiki/A_Malayalam_and_English_dictionary
  - https://dsal.uchicago.edu/dictionaries/gundert/
type: feature
ordinal: 37000
workflow_history:
  - at: '2026-12-30T18:01:44Z'
    status: Proposed
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Unblocks three eval intents (`en_from_ml_exact`, `en_from_ml_semantic`, `en_from_manglish`) and real Malayalam-to-English results. Known parsing hazard: column-break word joins.

Source: parked parsing work; ml.wikisource.

**Source and format (research, Jan 2026).** Hermann Gundert, *A Malayalam and English dictionary* (Mangalore, 1872), is transcribed on Malayalam Wikisource as `A Malayalam and English dictionary`. The text sits in the Page namespace (`താൾ:CiXIV68.pdf/<n>`), one page per scan page, body on scan pages 23 to 1104. All four pages sampled (24, 150, 500, 1000) are proofread (quality level 3, user GundertLegacyProject); the rest were not checked. The University of Chicago's DSAL hosts a searchable copy, but offers only a search interface and a front-matter PDF, no data download. Tübingen and Columbia have scans only.

**How it differs from the current corpora**
- Olam and Datuk are three-column TSV (headword, part of speech, definition); Sayahna is XDXF XML with explicit headword and definition elements; Ekkurup is YAML. Gundert is free text: one wiki table cell per page, entries as blank-line-separated paragraphs, lines broken with `<br/>`, no headword or definition markup. The headword is only the first word of a paragraph.
- Each entry holds, in running prose: the headword, Gundert's own transliteration (with Greek letters, e.g. `uδam`), language and source marks (`T.`, `M.`, `Tdbh.`, `C. Te.`), numbered senses, English glosses, quotations with source abbreviations (`RC.`, `Mud.`, `KU.`), cross-references (`=`) and abbreviated repeats of the headword (`വെ'പ്പാത്രം`). Compound words appear as their own paragraphs, not as a field.
- Direction is Malayalam to English, which the current database has no real source for.

**Where the difficulty is**
- Entries run across page breaks: the first paragraph of a page can be the end of the previous page's entry (page 24 starts mid-entry). Pages must be processed in order and stitched.
- Words are broken at line ends. Malayalam words are split with no hyphen (`ഉ<br/>തങ്ങൾ`), English words with a trailing dash. In the four samples there were 10 to 20 such breaks per page, so roughly 10,000 to 20,000 across the book. Each must be joined without a space, but a line end between two words needs a space. This is the "column-break word join" hazard named in the ticket.
- Old orthography: dot reph (`ൎ`, as in `തീൎപ്പാൻ`) and the archaic `ൟ` appear, and `normalise_malayalam` does not handle them, so they would not match modern spellings in search.
- Embedding text: the raw entry would put transliteration, abbreviations and citations into the vector. A cleaned gloss is needed, which means deciding what to strip.
- Homographs: the database allows one entry per source and headword, so repeated headwords must be merged or numbered.
- Size: about 27 paragraphs per page in the samples, so roughly 30,000 paragraphs over 1,082 pages (an estimate from four pages, not a count).
- Fetching: the Wikisource API returned HTTP 429 after a handful of requests. A full fetch needs batched requests with back-off or a dump, then a frozen copy under `data/` (DVC), so ingestion never calls the live site.
- Licence: Wikisource text is under CC BY-SA, and the transcription is by the Tübingen Gundert legacy project. Check both before shipping.

**Rough complexity.** The Sayahna parser is 67 lines of XML handling. This is a new fetcher, a page stitcher, an entry splitter, a line-join step, a text cleaner and a new entry type, plus a hand-checked sample to measure how many entries come out wrong. I would call it several times the effort of the Sayahna parser, with most of the risk in data quality, not code.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Parser and corpus config added
- [ ] #2 Blocked eval intents enabled and scored
- [ ] #3 Raw pages fetched once with back-off and frozen under data/ (DVC); ingestion never calls Wikisource
- [ ] #4 Parser output checked by hand on a random sample of entries; wrong-entry rate measured and reported
- [ ] #5 Licence of the Wikisource transcription checked and recorded
<!-- AC:END -->
