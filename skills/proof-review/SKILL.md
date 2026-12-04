---
name: "proof-review"
description: "Compare a typeset journal proof (ProofCentral tab or proof PDF) against the accepted manuscript and report every discrepancy; also re-verify corrections after edits. Use when Harshit shares a proof and manuscript or asks to check/verify a proof."
---

# Proof review: typeset proof vs. accepted manuscript

Goal: produce a complete, verified list of discrepancies the author must report to the typesetter, plus ready-to-paste corrections and author-query responses. The manuscript is the authoritative source; the proof is the document under test.

## Scope and standing preferences

- Skip the reference list entirely and do not flag in-text citation inconsistencies (mention glaring citation rendering problems in one sentence at most).
- Ignore house-style edits that leave meaning unchanged (sentence-case titles, "Figure" -> "Fig.", "United States" -> "USA", upright chemical formulas, heading capitalization, punctuation style). Flag them only if they alter meaning, notation, or technical content, or are applied inconsistently.
- Priorities, in order: equations (symbol by symbol), numbers/units/variable names in text, figures (correct image, caption, panel labels, sizing, column width, legibility, placement relative to citation and across pages), tables, back matter (data/code availability, funding, CRediT, competing interests, supplementary statement), author queries.
- Manuscript-origin errors reproduced in the proof go in a separate optional list (the author may still fix them at proof stage), never in the typesetter-error table.

## Inputs

1. Manuscript: usually a .docx in uploads (sometimes LaTeX/PDF).
2. Proof: usually the Elsevier ProofCentral editor open in the user's Chrome tab (elsevier-v4.proofcentral.com/article/...), sometimes a proof PDF. ProofCentral has a "Proof PDF" button that generates a paginated preview in-page (not a download) — ask once before clicking it; it includes any edits already made.

## Guardrails

- Never edit, comment in, or submit the proof. Only read. If ProofCentral opens in read-only mode ("Another active session exists"), that is fine for verification; do not click "Request Edit Access".
- Any page-layout tweak used for screenshots (e.g., hiding the right panel via `style.display='none'`) must be reverted; never touch the editor's document DOM.
- Open at most one helper tab; close it and clear any localStorage keys you set before finishing. Tell the user when a background tab is opened.
- The browser JS tool truncates output at ~1.5k chars and returns "[BLOCKED: Cookie/query string data]" when output contains e-mails, URLs or the characters `= ; & ?` — mask them (`[EMAIL]`, `[URL]`, replace `=;&?` with `~`).

## Procedure

### 0. Setup
Create a task list (extract manuscript; capture proof; structure + front matter; body/equations/figures/back matter; author queries; verify + report). Load SendUserMessage if needed.

