<!-- Thin trigger for the literature-gaps skill. Takes a topic or a path to a literature table as $ARGUMENTS. -->

Run the `literature-gaps` skill against: $ARGUMENTS

If `$ARGUMENTS` names an existing `literature/<topic>.md` file, use it
directly as the input literature set. If it's a topic instead, look for a
matching `literature/<topic>.md` first (running `literature-search` if none
exists yet), then proceed with the gap analysis via the `gap-analyst` agent.
Produce the cluster breakdown, the positioning paragraph, and an explicit
novelty verdict.
