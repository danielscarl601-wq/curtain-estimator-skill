# Curtain Estimator · 窗帘算料与加工费估算

**[Skills.sh · View skill / 技能详情](https://skills.sh/danielscarl601-wq/curtain-estimator-skill/curtain-estimator) · [English](#english) · [中文](#中文) · [XPRO HOME ↗](https://xprohomeshop.com/)**

## English

Estimate how many metres of plain, wide-width fabric you need for a curtain pair or a single panel. Check the height before you buy and calculate sewing fees using your own rate. The Python calculator runs locally without an account or API key.

**Example** · A 3 m track at 2× fullness with 20 cm of extra width across both panels takes **6.2 m of fabric**. A 2.5 m finished drop plus 30 cm for the top and hem needs 2.8 m of usable height. The pair is already included.

### Install in Codex

1. Install [Python 3.9+](https://www.python.org/downloads/), [Node.js LTS](https://nodejs.org/) and [Git](https://git-scm.com/downloads). Review the [skill instructions](skills/curtain-estimator/SKILL.md) and [calculator](skills/curtain-estimator/scripts/estimate.py).
2. Run this in a terminal to install for your Codex user across projects. Review any prompts before confirming.

```sh
npx skills add danielscarl601-wq/curtain-estimator-skill --skill curtain-estimator -a codex -g
```

3. Open a new Codex chat, type `$curtain-estimator` and try the prompt below. If the skill is missing, restart Codex and check the folder shown below.

**Manual install with Python only** · [Download the ZIP](https://github.com/danielscarl601-wq/curtain-estimator-skill/archive/refs/heads/main.zip), extract it and copy the entire `skills/curtain-estimator` folder into `~/.agents/skills/` (Windows: `%USERPROFILE%\.agents\skills\`). Create the parent folders if needed. Check that `~/.agents/skills/curtain-estimator/SKILL.md` and the adjacent `scripts/` folder exist. Choose one install method.

### Try it

> $curtain-estimator Estimate a pair of plain curtains for one 3 m track. Use 2× fullness, a finished drop of 2.5 m and 2.8 m usable fabric height. Allow 20 cm extra width across the pair and 30 cm total for the top and bottom of each panel. Use a sample sewing rate of CNY 1.00 per metre of fabric.

Expected result: **6.2 m of fabric · CNY 6.20 sewing fee**. The rate is fictional. Omit it for a fabric-only estimate. If the required height exceeds the usable height, the calculator stops.

### What to measure

| Input | How to measure |
|---|---|
| Track width | Total coverage for the window, counted once |
| Finished drop | Finished height of one panel |
| Usable height | Usable fabric dimension running vertically, excluding unusable edges |
| Fullness | Your chosen ratio of flat width to track width |
| Extra width | Total additional width for all panels combined |
| Extra height | Top and bottom allowances combined for one panel |

Estimate one window and one layer at a time. Specify zero explicitly for any unused allowance. For sewing fees, supply a rate, currency and billing basis from the table below. Fees round to two decimal places per estimate.

Use for budgeting with fabric that runs horizontally along the track. Pattern matching, joined drops, fixed pleat spacing, cutting layouts and automatic shrinkage or purchase rounding are outside the scope. Keep customer information and private prices out of public issues.

[Explore custom curtains at XPRO HOME](https://xprohomeshop.com/)

---

## 中文

适合窗帘门店、设计师和自己选布的用户。输入尺寸和褶皱倍数，就能估算素色定高布的用量、检查布高是否足够，还能按自己的单价算加工费。计算脚本在本地运行，无需注册或申请 API 密钥。

**算一窗对开帘** · 轨道总宽 3 米，做 2 倍褶皱，两片合计加宽 20 厘米，用布约 **6.2 米**。成品高 2.5 米，每片上下共留 30 厘米，所需布高正好是 2.8 米。用布量已经包含左右两片。

### 安装到 Codex

1. 准备好 [Python 3.9 或更高版本](https://www.python.org/downloads/)、[Node.js 长期支持版](https://nodejs.org/)和 [Git](https://git-scm.com/downloads)。安装前可查看[技能说明](skills/curtain-estimator/SKILL.md)和[计算脚本](skills/curtain-estimator/scripts/estimate.py)。
2. 在电脑终端粘贴以下命令，按提示确认。安装后当前用户可在多个 Codex 项目中使用。

```sh
npx skills add danielscarl601-wq/curtain-estimator-skill --skill curtain-estimator -a codex -g
```

3. 打开 Codex 新会话，输入 `$curtain-estimator`，试试下面的例子。如果找不到技能，重启 Codex，并按下方路径检查文件。

**也可以手动安装** · 已有 Python 的用户可跳过命令行安装。[下载 ZIP](https://github.com/danielscarl601-wq/curtain-estimator-skill/archive/refs/heads/main.zip) 并解压，把 `skills` 下的整个 `curtain-estimator` 文件夹复制到 Mac 或 Linux 的 `~/.agents/skills/`，Windows 则放在 `%USERPROFILE%\.agents\skills\`。目录不存在时可先创建。打开 `curtain-estimator` 后应直接看到 `SKILL.md` 和 `scripts` 文件夹。

### 复制这段话试算

> $curtain-estimator 帮我算一窗素色定高布对开帘。轨道总宽 3 米，成品高 2.5 米，可用布高 2.8 米，2 倍褶皱。左右两片合计加宽 20 厘米，每片上下合计留 30 厘米。加工费按用布每米 1 元人民币演示。

预期结果为 **用布 6.2 米，加工费 6.20 元**。示例单价为虚构数字。只算用布时可以省略单价。所需高度超过可用布高时，脚本会停止计算。

按一窗一层分别计算。轨道宽填整窗覆盖宽度，成品高填单片高度，可用布高需扣除不可用布边。褶皱倍数由你指定。加宽量填全窗合计，上下留量填单片合计。无需留量时请明确填 0。

### 加工费计法 · Sewing fee options

| 计费方式 · Basis | 参数 · Value | 本例计费数量 · Quantity |
|---|---|---|
| 按轨道米 · Track metre | `track_m` | 3 m |
| 按用布米 · Fabric metre | `fabric_m` | 6.2 m |
| 按窗 · Window | `window` | 1 |

请选择一种计费方式，提供币种和单价。每窗每层的加工费四舍五入到两位小数。仅供预算，适用于沿轨道横向展开的定高布。不支持对花、定宽拼接、固定褶距和生产排料，不自动计算缩水或采购进位。请勿在公开 Issues 中填写客户资料或真实报价。

[访问 XPRO HOME 官网，了解定制窗帘](https://xprohomeshop.com/)

---

### Run without Codex · 不用 Codex 直接试算

From the extracted repository root in Bash or Zsh, use metres for lengths. Remove the fee object and its preceding comma for fabric only.

在解压后的仓库根目录用 Bash 或 Zsh 运行。长度单位为米。只算用布时，删除 fee 对象及其前面的逗号。

```sh
python3 skills/curtain-estimator/scripts/estimate.py <<'JSON'
{
  "width_m": 3, "height_m": 2.5, "usable_height_m": 2.8,
  "fullness": 2, "extra_width_m": 0.2, "extra_height_m": 0.3,
  "fee": {"basis": "fabric_m", "rate": 1.00, "currency": "CNY"}
}
JSON
```

Tests · 运行测试 `python3 -B -m unittest -v`

[Codex skills · 官方指南](https://developers.openai.com/codex/skills/) · [Skills CLI & telemetry · 安装工具与统计说明](https://skills.sh/docs/cli)
