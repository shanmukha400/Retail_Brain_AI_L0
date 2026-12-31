# Cleaning Decisions

The same `common.cleaning.build_cleaning_decisions` function powers Tasks 03, 04 and 06. Every source row gets exactly one outcome: keep, quarantine, or exact duplicate copy exclusion. TX008 has an exact repeated row; keep the first and exclude the copy. TX065 is reused by non-identical records; quarantine both. Invalid/flagged records are quarantined. Similarity alone never causes deletion.
