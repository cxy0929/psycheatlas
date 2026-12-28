# PsycheAtlas Phase 1 release review · 2.3.1

28 December 2026 · Release candidate · Phase 1 remains open

## Measured changes

| Metric | Baseline 86691f3 | Previous checkpoint | Current |
|---|---:|---:|---:|
| Concepts | 2,400 | 2,400 | 2,400 |
| Entries with any direct reading | 1,629 | 1,642 | 1,693 |
| Entries without a direct reading | 771 | 758 | 707 |
| Entries awaiting evidence in original queue | 771 | 771 | 742 |
| Bibliographic or passage records | 477 | 487 | 541 |
| Entries at Source checked | 0 | 0 | 29 |
| Independently verified | 0 | 0 | 0 |
| Entries containing Chinese text | 1,566 | 1,966 | 2,400 |
| Chinese texts containing a full stop | 367 | 367 | 509 |
| Recorded bilingual reviews | 0 | 0 | 0 |
| Explained relationships | 1,036 | 1,066 | 1,089 |
| Entries participating in a relationship | 1,485 | 1,545 | 1,561 |
| Entries without an explicit relationship | 915 | 855 | 839 |

## Academic evidence

| Original priority group | Definition supported | Partial passage support | No support established in this pass | Still pending |
|---|---:|---:|---:|---:|
| Clinical and assessment (172) | 7 | 11 | 154 | 165 |
| Other (599) | 22 | 24 | 553 | 577 |
| Total | 29 | 35 | 707 | 742 |

All 707 lack a public direct reading. The 13 suggestions listed in the evidence ledger were withheld. Their IDs resolve only in the access log.
The 35 partially supported entries still need additional evidence. None of
the 1,629 prior reading-linked entries should be presumed verified based on
their exclusion from this queue. All 2,400 require independent review.

The editorial pass compared the English definitions with the official
[OpenStax Psychology 2e source](https://github.com/openstax/osbooks-psychology/tree/b4d9073301bf932b9f834a15ed0efbb41451f304).
Each accepted comparison has a locator and a limited claim in [passages.csv](passages.csv).
For example, the Rogers section supports the three features of person-centred
therapy. The tolerance glossary supports the higher-dose formulation, leaving
the other criterion and diagnostic caution for a specialist source. Memory
blocking was excluded as evidence for associative blocking. The 64 source
locations represent a single textbook, with some passages relevant to multiple
concepts. They do not offer independent replication or current clinical guidance.

[Access log](access.csv) records HTTP 403 on both attempts for 22 specific URLs.
The web edition of OpenStax was inaccessible but its official Git repository
was available. The NICE NG222 recommendations were also blocked during initial
setup. The APA Dictionary host check returned 403. Git lookups for the
candidate OpenStax repository names osbooks-nursing-mental-health,
osbooks-psychiatric-mental-health and osbooks-introductory-statistics returned
repository not found. No conclusions were drawn about the books themselves.
No new peer-reviewed paper or diagnostic manual was successfully read.
Recheck source access before continuing. A 403 does not establish a broken URL.

### Clinical priorities

1. Verify acute stress disorder exposure, duration, symptoms and exclusions against DSM-5-TR. Keep DSM and ICD criteria clearly separated.
2. Check crisis planning and risk assessment against NICE NG225 and applicable local guidance. Check behavioural activation and relapse prevention against NG222. These are proposed review sources only.
3. Confirm substance-use distinctions, treatment populations and contraindications with current specialist sources. Obtain qualified clinical review.
4. Resolve the 11 clinical partial matches and remaining clinical evidence questions before broadening the non-clinical pass. See [the complete queue](evidence.csv) and [English revisions](definitions.csv).

## Bilingual and conceptual quality

All 172 priority records have draft Chinese explanatory text. The rest of the
site mixes terms and summaries. Punctuation counts are descriptive only.
All 2,400 Chinese texts await bilingual review. Prioritise region-sensitive
diagnostic terminology, instruments, older definitions and loss of qualifiers.
[Translation changes](translations.csv) covers the 564 texts added or edited
during this continuation. It is not the full glossary.

[Pair decisions](overlaps.csv) cover the original 119 lexical candidates.
115 are related but distinct and four use shared wording in different senses.
No merge was justified. This screen does not exclude synonyms with different
words. Preserve identifiers and check alternative terminology in a later pass.
A relationship should explain a mechanism, boundary, comparison or application.
No links were added solely for coverage.

## Quality assurance and limitations

Six unittest methods passed, including eight deliberately invalid data mutations.
The validator passed for all 2,400 records. Baseline IDs and their order,
taxonomy, questions, MeSH mappings and the original relationship prefix
were compared with the working copy. Git whitespace checks passed.

Chromium rendered 17 routes at 320, 390, 768 and 1,440 px without page errors
or page-level horizontal overflow. Interactive tests covered Chinese search,
theme and language controls, mobile navigation, source status, bookmarking,
saving and reloading a note, and revealing an explained pair. This is selected
regression coverage. Physical devices, Safari, assistive technology, production
network behaviour and exhaustive learning-tool interactions remain untested.

## Phase 2 recommendation

Keep expansion on hold. After the clinical and editorial gates are resolved,
separate the canonical data from the generated page. Model publications once
with many claim-level locators, version English and Chinese review decisions
independently, and preserve hash routes and local study data. Run the validator
and browser regression suite on the generated output before considering release.
The release candidate requires review before merge or deployment.