### 1. Extract the manuscript
`pandoc ms.docx -t markdown --wrap=none --extract-media=media -o ms.md` gives body text with OMML equations as LaTeX and figures as media/*.png. Note: corresponding-author footnote, section order, equation numbering, figure captions, and whether highlights/CRediT/competing-interest/data-availability sections exist.

### 2. Capture the proof (ProofCentral)
- `get_page_text` gives body text but splits math into single characters — use it only for orientation.
- Equations: every math node is a `span[data-node-type=inline-math]` / `div[data-node-type=block-math]` carrying URL-encoded MathML in `data-mathml`. Serialize the `<main>` DOM in JS: walk nodes, decode `data-mathml`, convert MathML -> compact LaTeX (mi/mn/mo text; mathvariant bold -> \mathbf, script -> \mathcal, double-struck -> \mathbb, normal -> \mathrm; msub/msup/msubsup; mfrac; mover with ^ -> \hat, ~ -> \tilde; munderover; mtext -> \text). Emit tags only for useful `data-node-type`s (article-title, author-*, affiliation, correspondence, article-history, abstract, keywords, sectiontitle, paragraph, float-figure, figure-caption-para, block-math, article-coi, article-ack, article-data-resource, display-supplementary) and skip `article-bibliography`.
- Tracked changes: text-level edits are `<delete>`/`<insert>` elements; math/citation edits carry `data-status="deleted"|"updated"` (`data-op-user-nickname="author"`). Original proof = current DOM minus inserts/updated plus deletes. The Edit History panel is virtualized, so read tracked changes from the DOM, not the panel.
- Transfer large text out of the page: `localStorage.setItem(key, dump)` in the proof tab, open a same-origin helper tab (e.g., /robots.txt), replace its body with `<main><pre>` holding the dump, then `get_page_text` (50k chars per call; slice as needed). Write the result to the scratchpad.
- Author queries: right panel "Task List" (Q1...Qn; "Year is not present" queries map to references lacking a year — find them with a DOM scan of reference-container text without a 4-digit year). Existing author comments: "Comments" tab (image annotations expand per figure).
- Screenshots: hide the right `aside` temporarily so the full content width is visible; scroll each block-math and float-figure into view with `scrollIntoView`; compare each proof figure with the manuscript media image (Read tool).

### 2b. Proof PDF (page/column/line locations, figure sizing, pagination)
In the preview, `window.pdfjsLib` is available and the viewer's React fiber holds `fileUrl`; use `pdfjsLib.getDocument({url, withCredentials:true})` and `getTextContent()` per page to dump positioned lines (page|col L/R by x < width/2|y|text) via the same localStorage trick. Elsevier proofs have no printed line numbers: cite page, column, and the line's opening words (and a line count from the top of the column). Use the viewer at 125% zoom with screenshots + `zoom` for equations and figure legibility; page-fit for pagination/adjacent-figure checks.

### 3. Compare
- Programmatic word-level diff (difflib) of manuscript vs. proof body with citations stripped (manuscript `^n^` superscripts; proof author-year parentheses containing a year/`et al.`), math replaced by placeholders, `Figure`/`Figs.` normalized. Every remaining diff is examined by hand.
- Equations: compare manuscript LaTeX and proof MathML-LaTeX symbol by symbol (variables, sub/superscripts, operators, limits, bold/script/upright variants, set braces, spacing of quantifiers, numbering 1..N in order).
- Inline math: check every numeric value, unit, and variable; look for inconsistencies the typesetter introduced in only some occurrences (italic vs upright subscripts/superscripts, chemical formulas, degree signs rendered as ^∘C with italic C, missing characters such as "/F" for "V/F").
- Front/back matter: title, author names/order, affiliations, corresponding author + e-mail, ORCID, dates, abstract, keywords, highlights, CRediT, competing interests, acknowledgements/award numbers, data and code availability (Elsevier may replace the data statement with "Research Link Provided." — the journal sets this; flag once, do not insist), supplementary statement/DOI.
- Figures: correct image per slot, order, caption text, panel labels, column width vs. manuscript width, legibility of small labels, placement near first citation, two figures stacked adjacent on one page, label glitches (e.g., "Fig 5" without period).

### 4. Verify before reporting
Re-check every flagged item in both sources (quote both). Separate: (a) outstanding typesetter issues, (b) items the author already fixed/commented in ProofCentral (verify them, list briefly), (c) publisher-added items to verify, (d) optional manuscript-origin fixes.

### 5. Report format
1. Summary: verdict + counts by severity (Critical = changes meaning/technical content; Major = notable error; Minor = cosmetic).
2. Issues table: # | Proof location | Manuscript location | Category | Manuscript version | Proof version | Severity | Suggested correction.
3. Author queries with proposed responses (based on the manuscript; mark anything from outside knowledge as "verify").
4. Verified elements (brief).
5. Correction list for typesetters: "Page X, column Y, line Z: change '...' to '...'".
Deliver in chat; offer a doc only if asked.

### 6. Follow-up: verify fixes
When asked to re-check after edits: reopen the proof (read-only is fine), rebuild the final text (DOM minus `<delete>`/deleted nodes), confirm each item's final text and math variants (e.g., `mathvariant`), check spacing before units and leftover artifacts (empty "()", double spaces), confirm the edit count and that no stray edits exist, re-read the Comments tab, then report per item. Items the user says to ignore stay ignored.

### 7. Typesetter comments
When drafting comments for the user to paste: one or two sentences, state the outcome, leave the mechanics to the typesetter (e.g., "Figs. 6–10: please set these figures at full text width (double column, as Figs. 1, 4 and 11–13), removing the white space on either side. Thanks.").