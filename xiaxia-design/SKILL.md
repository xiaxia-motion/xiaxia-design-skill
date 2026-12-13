---
name: xiaxia-design
description: 夏夏设计工坊。按中文需求调用前端交互、演示文稿、封面海报和动态背景。用于制作苹果透明玻璃风音乐播放器「落日邮局」、包豪斯专注钟、旅行手账、同一控件多风格对比、手感动效特写、可编辑 PPTX、封面图或会动的投屏背景。使用自带本地模板和 Python 标准库，交付可下载的离线文件。
---

# 夏夏设计工坊

先判断用户要哪一种成品，再选下面的一条命令。切换到含本文件的目录，以 Python 3 运行相对路径，输出到本次任务可下载的新文件名。命令参数要安全传入，勿把用户文案拼成可执行命令。无需安装依赖、登录或联网。只读需要的词表，遇到不确定的编号先运行对应脚本的 `--list`。

## 完整应用

- 音乐、玻璃播放器、落日邮局或拖动昼夜用 `python3 scripts/ui.py --app player --title 落日邮局 --out player.html`。可拖动进度改变天色，切换内置三首合成曲、播放、收藏和导入本地音频。导入曲只在当前页面使用，收藏取决于浏览器本地存储。不要要求用户将歌曲上传到对话。
- 包豪斯旋钮专注钟用 `python3 scripts/ui.py --app focus --title 专注一刻 --out focus.html`。可转动调时、暂停、继续、归零和做五秒演示。
- 剪纸旅行手账用 `python3 scripts/ui.py --app journal --title 海岛来信 --out journal.html`。可翻页、点票根盖章、编辑记录、导出副本。

要求真实操作时优先用上述完整应用。原样调用时保留模板脚本、样式与许可。仅需改名字就用 `--title`，建议 2 到 10 个字。需要换配色等定制时只改输出副本，保留交互逻辑并说明改动。

## UI 组件和动效特写

- 先看[风格、功能和特写](references/catalog.md)。苹果透明玻璃、毛玻璃、iOS 选 glass，柔和浮雕选 soft，黑白极简选 minimal。沿用原创图形，无需品牌商标。只说苹果透明玻璃风可运行 `python3 scripts/ui.py "苹果透明玻璃风" --out ui.html`，默认展示四个控件。
- 并排试不同手感用 `python3 scripts/ui.py --style glass,bauhaus,ink,pixel --role switch --title 一颗开关 --out compare.html`。风格和功能都可用英文逗号分隔，多选取全部组合，单次最多 50 件。单件可独立下载。普通控件可用 `--items 春,夏,秋,冬,晨,暮` 替换六项短标签。普通播放器仅模拟进度，图表和表单使用示例数据。
- 独立特写用 `python3 scripts/ui.py --special 27-progress-zipper --out zipper.html`。琴弦音量用 28-volume-string，吊灯开关用 26-switch-lamp，发光水母用 xs-particles-medusa。更改文案要在输出副本完成。
- 如需接入现有项目，先读目标结构，保持原业务数据与事件，按授权接入单件或用 iframe 隔离。不要将并排展示说成已连通的应用。

## 演示、海报和背景

- 要 PPT、路演、课堂页面或汇报图表，先看[演示文稿](references/deck.md)。`python3 scripts/deck.py --theme ink --title 江南的春天 --pages cover,data,process,background --out spring.pptx`。可添加 `--svg-dir pages` 逐页保存矢量图。用文档的数据格式写入用户内容，保留原生文字、形状。图表由输入数据生成，修改数字需要重新生成图形。示例数值须明确标注，缺少真实数据时勿杜撰结论。
- 要社媒封面、邀请函或海报，先看[封面海报](references/poster.md)。`python3 scripts/poster.py --theme bauhaus --template album --title 沿海公路 --ratio 3:4 --out poster.html`。交付可编辑页面，需要图片时用页面的 PNG 导出功能，无法操作浏览器时告诉用户在哪里导出。
- 要舞台大屏、直播壁纸或 PPT 背景图，先看[动态背景](references/backdrop.md)。`python3 scripts/backdrop.py --scene aurora --layout full --title 极光之夜 --out sky.html`。可暂停、隐藏工具栏、全屏和保存 4K PNG。没有标题时省略该参数。网页保留动画，PNG 为静态图。

## 交付检查

按目标提供真实文件，说明最关键的一个操作及实测范围。能预览时检查离线打开、主要交互和窄屏。无预览条件时明确告知。不能执行 Python 时，仅完整应用可复制 assets 下同名 HTML 并将 __TITLE__ 换成 HTML 转义后的标题，特写可复制 assets/special 内对应文件，两者须附 assets/LICENSE.txt 的许可注释。其余组合依赖脚本，执行受限或下载失败请直说。保留代码来源和许可，不代替用户公开发布。

可选范围为 40 种 UI 风格 × 50 类功能、60 件特写、40 套幻灯片主题 × 25 种页面、40 套海报主题 × 12 种用途、40 个动态场景 × 12 种构图，合计 4,020 种设计组合。三款完整应用另外提供。
