# Business Rules

CB01 Campus Bakery; FB02 Family Bakery. White Bread ₹40; Whole Wheat Bread ₹50. Channels: Counter Sales and Online Orders. Reporting cutoff 18:00. Gross = Quantity × Unit Price. Net = Gross − Discount. Quantity positive whole number; unit price matches product; discount 0..gross. Missing report=UNKNOWN; confirmed zero=explicit ₹0. Exact full-row duplicate copies: retain first, exclude repeated copies. Conflicting reused IDs: quarantine all records in the group. Similar-looking distinct-ID purchases: retain unless another validation rule fails.
