# Pre-pilot world-knowledge ratings, 2026-11-28

Status: **pre-pilot, not for reporting.** One rating per item, given by Claude (Opus 5.5) in the working session, answering the German prompt in `rate_items.py`.

These ratings are **not blind**: the rater designed the hypotheses and knew each item's expected cell. They are not repeated samples and not reproducible. They exist only to lay out the running example before the API run; `rate_items.py` (fresh calls that see only the prompt, 10 samples each) replaces them.

Item `rhein_elbe` (*Der Rhein ist länger als die Elbe*) was added in this session as the low-disputability partner for `alt_organic`: similar acceptance (.60), similar known (.35 vs .40), different disputability (.05 vs .65). It is not yet in `items.json`.
