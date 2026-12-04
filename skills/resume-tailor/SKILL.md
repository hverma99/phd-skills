---
name: "resume-tailor"
description: "Build a job-specific version of Harshit's LaTeX resume for tracker rows that need one, verify it is exactly 2 pages, and file it in that job's Applications folder. Use after a job-search run or when asked to tailor a resume."
---

# Resume tailoring for tracker rows

Turn each pending tracker row into a truthful, JD-specific resume that compiles to exactly 2 pages, file it
next to the saved job description, and mark the row. Works unattended: questions go in the notes file and
the report, never into a blocking prompt during a scheduled run.

## Where things live

On Harshit's computer (device bridge), folder `C:\Users\hv0085\OneDrive - Princeton University\Desktop\Job Applications`
= `"$HOME/mnt/Job Applications"` in `device_bash`:

- `resume/resume.tex` — **master resume** (source of truth; never edit it). `resume/resume.cls` — template (never edit).
- `resume/variants/*.tex` — earlier tailored versions Harshit approved. Good phrasing to borrow, but some are
  stale (e.g. older publication status), so always start from the master.
- `resume/.claude/skills/resume-jd/SKILL.md` and `resume/.claude/rules/template.md` — Harshit's own tailoring
  and layout rules. Read both at the start of each run; where they conflict with this skill on *content*,
  theirs win. Their PowerShell/MiKTeX compile steps are replaced by the cloud compile below.
- `tools/tracker.py` — `pending`, `set` (see job-search). `tools/cloud_compile.sh` + `tools/texshim/` — cloud build.
- `Applications/<Company>/<ID>-<slug>/job-description.md` — posting text saved by the search run.

The device VM has no TeX packages it needs (fontawesome5) and no network, so **compiling happens in the cloud
container**: stage the inputs once, do all editing and compiling there, then commit the finished files back.

## Rules (from Harshit's resume-jd skill — do not break)

1. Exactly 2 pages. Page 1 = Summary → Technical Skills → Work Experience, complete. Page 2 starts with
   Education and ends with Journal Publications.
2. Page 1 has zero slack: any added words need an equal cut on the same page. Fold keywords into existing
   lines instead of adding `\item` rows (a new row costs a full line).
3. Change only prose. Never touch `\vspace`, `\entryspacing`, macros, section order, or `resume.cls`.
4. **Never invent skills, tools, metrics or experience.** Only reorder, re-emphasize and reword what the master
   resume, an approved variant, or the Job Search project's resume profile already evidences. A JD
   requirement Harshit may have but the resume doesn't show (AWS, Spark, a specific simulator, Agile…) goes
   under "Questions for Harshit" in the notes — not into the resume.
5. No `\tmp{...}` placeholders in a finished resume.
6. Keep the master's line endings (CRLF) and encoding.

## Procedure

### 1. Get the work list
`cd "$HOME/mnt/Job Applications" && python3 tools/tracker.py pending`. If Harshit named specific IDs or pasted a
JD, do just those (for a pasted JD with no row, ask whether to add it to the tracker first; unattended, skip it).
Nothing pending → say so and stop.

### 2. Stage once
`device_stage_files` (absolute Windows paths under the folder above): `resume/resume.tex`, `resume/resume.cls`,
`resume/.claude/skills/resume-jd/SKILL.md`, `resume/.claude/rules/template.md`, `tools/cloud_compile.sh`,
`tools/texshim/academicons.sty`, `tools/texshim/ai-googlescholar.pdf`, each row's `job-description.md`
(when `jd_saved` is true), and, for a `Tailor` row that already has one, its existing variant `.tex`
(keep the returned `mtimeMs`). In the cloud, copy into a work dir, e.g. `/home/claude/rt/{resume,tools}`
mirroring the folder layout, and `chmod +x tools/cloud_compile.sh`.

A row without a saved JD: `WebFetch` its Job URL. If that fails or the posting is gone, set the row to
`Needs input` with Notes `+JD unavailable — paste it` and move on.

### 3. Tailor each row (variant name `<CompanyNoSpaces>-<ID>`, e.g. `UnitedAirlines-014`)
a. `cp resume/resume.tex resume/variants/<name>.tex`.
b. Extract from the JD: core responsibilities, required skills/tools (exact names, for ATS), preferred
   qualifications, education/experience level. Note which are evidenced in the resume and which are not.
c. Edit the variant:
   - **Summary** — lead with the role's theme (OR scientist vs process modeling engineer), name the JD's tools
     and methods Harshit really has, mirror 1–2 key JD phrases. Same length as the master.
   - **Technical Skills** — reorder rows so the JD's top category leads; reorder items within rows; drop or
     shorten low-relevance items to make room for evidenced JD keywords.
   - **Work Experience** — reword bullets to mirror the JD's verbs and nouns; keep every number and claim true.
     Lead with the most relevant role's strongest bullet (e.g. production-deployed IROP MILP for OR roles;
     superstructure/process synthesis, Aspen/gPROMS, TEA for process roles).
   - Page 2 normally stays as in the master.
d. Compile: `tools/cloud_compile.sh resume variants/<name>.tex resume/output` (first run installs TeX
   packages, ~2 min). It prints `PAGES`, page bottoms, split checks and `RESULT: PASS/FAIL`.
   On FAIL, read which check failed (the last page-1 lines / first page-2 line show what spilled), trim on the
   same page, recompile. Iterate until PASS. `PAGE1_BOTTOM_PT` above ~759.5 or `PAGE2_BOTTOM_PT` above ~757
   means the Windows build may differ: trim a few words for margin.
e. Visual check: `pdftoppm -png -r 70` both pages and view them with Read. Look for orphan words, overfull
   lines, broken bullets. Delete the PNGs afterwards.

For more than 3 rows, hand rows to parallel subagents (Agent tool), one variant each, in the same cloud work
dir, with this section and the rules above in their prompt. Review each result's diff against the master
yourself before filing it.

### 4. Write the notes file
`tailoring-notes.md` per row: role/company/ID, the JD's must-haves and nice-to-haves, what was emphasized and
reworded (short diff summary), **JD requirements not shown on the resume** (true gaps), and **Questions for
Harshit** (things he might have that would strengthen this application). Keep it under a page.

### 5. File the results (one `device_commit_files` call)
Copy outputs into `/mnt/user-data/outputs/resumes/<name>/` and commit:
- `resume/variants/<name>.tex` and `resume/output/<name>.pdf`
- `<Resume Folder>/Harshit_Verma_Resume.pdf` (same PDF) and `<Resume Folder>/tailoring-notes.md`

(`Resume Folder` comes from the tracker row; for a migrated row without one use `Applications/<Company>/`.)
Pass `expectedMtimeMs` when overwriting a file you staged. Then verify on the device with `ls -la` and
`pdfinfo <pdf> | grep Pages`.

Don't run git in the repo (deletes are disabled on the bridge, so git leaves lock files); Harshit commits himself.

### 6. Update the tracker
`python3 tools/tracker.py set <ID> Status="Resume ready" Notes="+resume <YYYY-MM-DD>: <variant name>"`.
If questions in the notes could materially change the resume, still build it but set Status `Needs input`
and put the one-line question in Notes.

### 7. Report
One line per row: ID, company, role, variant, PASS, main emphasis, gaps, questions. List any row left at
`Needs input` and why.