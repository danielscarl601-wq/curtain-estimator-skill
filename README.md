# Curtain Estimator v1.0.0 · 窗帘算料与加工费估算

**XPRO HOME** · Free curtain fabric calculator for Codex · 免费窗帘用布计算器

[Free vs Pro · 版本对比](#editions) · [Run the demo · 运行演示](#demo) · [Request a Pro trial · 申请专业版试用](#trial)

**[Skills.sh · View skill / 技能详情](https://skills.sh/danielscarl601-wq/curtain-estimator-skill/curtain-estimator) · [English](#english) · [中文](#中文) · [XPRO HOME ↗](https://xprohomeshop.com/)**

## English

Estimate how many metres of plain, wide-width fabric you need for a curtain pair or a single panel. Check the height before you buy and calculate sewing fees using your own rate. The Python calculator runs locally without an account or API key.

**Example** · A 3 m track at 2× fullness with 20 cm of extra width across both panels takes **6.2 m of fabric**. A 2.5 m finished drop plus 30 cm for the top and hem needs 2.8 m of usable height. The pair is already included.

### Install in Codex

To opt out of CLI telemetry, run `export DISABLE_TELEMETRY=1` in Bash/Zsh or `$env:DISABLE_TELEMETRY="1"` in PowerShell before installing.

1. Install [Python 3.9+](https://www.python.org/downloads/), [Node.js LTS](https://nodejs.org/) and [Git](https://git-scm.com/downloads). Review the [skill instructions](skills/curtain-estimator/SKILL.md) and [calculator](skills/curtain-estimator/scripts/estimate.py).
2. Run this in a terminal to install for your Codex user across projects. Review any prompts before confirming.

```sh
npx skills add danielscarl601-wq/curtain-estimator-skill --skill curtain-estimator -a codex -g
```

3. Open a new Codex chat, type `$curtain-estimator` and try the prompt below. If the skill is missing, restart Codex and check the folder shown below.

**Manual install with Python only** · [Download the ZIP](https://github.com/danielscarl601-wq/curtain-estimator-skill/archive/refs/tags/v1.0.0.zip), extract it and copy the entire `skills/curtain-estimator` folder into `~/.agents/skills/` (Windows: `%USERPROFILE%\.agents\skills\`). Create the parent folders if needed. Check that `~/.agents/skills/curtain-estimator/SKILL.md` and the adjacent `scripts/` folder exist. Choose one install method.

The CLI installs the current version. For exactly v1.0.0, use the ZIP above. In the skill folder, check that `SKILL.md` shows version `1.0.0`. The calculator runs locally. Your AI client may process prompts remotely, so use sample data when testing.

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

如需关闭安装工具的遥测，安装前在 Bash/Zsh 运行 `export DISABLE_TELEMETRY=1`，或在 PowerShell 运行 `$env:DISABLE_TELEMETRY="1"`。

1. 准备好 [Python 3.9 或更高版本](https://www.python.org/downloads/)、[Node.js 长期支持版](https://nodejs.org/)和 [Git](https://git-scm.com/downloads)。安装前可查看[技能说明](skills/curtain-estimator/SKILL.md)和[计算脚本](skills/curtain-estimator/scripts/estimate.py)。
2. 在电脑终端粘贴以下命令，按提示确认。安装后当前用户可在多个 Codex 项目中使用。

```sh
npx skills add danielscarl601-wq/curtain-estimator-skill --skill curtain-estimator -a codex -g
```

3. 打开 Codex 新会话，输入 `$curtain-estimator`，试试下面的例子。如果找不到技能，重启 Codex，并按下方路径检查文件。

**也可以手动安装** · 已有 Python 的用户可跳过命令行安装。[下载 ZIP](https://github.com/danielscarl601-wq/curtain-estimator-skill/archive/refs/tags/v1.0.0.zip) 并解压，把 `skills` 下的整个 `curtain-estimator` 文件夹复制到 Mac 或 Linux 的 `~/.agents/skills/`，Windows 则放在 `%USERPROFILE%\.agents\skills\`。目录不存在时可先创建。打开 `curtain-estimator` 后应直接看到 `SKILL.md` 和 `scripts` 文件夹。

命令行安装当前版本。如需固定使用 v1.0.0，请用上面的 ZIP，检查 `SKILL.md` 中的版本号。脚本在本地运行，AI 客户端可能将对话发送到云端，试用时请使用虚构数据。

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

<a id="editions"></a>
## Free vs Pro · 免费版与专业版

| Task · 需求 | Free v1.0.0 · 免费版 | Pro · 专业版内部试用 |
|---|---|---|
| Fabric · 用布 | Plain wide fabric, one window and layer per run · 素色定高布，逐窗逐层估算 | Multiple windows, selected fixed-width layouts and wave styles · 多窗录入，支持部分定宽试排和蛇形帘工艺 |
| Quantity · 用料方式 | Estimate from measurements · 按尺寸估算 | Automatic or customer-specified · 自动算料或客户指定用料 |
| Sewing cost · 加工费 | One rate you enter per estimate · 每次自填一种单价 | Itemized charges for authorized staff · 有权限的员工可分项计费 |
| Customer settings · 客户约定 | Enter each time · 每次填写 | Restricted profiles · 按权限使用专属档案 |
| Review · 复核 | Budget estimate · 预算参考 | Staff preview and manual confirmation by authorized reviewers · 员工预览，授权人员人工确认 |

Pro availability depends on the fabric and heading. Fixed-width wave curtains require a supplied fabric quantity. Neither edition places a production order automatically.

专业版支持范围取决于面料与工艺。定宽蛇形帘需提供指定用料。两种版本均不会自动下生产单。

<a id="trial"></a>
## Request a Pro trial · 申请专业版试用

[Email a trial request · 邮件申请](mailto:info@xprohomeshop.com?subject=Curtain%20Estimator%20Pro%20Trial) · [XPRO HOME contact form · 官网联系表单](https://xprohomeshop.com/pages/contact)

Pro is in internal testing. To ask about access, send the text below with your use case and reply email. Requests are reviewed individually. Please omit customer records, real orders and private rates.

专业版目前处于内部试用阶段。可复制下方文字到官网表单，填写使用场景和回复邮箱。申请需人工审核，不会自动开通。请勿提交客户资料、真实订单或内部价格。

> Curtain Estimator Pro Trial — I work in [role] and would like to test [workflow]. Please reply to [business email].

> 窗帘算料专业版试用申请。我是［岗位］，希望试用［业务场景］，请回复至［工作邮箱］。

<a id="demo"></a>
## Run the demo · 运行演示

From the repository root, run each example separately with Python 3. On Windows Command Prompt, replace `python3` with `py -3`. In PowerShell use `Get-Content -Raw examples/pair.json | py -3 skills/curtain-estimator/scripts/estimate.py`.

在仓库根目录逐条运行。Windows 命令提示符可把 `python3` 换为 `py -3`。PowerShell 请使用上方管道写法，替换对应文件名。

```sh
python3 skills/curtain-estimator/scripts/estimate.py < examples/pair.json
python3 skills/curtain-estimator/scripts/estimate.py < examples/single.json
python3 skills/curtain-estimator/scripts/estimate.py < examples/height-check.json
```

| Example · 样例 | What to expect · 预期结果 |
|---|---|
| [Pair · 对开](examples/pair.json) | 6.2 m total, CNY 6.20 at a fictional rate · 两片合计 6.2 米，虚构费率演示 6.20 元 |
| [Single · 单开](examples/single.json) | 1.6 m track, 1.75× fullness, 0.1 m extra → 2.9 m, fee omitted · 轨道宽 1.6 米，1.75 倍，另加 0.1 米，合计 2.9 米，不计费 |
| [Height check · 布高不足](examples/height-check.json) | Needs 2.8 m, only 2.7 m usable. Expected error and nonzero exit · 需 2.8 米，仅可用 2.7 米，按预期报错并停止 |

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
