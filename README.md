# 窗帘用布与加工费估算 · Curtain Estimator

适用于素色定高布，按一窗一层估算。只需 Python 3.9+，计算脚本离线运行，无第三方依赖。没有内置价目表。

## 在 Codex 中使用

下载仓库 ZIP 并解压，将 [curtain-estimator](skills/curtain-estimator) 整个目录复制到个人技能目录 `~/.agents/skills/` 下，保留 scripts 子目录。新开会话后试试下面的请求。

> 用 $curtain-estimator 算一窗对开帘。素色定高布，可用高度 2.8 米，轨道总宽 3 米，成品高 2.5 米，2 倍褶皱。两片合计加宽 20 厘米，每片上下合计留 30 厘米。先只算用布。

成品高加上下留量正好 2.8 米。展开净宽为 3 × 2 = 6 米，两片合计估算用布 **6.2 米**。对开无需再乘二。

如需估算加工费，请提供自己的单价、币种和计费方式。按轨道米计费用 3 米，按用布米计费用 6.2 米，按窗计费用 1 窗。下例的 1.00 仅为演示数字。

## 命令行示例 · CLI example

在仓库根目录执行。所有长度以米为单位，不算费用时可省略整个 fee 字段。

```sh
python3 skills/curtain-estimator/scripts/estimate.py <<'JSON'
{
  "width_m": 3, "height_m": 2.5, "usable_height_m": 2.8,
  "fullness": 2, "extra_width_m": 0.2, "extra_height_m": 0.3,
  "fee": {"basis": "fabric_m", "rate": 1.00, "currency": "CNY"}
}
JSON
```

示例加工费为 6.20 元。费用按每窗每层四舍五入到两位小数。测试命令为 `python3 -B -m unittest -v`。

## Scope

Estimate one plain curtain layer per window with fabric running horizontally. Required height must fit the usable roll height. Supply total width allowances for all panels and vertical allowances per panel. Optional sewing fees use your own rate per track metre (`track_m`), fabric metre (`fabric_m`) or window (`window`). See [input definitions](skills/curtain-estimator/SKILL.md).

仅供预算，未计入采购进位、缩水或其他未填写的损耗。不支持定宽拼接、对花、固定褶距或排料裁剪。请勿将客户资料或真实报价提交到公开仓库或 Issues。
