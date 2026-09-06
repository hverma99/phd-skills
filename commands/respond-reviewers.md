<!-- Thin trigger for the reviewer-response skill. Takes a path to the reviewer comments file, or pasted comments, as $ARGUMENTS. -->

Run the `reviewer-response` skill on the following reviewer comments (a file
path or pasted raw text): $ARGUMENTS

Parse into numbered per-reviewer points, categorize as Major/Minor/
Disagreement, delegate drafting to `reviewer-response-drafter`, and get a
`peer-reviewer` second opinion on any point flagged as a Disagreement.
Maintain `reviews/response_tracker.md` and surface every Disagreement point
to me for a final call before assembling the response letter.
