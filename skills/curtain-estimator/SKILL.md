---
name: curtain-estimator
description: "Curtain fabric calculator and drapery estimator for plain wide-width fabric. Use for curtain yardage questions, track width, finished drop, fullness, fabric height checks and sewing cost estimates at user-supplied rates. Returns metres for a single panel or pair. 窗帘算料、窗帘用布计算器、素色定高布、单开对开、褶皱倍数、布高校验与窗帘加工费估算。"
metadata:
  version: "1.0.0"
  author: "XPRO HOME"
---

# Curtain Fabric Calculator · 窗帘用布与加工费估算

[XPRO HOME](https://xprohomeshop.com/) · Estimate fabric in metres for a single panel or a pair of plain curtains. Add your own sewing rate per track metre, fabric metre or window.

素色定高布做一窗对开帘，需要买几米布？输入轨道总宽、成品高、可用布高、褶皱倍数和预留量。可选按轨道米、用布米或每窗估算加工费。

Use this skill for budgeting. For fixed-width joining, wave curtains or production review, explain the limitation before estimating. Keep customer data and confidential prices out of examples.

仅供预算。定宽拼幅、蛇形帘和生产复核超出免费版范围。请勿在演示中使用客户资料或内部单价。

## Example · 算例

A 3 m track at 2× fullness with 20 cm extra across both panels needs **6.2 m** of fabric. A 2.5 m drop with 30 cm total top and bottom allowance fits 2.8 m of usable height.

轨道宽 3 米，2 倍褶皱，两片合计加宽 20 厘米，预计用布 **6.2 米**。成品高 2.5 米，每片上下共留 30 厘米，可用布高至少需要 2.8 米。

These values illustrate one window. Never use them as defaults.

## Estimation instructions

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
