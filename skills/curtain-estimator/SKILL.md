---
name: curtain-estimator
description: Estimate plain wide-width curtain fabric and optional sewing fees at a user-supplied rate. 适用于素色定高布的基础窗帘算料和加工费估算。Exclude production cutting, pattern matching and specialized pleat layouts.
---

# Curtain estimator

Work in the user's language. Estimate one window and one layer per run. Confirm the fabric can run horizontally along the track. Stop for pattern matching, joins, fixed-width drops, specialist pleat spacing or cutting instructions.

Collect these JSON numbers in metres, except for the dimensionless fullness ratio. Convert cm by dividing by 100 and inches by multiplying by 0.0254.

- width_m — total track coverage, even for a pair
- height_m — finished curtain height
- usable_height_m — usable fabric height excluding unusable edges
- fullness — user-selected multiplier of at least 1
- extra_width_m — total added width across all panels after gathering allowances are accounted for by fullness
- extra_height_m — combined top and bottom allowance per panel

Ask for missing values. Use zero allowances only when explicitly requested. For a fee, include the optional object fee with numeric rate, uppercase three-letter currency and basis (track_m per metre of track, fabric_m per estimated metre including extras, window per window). Never infer a rate or billing basis. Omit fee when incomplete and flag it as pending. Only use currencies quoted to two decimal places for fees.

Run `python3 scripts/estimate.py` from this skill directory with the validated JSON on stdin. Pass only the listed fields. Use no external price sources or services. Report validation errors without guessing replacements.

Show required versus usable height, flat width, added width and estimated fabric length. Show fee quantity × supplied rate with currency if available. Do not double a pair, round up to a purchase increment, or present estimates as cutting orders or binding quotes. Sum successful windows separately by currency and identify any omitted items.
