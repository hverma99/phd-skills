<!-- Thin trigger for the literature-search skill. Takes a search topic as $ARGUMENTS. -->

Run the `literature-search` skill for the topic: $ARGUMENTS

Delegate the actual search work to the `literature-scout` agent as described
in that skill, then write/update the resulting `literature/<topic>.md` table.
If `$ARGUMENTS` also includes constraints (year range, venue list, method
family), pass them through to the search rather than dropping them.
