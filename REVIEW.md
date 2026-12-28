# Academic review

Use index.html as the canonical database. The numbered HTML files are historical copies.
Python 3.12 and jsonschema 4.26.0 are available in the cloud environment.
For a separate development machine install jsonschema with pip in a virtual environment.

Run from the repository root.

```sh
python3 -B validate.py
python3 -B -m unittest -q
python3 -B validate.py --export /tmp/atlas-review-01
```

Choose a new export directory for each run. The validator applies the JSON Schema
in validate.py to the embedded data and checks cross-record integrity.
queue.csv sorts clinical and mental health entries first (domain 2 and area 47,
following the site's caution labels). A 1 marks a true flag. evidence_pending
flags missing readings or suggestions labelled unverified. A 0 only means a
reading is listed. It does not indicate scholarly approval.

overlaps.csv flags names or aliases sharing at least two thirds of their combined
distinct words after removing common linking words. Screen for synonyms separately.
Do not automatically merge pairs. For example, OCD and obsessive-compulsive
personality disorder require distinct entries. Academic self-concept is a
domain-specific form of self-concept. Keep both and document the distinction.
If merging actual duplicates, preserve old IDs for bookmarks and saved progress.

## Editorial procedure

1. Start in Draft. Check risky clinical claims first. Separate diagnostic criteria
   from illustrative examples. Identify the applicable classification and edition.
2. Check author, title, year and DOI against the publisher. Read the relevant
   passage and record the locator and supported claim in reviewNote.scope.
   For suggested readings retain the unverified label until checked. Never infer
   support from a matching DOI. Document unavailable sources and leave pending.
3. Record Source checked only after examining all attached readings. For Content
   reviewed check accuracy, examples, context, competing explanations and
   evidence limitations. Use Needs revision when an issue is identified.
4. For Bilingual reviewed compare meaning, terminology and qualifications in
   both languages. A Chinese label alone does not establish equivalence.
5. Reserve Verified for independent subject review after the preceding checks.
   Clinical claims require a qualified clinical reviewer. Reopen changed claims.

For each non-Draft stage add reviewNote with reviewer, date (YYYY-MM-DD),
scope (including source IDs and locators) and limitations. Preserve prior
review history through version control. Automated checks establish record
structure and link integrity only. They cannot verify clinical judgement,
translation accuracy or the identity of a reviewer.

## Phase 1 records

The dated snapshot in _review/ records the original 771-item evidence backlog.
The CLI export is a current work queue. Its evidence_pending flag uses absent or
explicitly unverified readings as a triage rule. It cannot detect unsupported
claims in the 1,629 records that already had reading links before Phase 1.

Each item in passages.csv identifies the edition via a pinned source URL and
the module and XML element ID. Look up the fragment ID in the module if the
hosting service does not highlight its line. Check the scope note before using
the citation. Partial support leaves the article in Draft. The review date for
the current batch is 2026-12-28. Codex performed the editorial comparison.
No independent clinician or bilingual reviewer signed off this batch.

Chinese text defaults to Draft. A zhReviews entry keyed by concept ID requires
reviewer, ISO date, scope, english (the exact current English definition) and
chinese (the exact Chinese text). Remove or renew the note if either changes.
Only record review of the actual supplied text. A reviewed label alone cannot
establish equivalence of full definitions. Preserve the dated ledgers when
making subsequent revisions and update regression fixtures alongside approved
changes.

For browser regression testing use a local Python HTTP server on port 8000 in
the checkout. Run python3 -B browser_check.py in another terminal. The script
uses isolated Chromium contexts and discards the test notes on exit.
