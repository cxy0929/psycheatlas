# Development changelog

## 2.3.1 · 2026-12-28 · release candidate

### Changes for students since 2.3

- Added 834 Chinese texts. All 2,400 entries now have a term or summary. Draft indicators appear in the encyclopedia, concept pages, comparison exercises and learning cards. No translation has independent bilingual approval.
- Added 53 explained connections including case formulation versus differential diagnosis. 1,561 concepts now participate in at least one of 1,089 connections. No concept was merged, removed or added.
- Revised 10 English definitions. The 172 priority clinical and assessment concepts have draft Chinese explanations. Clinical text remains educational and cannot guide diagnosis.
- Added 64 passage links to OpenStax Psychology 2e. The evidence notes identify what each passage supports. 29 definitions have an editorial source comparison and 35 have partial support. Zero are independently verified. All 2,400 still require independent review.
- Added a site-wide review notice and expanded Coverage & quality. Of 541 source and passage records, many point to the same publication. 707 entries have no attached reading and 35 more need further support in the original evidence queue.
- Kept the 2.3 content edition for the existing New in 2.3 filter and links. The app version in navigation and coverage is 2.3.1.
- Preserved all identifiers, prior readings, topic assignments, question data, existing pair paths and the psycheAtlas.v2 storage format. No account, migration or student action is required on the existing origin.

### Release exclusions

Ten unchecked publication suggestions covering 13 records were removed from the site.
The proposed acute stress disorder timing revision was withheld pending specialist
review. The release retains the previous English definition with a corresponding
draft Chinese summary. The editorial work queue is kept under _review, outside
the normal GitHub Pages Jekyll output. The files are still visible in the repository.
No new concepts or Phase 2 structural changes are included.

### Validation and rollback

Run python3 -B validate.py and python3 -B -m unittest -q from a checkout with
the baseline commit available. Follow REVIEW.md for Chromium setup. Six tests
passed. The browser exercised 17 routes at 320, 390, 768 and 1440 px. The
upgrade test saved progress using the previous HTML and compared it with
the same browser storage after loading this release.

GitHub Pages reported a successful build from main at
86691f36caf0b33a2df2e88de4413d67a11e11ea. The local rollback branch is
rollback/pages-2.3-86691f3. The tested ZIP is kept outside the repository.
Public HTML retrieval returned HTTP 403, so the baseline is the recorded build
source. If necessary after publication, revert the release PR through a new PR,
review its diff and verify the Pages build. The baseline index.html SHA-256 is
0c86707d8d2cd40c3e96a64e59ad5460718991d128b220d2fcdcce7095ef10ea.
Retain the same website origin and do not clear local storage.

## Phase 1 development history · 2026-12-28

### Initial work following baseline 86691f3

- Introduced schema and reference checks, review stages, candidate-pair detection and CSV export.
- Filled 400 term gaps, added 30 explained pairs and 10 provisional publications covering 13 records. All 13 remain in the evidence queue.
- Preserved the numbered historical HTML copies.

### Continued editorial work

- Screened 172 clinical and assessment definitions. Each has a specific question in _review/evidence.csv. Revised 11 English descriptions including safety planning, risk assessment, percentile conventions, response prevention and behavioural activation. See _review/definitions.csv for the text before and after. Diagnostic thresholds and treatment claims still need specialist checks.
- Compared 64 definitions with OpenStax passages, initially prioritising clinical material. Added 64 passage records from one textbook, with stable links, scope notes and explicit limitations. Advanced 29 to Source checked and retained 35 in Draft with partial evidence.
- Recorded 22 failed URL retrievals and retries in _review/access.csv. No blocked document was used to support a claim.
- Added the remaining 434 Chinese texts and revised 130 existing texts. Expanded 134 priority clinical terms into draft explanations. Standardised differential reinforcement terminology. Labelled Chinese drafts in results, articles, study cards and pair exercises.
- Screened 119 candidate pairs individually. Added 19 distinctions from that exercise and four clinical comparisons, including risk assessment versus safety planning. Preserved all earlier relationships and IDs.
- Added translation review checks, ledger consistency tests and a Chromium regression script. The coverage page now distinguishes review status from content availability.

See _review/REPORT.md for the measured results and remaining work.
