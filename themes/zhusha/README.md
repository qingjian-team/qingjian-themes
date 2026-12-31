# 朱砂白

一款给[青简（Qingjian）](https://qingjian.app)用的候选窗口主题：**暖白瓷底 + 朱砂红点缀**，干净、锐利、高可读。

- 主题 id：`zhusha`
- 显示名：`朱砂白`
- 作者：Aleks（GitHub [@bytebug-sudo](https://github.com/bytebug-sudo)）
- 格式：`theme.json`（JSONC，schema 1，单文件、无图片、无自带字体）
- 适用：macOS / Windows 上选择「青简渲染器」的青简 **0.4.2 及以上**（使用 0.4.2 起的 `status_bar` 状态条键名）
- 许可：`GPL-3.0-or-later`
- 版本：`1.0.0`（2027-01-01）

![朱砂白 封面](preview/cover.png)

## 设计说明

**主色是白，红只做重音。** 窗口用纯白到微暖白（`#FFFFFF → #FAF9F8`）的极浅竖向渐变作底，叠 1pt 暖灰描边（`#E6DFDC`）与两层克制投影；选中候选、已敲拼音、光标、当前分组与状态条当前模式才使用朱砂红，避免整片高饱和红带来的廉价感与视觉疲劳。

**朱砂红选的是偏胭脂的深红。** 浅色外观高亮底为 `#C22133`，红底白字对比度 5.90:1；它同时作为白底上的强调文字色，对微暖白底仍有 5.61:1。深色外观高亮底为 `#C62436`，并单独拆出更亮的 `accent_text`（`#FF8B96`）给拼音、光标和声母使用——同一个红不可能既让白字压在上面达标、又让自己作为深底上的小字达标，所以拆成「填充红 / 前景红」两个令牌。

**文字层级拉开，但不靠浅灰凑数。** 浅色下主文字 `#1F2328`（15.02:1）、译文 `#4B5563`（7.19:1）、序号/页码 `#6B7280`（4.60:1）；只有禁用态的箭头（`#9AA1AB`）与键位提示里拼不出的键才明显退后。高亮行里不用半透明白叠红，而是直接写不透明的近白色（`#FFE9EB`、`#FFE0E4` 等），每一档都单独核算过对比度，避免半透明叠色造成小字发虚。

**形状克制、边缘清楚。** 窗口、面板、键盘、状态条统一 10pt 圆角，高亮条、候选格、键帽、状态胶囊统一 6pt 圆角；高亮是实心红条 + 白字，不做渐变字、描边字、发光或装饰图。动效只保留 120ms `ease-out` 的高亮滑动，尊敬系统的「减少动态效果」与青简的动画开关。

**浅色与深色都完整实现。** 默认跟随系统的浅色 / 深色外观：浅色是白主红辅；深色转为墨炭底（`#18191C`）+ 同一支朱砂红，避免在深色应用里弹出一块刺眼白板。如果希望任何系统外观下都保持暖白外观，在 `meta` 加上 `"appearance": "light"` 即可（见「深浅色环境」）。

## 预览

以下图片都是**本机青简渲染器 `--theme-preview` 直接画出的真实显示面**，不是手绘效果图；封面是用这组真实预览排版的展示图。预览环境的版本与键名说明见「验证记录」。

| 浅色 | 深色 |
| --- | --- |
| ![竖排浅色](preview/vertical.png) | ![竖排深色](preview/vertical-dark.png) |
| ![横排浅色](preview/horizontal.png) | ![横排深色](preview/horizontal-dark.png) |

| 符号面板（浅色） | 键位提示（浅色） | 悬浮状态条（浅色） |
| --- | --- | --- |
| ![符号面板](preview/panel.png) | ![键位提示](preview/keyboard.png) | ![状态条](preview/status.png) |

深色版本见 `preview/panel-dark.png`、`preview/keyboard-dark.png`、`preview/status-dark.png`。

## 目录结构

```text
zhusha/                           # 目录名 = meta.id，改名时必须同步改 meta.id
├── theme.json                    # 完整主题（含逐字段中文注释）
├── README.md                     # 本文件
├── LICENSE                       # GPL-3.0-or-later 全文
└── preview/                      # 真实渲染预览与封面（不影响运行，可一并带走）
    ├── cover.png                 # 1200×630，主题仓库封面规格
    ├── vertical.png              # 竖排 · 浅色
    ├── horizontal.png            # 横排 · 浅色
    ├── panel.png                 # 符号面板 · 浅色
    ├── keyboard.png              # 键位提示 · 浅色
    ├── status.png                # Windows 悬浮状态条 · 浅色
    ├── vertical-dark.png
    ├── horizontal-dark.png
    ├── panel-dark.png
    ├── keyboard-dark.png
    └── status-dark.png
```

打包后的可直接导入文件：`dist/zhusha-1.0.0.qjt`（标准 ZIP，只是把扩展名写作青简约定的 `.qjt`）。

## 安装与启用

### 前置条件

1. 青简 **0.4.2 或更新版本**（macOS 或 Windows）。0.4.2 把状态条一节从 `status` 改名为 `status_bar`；本主题只写新名字，0.4.1 及更早版本读不了。
2. 在「设置 → 外观 → 渲染引擎」里选择 **青简渲染器**。使用系统原生渲染器时主题不生效。
3. 主题只作用于 macOS / Windows 的青简渲染器；Linux 版候选面板由 Fcitx / IBus 绘制，主题只影响设置程序自身的预览与观感。

### 方式一：一键导入（推荐）

1. 打开青简「设置 → 外观」。
2. 点击「导入主题…」，选择 `zhusha-1.0.0.qjt`（或把主题文件夹压成的 `.zip`）。
3. 导入成功后青简会**自动切换到该主题**，无需重启。
4. 如果列表没有立刻刷新，关闭设置窗口再打开即可。

> `.qjt` 是青简的主题包格式，本质是标准 ZIP。包内只有一层 `zhusha/…` 目录，导入器会自动剥掉这一层并把内容放进 `custom/themes/zhusha/`。同 id 再次导入会整体替换旧版本，不会残留旧文件。

### 方式二：手动复制文件夹

把整个 `zhusha` 文件夹（**保留文件夹名**）复制到青简数据目录的 `custom/themes/` 下：

```text
macOS:    ~/Library/Application Support/Qingjian/custom/themes/zhusha/
Windows:  %APPDATA%\Qingjian\custom\themes\zhusha/
Linux:    ~/.local/share/qingjian/custom/themes/zhusha/   （仅设置程序预览生效）
```

Windows 可以在资源管理器地址栏直接输入 `%APPDATA%\Qingjian` 回车，再进入 `custom\themes\`；也可以在「设置 → 高级」点「打开数据目录」。

完成后：

1. 重新打开青简设置（新放入的主题需要重开设置才会出现在列表里）。
2. 进入「设置 → 外观」，在主题列表中选择 **`朱砂白`**。
3. 如果同时需要调整字体 / 字号：本主题默认使用系统黑体；你在设置里选的字体、候选字号、译文字号、候选字粗细会覆盖主题对应项，这是青简的预期行为。

> 注意：官方主题合集仓库的 README 目前写的是数据目录下的 `themes/`，与青简文档和源码注释里的 `custom/themes/` 不一致。本包按青简文档与源码使用 `custom/themes/`；请把主题放到「设置 → 高级 → 打开数据目录」下实际存在的那个主题目录。若你的版本读取的是根下 `themes/`，需按实际版本确认并相应调整路径。

### 重载、修改与排错

| 场景 | 生效方式 |
| --- | --- |
| 首次放入主题文件夹 | 重新打开设置窗口 → 外观 → 选择主题；一般不用重启输入法 |
| 修改**正在使用**主题的 `theme.json` | 保存后在输入状态约 1 秒内热重载，可边改边看（Linux 只影响设置程序预览） |
| 通过 `.qjt` 导入 / 覆盖同 id 主题 | 导入完成后自动启用；同 id 整体替换 |
| 想直接改 `config.toml`（可选） | `[general]` 下 `theme = "zhusha"`、`renderer = "qingjian"`；`appearance` 可选 `system` / `light` / `dark`。改完的生效时机（重启或重载）需按实际版本确认，优先用设置界面 |

排错：主题文件写错时，该主题会从列表消失；若正在使用的主题读不进来，候选窗口会临时退回内置「青简绿」，具体文件名、行号或键路径记在运行日志里：

- macOS：`~/Library/Logs/Qingjian/`
- Windows：`%LOCALAPPDATA%\Qingjian\logs`
- Linux：`~/.local/state/qingjian/logs`

## 交互状态与 schema 能力边界

青简主题 schema 1 **不是任意 CSS**：只能配置文档列出的字段与条件。下表是本主题实际实现的状态；未暴露的字段没有编造，统一写明。

| 位置 | 支持的状态 | 本主题的落点 | schema 1 未暴露 / 做不到 |
| --- | --- | --- | --- |
| 候选行（竖 / 横排） | 当前高亮 `highlighted` | 实心朱砂红条 `@accent`；白字 `@hl_text`；译文 / 序号换 `@hl_gloss` / `@hl_faint`；差异字 `@hl_diff`；100 / 120ms 滑动过渡 | 鼠标悬停、按下瞬间、无指针悬停高亮；候选行没有 `hover` / `pressed` 条件 |
| 候选窗边框 | 固定外观 | 1pt 暖灰描边 `@edge` + 渐变底 + 双层投影；红只用于状态强调 | 没有「窗口获得焦点 / 失焦」条件，无法做随焦点变红的激活边框 |
| 翻页箭头 | 可翻 / 到头 | 可翻 `@gloss`；到头 `@dim`（明显变淡）；`action` 可点 | 悬停 / 按下箭头没有独立配色 |
| 键位提示键盘 | 平常 / 刚敲下 / 可接续 / 拼不出（禁用） | 白键帽渐变；`@accent` 红键帽 + 白字；`@soft_red` 浅红键帽 + `@on_soft_red` 深红字；`@disabled_fill` 灰键帽 + `@disabled_text` 灰字 | 四种状态之外没有更多状态；不支持逐键自定义 |
| 符号面板 | 当前分组 / 选中格 / 普通 | 当前分组与选中格均为 `@accent` + 白字；其余白底炭字 | 没有鼠标悬停项配色 |
| 右键菜单 | 普通 / 悬停 | 白底 `@surface_top`；悬停行 `@hover` 浅红晕；`@divider` 分隔线；1pt 边框 | 菜单项按下态、禁用项配色未在 `menu` 字段中暴露（`menu` 一节只暴露 `background` / `hover` / `text` / `line` / `border_width` / `radius`）；实际是否另有回退表现需按实际版本确认 |
| Windows 悬浮状态条 | 普通 / 当前生效（`emphasized`） | 当前模式与生效的全角标点用朱砂红胶囊 + 白字；其余炭字；左侧小朱砂点作识别 | 没有悬停 / 按下配色；macOS 没有悬浮状态条 |
| 文本选中 | — | 候选窗内没有可编辑文本选区 | 不适用 |

## 兼容性与细节检查

### 版本与平台

- **实测环境与预览**：Windows 11，本机青简 `0.4.2-dev`（`qingjian-server.exe` 文件版本 `0.4.2-dev`）。这个 dev 构建早于 0.4.2 的键名重命名，只识别状态条旧键 `status`；生成预览时用临时副本把 `status_bar` 改回 `status` 后调用 `--theme-preview`，画面与正式提交的 `status_bar.root` 节点树一致，10 张显示面预览（5 个显示面 × 浅 / 深）均由本机渲染器直接画出。最终提交的 `theme.json` 只保留 `status_bar`，已用青简主题仓库当前的 `tools/check.py` 校验通过。
- **青简 0.4.2**：状态条一节由 `status` 更名为 `status_bar`（旧名在程序内继续兼容，但 `qingjian-themes` 主题仓库只收新名）；本主题按 0.4.2 的文档与源码写成 `status_bar`，并在 `meta.min_qingjian` 声明 `"0.4.2"`。未在 0.4.2 正式版上再做一次本机安装复测；正式版的加载与渲染由 PR 的 CI `render` 任务复核。
- **macOS**：按官方文档，macOS 与 Windows 使用同一渲染器、同一份主题，效果逐像素一致；本包未在 macOS 实机复测，属文档保证而非本机实测。
- **Linux**：候选面板由 Fcitx / IBus 绘制，本主题不会改变实际打字时的候选窗，只在青简设置程序里提供观感与预览。
- **Android**：桌面主题文件是否被 Android 端读取、以及 `windows.strip` / `kb_board` / `kb_function` / `kb_brand` 是否生效，**需按实际版本确认**；本主题已按文档写好手机候选条与键盘配色令牌，但不声称已在 Android 实机验证。
- **语法版本与仓库要求**：schema 1；使用 0.4.2 起的 `status_bar`，`meta.min_qingjian: "0.4.2"` 在导入时用于版本拦截；没有使用 `clip`、`"repeat": "round"`、按外观分开的图片 / 渐变填充等其它新写法。主题 id `zhusha` 与目录名一致、不与内置主题重名；`tags` 从主题仓库的 `tags.json` 选取（`简约` / `现代` / `浅色`）；`author_url` 指向作者 GitHub 主页。
- **主题包**：`.qjt` 为单层前缀的标准 ZIP，不含符号链接、加密条目或绝对路径；符合青简主题包导入限制（归档 ≤ 10 MiB、解压后 ≤ 20 MiB、条目 ≤ 128）。

### 字号、内边距与比例

| 样式 | 字号 / 行高（pt） | 字重 | 用在哪 |
| --- | --- | --- | --- |
| `candidate` | 18 / 24 | `medium` | 候选词、菜单 / 面板 / 状态文字的基础样式 |
| `annotation` | 13 / 17 | `regular`（拼音行内联改 `medium`） | 译文、拼音行、辅码、横向译文行 |
| `index` | 12 / 16 | `medium` | 候选序号、页码、面板提示 |

- 竖排：窗体内边距 `[12, 10, 10, 10]`，表格行高 34pt，`min_width: 216`；高亮条上下各留 1pt、左右各伸出 6pt，距窗体边缘 4pt；序号左边距 10pt、候选词左边距 5pt、译文左边距 8pt。
- 横排：窗体内边距 `[12, 12, 10, 12]`，候选行内边距 `[4, 8, 2, 8]`、项间距 14pt；每项上下 5pt 内边距，高亮条绝对定位撑满并左右各伸出 6pt；译文行与拼音行各自留 2pt 内边距。
- 用户设置里的「候选字号 / 译文字号」会覆盖 `candidate` / `annotation` 字号并同比缩放行高；`index`、`preedit` 与表格 `row_height` 跟候选字号同比缩放；内联写了字号的节点（状态条 13pt、手机候选条 19pt 等）同样按对应基础样式的比例缩放。主题本身没有把字号写死在布局宽高里，因此放大字号不会立刻压字。

### 字体与字重

- 默认字族链：`["PingFang SC", "Microsoft YaHei", "system"]`；`system` 表示「设置 → 外观 → 字体」里选的字体，没选就是平台界面字体。Windows 没有苹方时会落到微软雅黑；一个都没有时由引擎回退到界面字体。
- 不随包携带字体，不引入 `fonts/`，不增加加载耗时与许可负担；任何字体缺字都由系统字体回退。生僻字（含 CJK 扩展区）若系统字体没有字形，属于字体覆盖问题，建议在设置里改用覆盖更全的字体（如思源黑体 / 花园字体等，具体以本机字体列表为准），而不是改主题色。
- `medium`（500）在只有常规 / 粗体的字体上会落到最接近的一档（可能是 400 或 700）。如果希望所有平台完全一致，可在设置里把「候选字粗细」固定为 500 或 600；主题的 `candidate.weight` 会被该设置覆盖，这是预期行为。
- 没有使用斜体、描边字或渐变字；彩色 emoji 不参与文字描边，预览里候选 2 的 👋 正常显示。

### DPI 缩放

- 主题内所有长度（字号、行高、圆角、边框、间距、阴影偏移与模糊）的单位都是**点**，由青简按系统 DPI 乘成物理像素；本主题**没有任何位图素材**，因此不存在 1x / 2x 图片错配或 `scale` 写错的问题。
- 字号与行高全部取整数（18 / 24、13 / 17、12 / 16），在 Windows 100% 缩放下尽量落在整数像素上，减少半像素模糊；边框 1pt 在 125% / 150% 下会由渲染器抗锯齿为约 1.25 / 1.5 物理像素的细线。
- 建议在 100%、125%、150%、200% 四档检查；若 100% 下仍觉得发虚，先确认 Windows 显示缩放与青简版本，而不是把字号改成 17.5 这类半像素值。状态条不跟设置里的候选字号缩放，其尺寸由 `[status_bar]` 的缩放与主题内 13pt 字号共同决定。

### 长词与生僻字截断

- **青简主题 schema 1 没有 `max_width`、`overflow`、`text-overflow`、`ellipsis` 这类字段**。主题不能单方面给候选行设定最大宽度或省略号；候选窗口会按内容自动撑开（表格每列取最宽内容），再由壳按屏幕可用范围摆放 / 夹取。
- 因此本主题不做任何强制裁剪：竖排适合长译文（一行一个候选，右侧空间不够时窗口变宽）；横排候选很多或译文很长时窗口会明显变宽。预览中已有 9 个候选与「phr. you change · phr. you swap」这类较长译文，显示完整。
- 0.4.2 才加入的 `clip: true` 只是把子节点裁在框内，**不会自动省略**，还可能直接切掉字形；本主题没有使用它。若遇到超长候选被屏幕边缘截断，这是布局 / 壳层的限制，不是主题字段能修好的问题；极端长内容的截断策略**需按实际版本确认**（必要时缩短译文显示、改用竖排，或向青简反馈）。

### 深浅色环境

- 主题在 `variables` 里为每个令牌写了 `light` / `dark` 两套，跟随青简「设置 → 外观」的 `appearance`（默认 `system`）切换。浅色外观是暖白主色；深色外观是墨炭底，仍保持同一支朱砂红，并用 `@accent_text` 把拼音行、光标、声母提亮，避免红字在深底上看不清。
- 注意不要把浅色的 `#C22133` 直接拿去做深色模式的**文字**：它对深底只有约 2.9:1；本主题里它只负责深色高亮底，深色前景红用 `#FF8B96`（对深色窗体渐变底 7.21–7.86:1）。
- **想锁定暖白外观**：在 `theme.json` 的 `meta` 加 `"appearance": "light"`。青简渲染器会忽略所有 `dark` 分支，系统切到深色时仍显示暖白主题。此改动不需要删除 `dark` 值；如果更想精简，可以自行删除。
- **毛玻璃**：默认**不启用** `material`，因此 macOS / Windows 10 / Windows 11 看到的都是同一套不透明渐变底，且不依赖系统透明效果是否开启。若确实想在 macOS 26+ / Windows 11 上叠系统材质，请同时锁浅色并加上：
  ```jsonc
  "meta": { /* …原字段… */ "appearance": "light" },
  "material": { "kind": "blur", "tint": "#FAF9F8B3" }
  ```
  `kind: "blur"` 是毛玻璃 / Windows 11 亚克力；`kind: "glass"` 是 macOS 26 起的新玻璃（Windows 11 也是亚克力）。`material.appearance` 可写 `auto`（`glass` 缺省）或 `system`（`blur` 缺省）；`meta.appearance` 锁定后材质会跟随锁定的外观。在 Windows 10、系统关闭「透明效果」或生成预览图时，渲染器会回退到 `windows.*.fill` + 描边 + `effects`，所以这三项必须保持不透明——本主题已经写好。该片段已用本机青简解析器试加载通过，但不同系统材质观感需按实际版本与设备确认；作为白主色主题，仍推荐保持默认的无材质版本。

### 对比度核算（WCAG 2.x 相对亮度）

「浅色」按窗体渐变底 `#FAF9F8`（底）与 `#FFFFFF`（顶）中对比度较低者取；「深色」同理取 `#18191C` 与 `#1F2125` 中较低者。高亮行按对应外观的 `accent` 核算；`on_soft_red` / `soft_red` 与 `disabled_*` 是键面配色，按各自底色核算。普通文字目标 ≥ 4.5:1；禁用态与装饰性元素不要求，但保持可辨。

| 前景 / 背景（窗体渐变取较不利端） | 浅色 | 深色 | 说明 |
| --- | ---: | ---: | --- |
| `text` / `surface` | 15.02 | 14.52 | 主文字 |
| `gloss` / `surface` | 7.19 | 9.68 | 译文、次级文字 |
| `faint` / `surface` | 4.60 | 6.31 | 序号、页码、提示 |
| `accent_text` / `surface` | 5.61 | 7.21 | 拼音已敲部分、光标、声母 |
| `hl_text` / `accent` | 5.90 | 5.67 | 高亮候选词、按下键白字、红底白字 |
| `hl_gloss` / `accent` | 5.09 | 4.88 | 高亮行译文 / 辅码 |
| `hl_faint` / `accent` | 4.79 | 4.60 | 高亮行序号 |
| `hl_diff` / `accent` | 4.89 | 4.70 | 高亮行差异字（浅金） |
| `hl_fresh` / `accent` | 5.02 | 4.82 | 高亮行生词译文 |
| `hl_cloud` / `accent` | 4.98 | 4.78 | 高亮行云端候选 |
| `fresh` / `surface` | 5.67 | 7.97 | 非高亮生词译文 |
| `cloud` / `surface` | 6.42 | 7.84 | 非高亮云端候选 / 云朵 |
| `diff` / `surface` | 5.61 | 7.21 | 非高亮差异字 |
| `on_soft_red` / `soft_red` | 7.83 | 8.53 | 键位提示「可接续」 |
| `disabled_text` / `disabled_fill` | 3.39 | 5.32 | 禁用键面文字（有意退后，仍可读） |
| `dim` / `surface` | 2.48 | 2.70 | 到头的翻页箭头（禁用） |

## 安全降级参数

| 想降级 / 调整什么 | 推荐做法 | 备注 |
| --- | --- | --- |
| 去掉毛玻璃、保证各平台一致 | 保持现状：不写 `material`；`windows.vertical` / `horizontal` 的 `fill` 为不透明渐变，保留 1pt `border` 与 `effects` | 这就是系统材质不可用时的回退外观，也是默认外观 |
| 阴影太重 / 老机器开销 | 每个 `effects` 数组只保留第一层贴地影：`{ "type": "drop-shadow", "y": 1, "blur": 2, "color": "@shadow_key" }`；或整体写 `"effects": []` | 去掉阴影后务必保留 `border: { "width": 1, "color": "@edge" }`，否则白底窗口在白色应用上会失去边界 |
| 更「锐利」的全方角外观 | 把 `windows.*.radius`、`status_bar.root.radius`、`panel.radius`、`keyboard.radius` 改成 `0`；把高亮 / 格 / 键 / 胶囊的 `radius`（`components.row`、`components.item`、`components.strip_cell`、`panel.cell_radius`、`panel.pill_radius`、`panel.close_radius`、`keyboard.key_radius`、`menu.radius`、`status-cell` 的强调框）改成 `0` | 只改窗口圆角而保留内部圆角会显得不统一；`status_bar` 的 `radius` 与 `status_bar.root.radius` 是两处 |
| 高亮条不想要滑动 | 删除 `components.row` / `item` / `strip_cell` 中 `id: "highlight"` 节点的 `transition` | 系统开启「减少动态效果」或设置关闭 `animations` 时渲染器本来就会跳过过渡 |
| 系统透明效果关闭 / Windows 10 | 无需额外设置；`material` 未启用，始终画不透明底 | 若你自行加了 `material`，保留 `windows.*.fill` 与 `effects` 作为回退即可 |
| 信息密度更紧 | 减 `windows.vertical.padding`、`table.row_height` 与 `components.*` 的边距，保持字号不变 | 行高不要低于候选 `line_height`（24pt）；否则文字行会互相挤压 |

## 可调参数清单

### 色彩令牌（`theme.json → variables`）

| 想调什么 | 键名 | 默认值（浅 / 深） | 影响 |
| --- | --- | --- | --- |
| 品牌红 · 填充 | `accent` | `#C22133` / `#C62436` | 高亮条、按下键帽、当前分组、面板选中格、状态条强调胶囊；也用于 `underline_color` |
| 品牌红 · 前景 | `accent_text` | `#C22133` / `#FF8B96` | 已敲拼音、拼音光标、键位提示声母、非高亮差异字（经 `diff`）；**深色下不要改回 `accent` 的暗红** |
| 状态条回退强调色 | `status_accent` | `#C22133` / `#FF8B96` | `status_bar.emphasized` 字段（未写 `root` 时的回退路径），同时盖掉底主题遗留的青色；本主题实际由 `status_bar.root` 绘制，当前模式 / 全角胶囊的颜色来自 `accent` + `hl_text` |
| 暖白底 / 纸面 | `surface`、`surface_top` | `#FAF9F8` / `#FFFFFF`；`#18191C` / `#1F2125` | 窗、面板、键盘、状态条的竖向渐变底 |
| 描边 / 分隔 / 中性控件 | `edge`、`divider`、`key` | `#E6DFDC`、`#ECE7E4`、`#F2EFED` / 深色对应值 | 外描边、拼音行下细线、面板与状态条分隔、关闭按钮底 |
| 菜单悬停 | `hover` | `#FBEAEC` / `#3A2429` | 右键菜单鼠标所在行的浅红晕 |
| 文字四档 | `text`、`gloss`、`faint`、`dim` | `#1F2328`、`#4B5563`、`#6B7280`、`#9AA1AB` / 深色对应值 | 主文字 / 译文 / 序号页码 / 到头箭头 |
| 禁用键面 | `disabled_fill`、`disabled_text` | `#F1EFED`、`#7A828D` / `#202226`、`#8D96A2` | 键位提示里拼不出的键 |
| 浅红底与深红字 | `soft_red`、`on_soft_red` | `#FBE9EB`、`#8F1423` / `#3B2328`、`#FFB3BC` | 键位提示「可接续」键 |
| 语义词色 | `fresh`、`cloud`、`diff` | `#A34912`、`#315E8C`、`#C22133` / `#F2A65A`、`#8CB8EE`、`#FF8B96` | 生词译文、云端候选与云朵、非高亮差异字 |
| 高亮行六色 | `hl_text`、`hl_gloss`、`hl_faint`、`hl_fresh`、`hl_cloud`、`hl_diff` | `#FFFFFF`、`#FFE9EB`、`#FFE0E4`、`#FFEACB`、`#DCEEFF`、`#FFE9A0` | 红底上的候选 / 译文辅码 / 序号 / 生词 / 云端 / 差异字；两套外观共用，改 `accent` 后要重新核算 |
| 键帽渐变 | `key_top`、`key_bottom` | `#FFFFFF`、`#F4F1EF` / `#2E3138`、`#26292F` | 键位提示平常键帽 |
| 阴影颜色 | `shadow_key`、`shadow_ambient` | `#1F23281C`、`#1F23281A` / `#00000080`、`#00000066` | 所有 `effects` 引用 |
| 手机键盘令牌 | `kb_board`、`kb_function`、`kb_brand` | `#ECE8E5`、`#DAD5D2`、`#C22133` / `#111216`、`#2A2C32`、`#C62436` | 按文档提供；桌面节点不引用，Android 是否读取需按实际版本确认 |

调色建议：只换红色相时，优先改 `accent` 与 `accent_text`，然后检查 `hl_gloss`、`hl_faint`、`hl_diff` 在红底上是否仍 ≥ 4.5:1；白主色不建议把 `surface` 调成大面积深色或高饱和色。变量只能写字面量，不能写 `@accent` 之类的引用。

### 字体、字号与文字

| 想调什么 | 键名 |
| --- | --- |
| 默认字体回退链 | `text.family`（数组，如 `["PingFang SC", "Microsoft YaHei", "system"]`） |
| 文字笔画粗细观感 | `text.gamma.light` / `text.gamma.dark`（越小越粗；默认 0.88 / 0.82） |
| 候选词字号、行高、字重 | `text.styles.candidate.size` / `.line_height` / `.weight`（默认 18 / 24 / `medium`） |
| 译文、拼音、辅码 | `text.styles.annotation.{size,line_height,weight}`（默认 13 / 17 / `regular`） |
| 序号、页码 | `text.styles.index.{size,line_height,weight}`（默认 12 / 16 / `medium`） |
| 状态条文字 | `components.status-cell` 内 `font` 的内联 `size` / `line_height` / `weight`（13 / 18 / `semibold`）；`status_bar.font` 只是回退字段 |
| 面板 / 键盘字号 | `panel.label_font` / `hint_font` / `item_font` / `wide_item_font`；`keyboard.key_font` / `label_font` / `root_font` |
| 手机候选条字号 | `components.strip_cell` 内两个候选文字节点的内联 `size` / `line_height`（19 / 24）及 `strip_top` 的 `font` |
| 用户设置覆盖 | `[general] candidate_font_size`、`annotation_font_size`、`candidate_font_weight`（0 表示跟随主题）；字体在设置界面「外观 → 字体」选 |

### 尺寸、圆角与间距

| 想调什么 | 键名 |
| --- | --- |
| 竖排窗内边距 / 最小宽度 / 行高 / 圆角 | `windows.vertical.padding`（`[12, 10, 10, 10]`）、`.min_width`（216）、`.table.row_height`（子节点内，34）、`.radius`（10） |
| 横排窗内边距 / 候选行留白 / 项间距 / 译文行 | `windows.horizontal.padding`（`[12, 12, 10, 12]`）、候选行 frame 的 `padding`（`[4, 8, 2, 8]`）与 `gap`（14）、底部 `annotation` 的 `margin` / `padding` |
| 竖排高亮条 | `components.row` 中 `id: "highlight"` 的 `margin`（`[1, -6, 1, -6]`）、`radius`（6） |
| 竖排序号 / 候选 / 译文间距 | `components.row` 中 index `margin`（`[10, 0, 0, 0]`）、`use word` 的 `margin`（`[5, 0, 0, 8]`）、`annotation` 的 `margin`（`[8, 0, 0, 8]`） |
| 横排单项与高亮条 | `components.item.padding`（`[5, 0, 5, 0]`）、`inset`（`[0, -6, 0, -6]`）、`radius`（6）、序号 `margin`（`[9, 4, 0, 0]`） |
| 翻页器 | `components.pager.gap`、页码 `margin`、左右图标 `size` / `height` |
| 面板格子、胶囊、标签与关闭钮 | `panel.padding`、`cell`、`cell_gap`、`cell_radius`、`pill_padding_x`、`pill_padding_y`、`pill_gap`、`pill_radius`、`tab_gap`、`underline`、`section_gap`、`close_size`、`close_radius` |
| 键位提示键盘 | `keyboard.key_width`、`key_height`、`root_key_width`、`root_key_height`、`gap`、`padding`、`radius`、`key_radius` |
| 状态条 | `status_bar.root.padding`（`[5, 6, 5, 6]`）、`status_bar.root.radius`（10）；`components.status-cell` 的格内 `padding` / `height`、强调胶囊 `inset`（`[2, 5, 2, 5]`）与 `radius`（6） |
| 右键菜单 | `menu.radius`（8）、`menu.border_width`（1） |
| 主题元数据 | `meta.appearance`（加 `"light"` 锁白）、`meta.version`、`meta.min_qingjian`、`meta.tags`（取自主题仓库 `tags.json`）、`meta.author_url`；改 `meta.id` 时目录名必须一起改 |

### 阴影与动效

| 想调什么 | 键名 |
| --- | --- |
| 阴影颜色 | `variables.shadow_key`（贴地短影）、`variables.shadow_ambient`（环境长影） |
| 窗口 / 面板 / 键盘 / 状态条阴影 | 各自的 `effects` 数组：当前两层为 `{ type: "drop-shadow", y: 1, blur: 2, color: "@shadow_key" }` 与 `{ type: "drop-shadow", y: 8, blur: 22, color: "@shadow_ambient" }` |
| 高亮条与状态胶囊小阴影 | `components.row` / `item` / `strip_cell` 的 highlight 节点、`components.status-cell` 的 `emphasized` 节点 |
| 高亮滑动时长 / 缓动 | `components.row`、`components.item`、`components.strip_cell` 中 `highlight` 的 `transition.duration`（120ms）、`.easing`（`ease-out`，或 `linear` / `ease` / `ease-in` / `ease-in-out` / 四数贝塞尔） |
| 系统材质（可选，默认关闭） | 顶层 `material.kind`（`blur` / `glass`）、`material.tint`、`material.appearance`（`auto` / `system`）；详见「深浅色环境」 |

## 验证记录

- 用本机青简 0.4.2-dev 的 `qingjian-server.exe --theme-preview` 渲染 10 张显示面预览（`vertical` / `horizontal` / `panel` / `keyboard` / `status` × 浅 / 深），退出码 0；如「版本与平台」所述，该 dev 构建只识别旧键 `status`，渲染时用临时副本以旧键喂入同一棵 `status_bar.root` 节点树，正式文件只写 `status_bar`。封面 `preview/cover.png`（1200×630）再用这些真实预览排版合成。
- 用青简主题仓库当前的 `tools/check.py` 校验 `themes/zhusha`：通过（含 README、预览命名、封面尺寸、id / 版本 / 描述长度、`tags.json` 标签、`author_url`、`min_qingjian`、`status_bar` 新键与附件体积等规则）。
- 额外脚本检查：JSONC 去注释后可被标准 JSON 解析；没有重复键；节点里实际引用的 30 个变量名全部有定义，无悬空引用；`kb_board` / `kb_function` / `kb_brand` 为按文档保留的手机端令牌，不被桌面节点引用；内置底主题的 `status_accent` 也已被本主题的朱砂红覆盖，没有青色残留。
- 额外脚本按 WCAG 2.x 相对亮度核算上表全部对比度；可选 `material` + `meta.appearance: "light"` 片段用本机青简解析器试加载通过（只生成 5 张浅色预览），但未在 macOS 26 上实测系统玻璃效果。
- 未做的验证：本机没有青简 0.4.2 正式版安装包，未在 0.4.2 正式版、macOS、Linux 桌面、Android 实机上安装运行；没有逐一测试所有输入方案（全拼 / 双拼 / 五笔 / 混输）下的动态输入，仅以官方样例帧的预览为准确认视觉。正式提交的 `status_bar` 写法与加载由 0.4.2 文档 / 源码及 PR 的 CI 渲染任务复核。

## 许可与素材

- 主题配置、文档与封面排版：由 Aleks（GitHub [@bytebug-sudo](https://github.com/bytebug-sudo)）在 AI 助手协作下编写，以 `GPL-3.0-or-later` 发布，全文见 `LICENSE`。这是与青简本体一致的许可证，也便于投稿到官方主题合集；如需改为 MIT 等其它许可证，请先确认衍生关系并同步修改 `meta.license` 与 `LICENSE`。
- 图片素材：主题本身**不含任何图片或字体文件**，不引用外部图片；`preview/` 里的显示面图片由本机青简渲染器（`--theme-preview`）生成（不是 AI 生成的位图），封面由本地排版脚本用这些真实预览与系统字体生成。主题配置与封面排版脚本含 AI 辅助，但没有任何 AI 生成的图像素材。
- 青简（Qingjian）名称与内置主题的相关权利归其作者所有；本主题是非官方的社区风格主题，配色与布局为本项目原创，没有复制任何内置主题的图片素材。
- 投稿到 `qingjian-themes` 即表示同意该仓库 README「许可」一节的授权：青简项目及其维护者运营的网站与工具可以展示、分发本主题，并用它生成预览图与缩略图；主题本身仍按 `GPL-3.0-or-later` 发布。

## 更新记录

- **1.0.0**（2027-01-01）：首个版本，主题 id `zhusha`、显示名「朱砂白」。完整浅色 / 深色调色板、竖排 / 横排 / 手机候选条、符号面板、键位提示键盘、Windows 悬浮状态条（`status_bar`）与右键菜单；含 10 张真实预览与 1200×630 封面。
