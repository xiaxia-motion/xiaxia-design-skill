# 夏夏设计工坊使用指南

[回首页](README.md) · [打开图鉴](https://xiaxia-motion.github.io/xiaxia-design-skill/) · [让我一步步选](https://xiaxia-motion.github.io/xiaxia-design-skill/#start) · [下载 Skill](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip)

## 选一种用法

| 我现在想做的事 | 怎么开始 |
| --- | --- |
| 已有产品想换 UI | [试改一页再决定](#改造已有产品)，保留原业务和数据。 |
| 要做的组件没搜到 | [描述操作和限制](#补齐缺少的组件)，由 AI 补齐交互并测试。 |
| 只想拿到成品 | [打开图鉴](https://xiaxia-motion.github.io/xiaxia-design-skill/)，挑款、试玩、下载。用浏览器打开 HTML，或用演示软件打开 PPTX。 |
| 想请 AI 帮我改 | 选择「改需求」，写清要改的内容。复制整段提示词，发给能读文件、运行 Python 3 的 AI 工具。 |
| 只有一个模糊想法 | [跟着选](https://xiaxia-motion.github.io/xiaxia-design-skill/#start)，或复制下面的「先问再做」提示词。 |
| 想反复使用 | [导入 Skill](#导入后怎么说)，或[在本机运行](#本地运行)。 |

### 先问再做

把第一行改成你的想法，例如「我开了一家咖啡店，想让客人看菜单」。把三行一起发给 AI。

```text
我想给别人看我的作品，还没想好用什么形式。
请下载解压，先读 SKILL.md 和目录。每次只问一个影响结果的问题，已说明的内容不用再问。先确认受众和想让对方做的事，再从库中推荐三个真实方案，说明差别，给我编号选择。确认外观、内容和交付格式后再制作。暂时缺的素材标为示例。不安装，不发布，不付费。
https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip
```

**例如，给摄影师做作品集。** 你可以这样回答。

| AI 想确认 | 你可以怎么回 |
| --- | --- |
| 给谁看？ | 我想把近期人像和街拍给客户看。 |
| 最重要的动作？ | 先按分类筛选，再点开照片看大图。 |
| 喜欢哪种感觉？ | 我喜欢[电影胶片](https://xiaxia-motion.github.io/xiaxia-design-skill/#site/portfolio/film)，先给我看看和[瑞士网格](https://xiaxia-motion.github.io/xiaxia-design-skill/#site/portfolio/swiss)的差别。 |
| 内容和交付？ | 站名叫「蓝调时刻」。照片先用示例，我自己换。确认，开始制作，给我可编辑的 HTML。 |

收到网页后，在浏览器点「改内容」换图，再点「应用修改」和「保存网页」。自己留可编辑版，给别人看用展示版。关闭前重新打开下载的文件，检查图片、分类、文案和联系方式。示例不会替你部署网站。

## 改造已有产品

先在[门店订单示例](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/renew.html)点「改造前」和几种风格，改一次订单数量，再切换风格。示例使用虚构数据，刷新后重置。页面不会读取、上传或改动你的项目。

1. **准备项目。** 在能访问源码的 AI 编程工具里打开项目，先保存手头的工作。使用私有项目时按团队的数据规则处理，勿把账号、密钥、用户数据发给公共服务。只有截图时说「只做效果预览，不改源码」。
2. **说一句需求。** 在示例中选中喜欢的风格，点「复制完整指令」，发到刚才的项目里。已经导入技能的用户可以直接说「把这个产品的全套 UI 换成液态玻璃，先让我看一页，保留业务」。未决定风格就说「先给我三个方向，说清区别」。
3. **先看真页面。** AI 会对照页面、路由和已有组件盘点，区分能复用、需要适配、待补齐和必须保留的部分。选款页使用示例数据。选好方向后，让 AI 在你产品最常用的一页展示前后对比。只想改一页就点名这一页。也可以说「只给方案」或「整套直接做完」。
4. **确认再铺开。** 满意后回复「按这版改其余页面。保留操作路径、权限和数据，缺少的组件用同一套风格补齐」。不满意可以直接说「保留蓝色，表格紧凑一点，删除按钮留红色」。全站共享的样式可能同时影响多个页面。
5. **验收和撤回。** 让 AI 列出改过的页面、没覆盖的部分、实际测过的操作和撤销方式。试一次正常操作、一次被拒绝的操作和一次窄屏使用。样式撤销只移除这次添加的样式层，另外编写的组件和布局需按各自的改动单独撤回。

**适用范围**　Web 项目可在合适的 HTML 入口或全局 CSS 上试用样式。React、Vue 等项目要确认实际导入和运行结果。原生应用、小程序、自绘控件需要由 AI 按项目框架和组件接口适配。仅有截图、网址或不支持改代码的工具时，能做的是设计和预览。

## 补齐缺少的组件

找不到准确的名字，直接说「谁要做什么、操作后会怎样、什么情况要拦住」。可以先[试操作](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html)，再复制完整指令，把第一行改成你的场景。

| 想做的事 | 可以试玩 | 验收时试一试 |
| --- | --- | --- |
| 安排时间 | [排班](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#roster) · [日期范围](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#range) | 同一人的夜班跨到次日，早班冲突能否被拦住？ |
| 管理项目 | [甘特图](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#gantt) · [任务看板](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#board) · [流程编排](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#flow) | 让任务相互依赖，能否发现循环并保留原计划？ |
| 批量操作 | [订单工作台](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#orders) · [库存树表](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#tree) | 批量修改时，能否保留只读行？ |
| 处理图片与手写内容 | [签名板](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#signature) · [文件预览](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#files) · [头像裁剪](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#crop) | 撤销一笔、移除图片、下载裁剪后的 PNG。 |
| 让几个控件一起工作 | [开关与音量](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#control) · [甘特图与看板](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#sync) | 关掉开关再打开，音量还在吗？移动卡片时，时间轴会同步吗？ |

**库里完全没有也能提要求。** 例如把下面三行一起发给能编写和运行代码的 AI。

```text
做个能交互的影院选座图。已售的座位不能选，每次最多选两个，提交前能撤回一步。
请下载解压，读 SKILL.md。库里没有就按同一风格补做。用虚构数据，测试超额选择和撤回，给我可离线打开的 HTML。不发布，不付费。
https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip
```

已有产品时，改成「在我现有预约页接入选座，沿用原来的场次和预约记录」。AI 会先检查项目里已有的实现。模板只覆盖部分需求时，AI 还需写完剩余逻辑并验证。示例的退款、订单、排班仅在本页演示。真实交易、权限、保存和同步需要原项目支持。

只看到 `needs_source` 时，先在 AI 工具里打开目标项目。看到 `needs_implementation` 表示具体要求超出了预置模板，可继续说「请按补齐流程把缺的交互写完，逐条测试，交付能用的文件」。只运行单个脚本无法替 AI 编写任意新功能。

## 跟着选怎么走

打开[跟着选](https://xiaxia-motion.github.io/xiaxia-design-skill/#start)，试着做一套答辩 PPT。

1. 选「做 PPT」→「路线图」。一张缩略图代表一种版式，可以继续换主题。
2. 「全部 40 种」里选「山水长卷」。想先拿一页，点「完整预览」→「下载示例 PPTX」。
3. 想做一套，点「就用这款」→「扩成同主题 4 页 PPT」，填入标题和内容。已进完整预览时，先点「跟着选」回到刚才的步骤。没想好的部分可以选「先让 AI 问我」逐项确认。
4. 根据手头工具选「含下载链接」「附上 ZIP」或「已导入 Skill」，点「复制完整提示词」。发送给自己的 AI，检查收到的 PPTX 是否有四页、文字能否修改。

图鉴只负责选款、下载原版和准备提示词，不会自动向 AI 发送内容。关闭页面前请把需要的提示词保存好。

## 导入后怎么说

在支持自定义技能的工具中，用[正式压缩包](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip)。按工具要求导入 ZIP 或解压后的 `xiaxia-design` 文件夹，确认里面有 `SKILL.md`、`scripts` 和 `assets`。保留原有目录结构。仓库的 Code → Download ZIP 还包含预览和文档，请用上面的正式包。

在任务里选中 `xiaxia-design`，或在第一句话写「请使用 xiaxia-design」。已经读过本包的同一次任务可继续说需求。新会话里要确保 AI 仍能访问这个技能。能导入文本的工具未必能运行脚本，遇到限制可直接下载图鉴中的示例。

| 想做的作品 | 直接对 AI 说 |
| --- | --- |
| [UI 控件](https://xiaxia-motion.github.io/xiaxia-design-skill/#ui/switch/glass) | 把夜灯开关做成玻璃、包豪斯、水墨、像素四款。放进一个页面，能对比手感、单独下载。 |
| [交互动效](https://xiaxia-motion.github.io/xiaxia-design-skill/#fx/26-switch-lamp) | 用 26-switch-lamp 做拉绳台灯，拉一下开灯，再拉一下关灯，给我离线 HTML。 |
| [演示文稿](https://xiaxia-motion.github.io/xiaxia-design-skill/#ppt/process/ink) | 用水墨主题做《江南的春天》，按封面、左右双栏、路线图、结尾排四页，给我可编辑的 PPTX。 |
| [封面海报](https://xiaxia-motion.github.io/xiaxia-design-skill/#poster/album/bauhaus/3x4) | 做 3∶4 的包豪斯专辑封面《沿海公路》，给我能换照片、改文字、导出 PNG 的 HTML。 |
| [动态背景](https://xiaxia-motion.github.io/xiaxia-design-skill/#bg/lotus/left) | 做一个金鳞莲塘动态背景，左侧留白，不放文字，可以全屏播放和存 4K 图片。 |
| [完整应用](https://xiaxia-motion.github.io/xiaxia-design-skill/#app/focus) | 用包豪斯专注钟模板，保留旋钮调时、暂停、继续和五秒演示。 |
| [可编辑网站](https://xiaxia-motion.github.io/xiaxia-design-skill/#site/cafe/linen) | 给「微光咖啡」做一张亚麻风的菜单。只放拿铁 19.99 元、美式 16 元，保留数量和备注。请用我的资料生成，核对两杯拿铁加一杯美式的合计。 |

想要指定画面时，在图鉴选定样例和外观，点「改需求」，选择「已导入 Skill」再复制。图鉴会带上精确编号，不需要记命令。点「分享」可发出该款链接，不含你输入的资料。

## 文件怎么用

- **网页与应用**　下载 HTML 后用浏览器打开。完整播放器和音乐小站能导入自己的歌曲，普通播放控件只模拟进度。临时歌曲、购物袋、留言和当次收藏不会随页面导出。价格与数量请核对。收款、订单、发信和登录需另接服务。
- **PPT**　默认下载当前单页。要一套，在样例旁点「搭配四页」，或在「跟着选」最后一步勾选「扩成同主题 4 页 PPT」，再复制提示词。标题和形状能单独编辑，部分插画可以取消组合。图表没有 Excel 联动，换数字时请同步修改图形或用新数据重新生成。
- **海报与背景**　拿到的是网页。海报在页面内改图、改字，再导出 PNG。动态背景可以全屏放映，也可保存 3840 × 2160 静帧。静帧没有动画。
- **保留修改**　图鉴外层的「下载示例」保存原版。预览里改过的网页和海报要用作品内部的保存或导出按钮。切换模板前先保存，每个用途分开存。发给别人前检查照片与个人信息。

## 查完整目录

[看用途总览](https://xiaxia-motion.github.io/xiaxia-design-skill/#all) · [按名称、编号和风格查 4,020 种组合](https://xiaxia-motion.github.io/xiaxia-design-skill/#index)

**例子**　搜「水墨」会同时看到水墨控件、独立动效、PPT 和海报。把类别切到「PPT」，选「山水长卷」，再点「路线图」。想换版式，点「返回筛选结果」就能接着选。网站和完整应用从[用途总览](https://xiaxia-motion.github.io/xiaxia-design-skill/#all)里进入。

[控件与动效编号](xiaxia-design/references/catalog.md) · [演示文稿](xiaxia-design/references/deck.md) · [封面海报](xiaxia-design/references/poster.md) · [背景](xiaxia-design/references/backdrop.md) · [网站资料格式](xiaxia-design/references/websites.md)

<details>
<summary>浏览风格、PPT、封面和背景的代表作</summary>

![40 种界面风格](preview/styles.jpg)
![演示文稿样例](preview/deck.jpg)
![海报样例](preview/poster.jpg)
![动态背景静帧](preview/backgrounds.jpg)

</details>

## 下载或生成有问题

- **图鉴暂时打不开**　可以[单独打开播放器](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/player.html)或[直接下载可编辑网站](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v4.0.0/xiaxia-sites.html)。如果只能打开 GitHub，进[播放器文件页](https://github.com/xiaxia-motion/xiaxia-design-skill/blob/main/docs/examples/player.html)，点文件右上方的下载图标（Download raw file），再用浏览器打开。
- **AI 无法访问 GitHub**　把最后一行换成[备用下载地址](https://raw.githubusercontent.com/xiaxia-motion/xiaxia-design-skill/main/xiaxia-design.zip)。仍然失败时下载 ZIP 作为附件，在图鉴点「改需求」→「附上 ZIP」，复制后连同附件发送。
- **只拿到了代码**　请告诉 AI「请实际运行模板脚本，检查输出，只交付可以下载的文件。如果不能执行，请直接说明」。遇到不支持执行的工具，可以使用图鉴或本地运行。
- **返回的效果和选款不一样**　核对样例与风格，再复制完整提示词。选「含下载链接」就保留末行网址，选「附上 ZIP」要同时上传文件，选「已导入 Skill」要在当前任务启用技能。可以补一句「请按指令里的编号调用原版模板」。
- **跟原视频操作**　[视频同款 · 落日邮局](README.md#视频同款--落日邮局)沿用视频中的完整提示词。原片使用豆包电脑版的「工作」→ 新建任务 →「云电脑」，把完整提示词和下载链接一起发送，下载返回的 HTML。这个入口无需手动导入技能。账号、工具权限与网络可能影响结果。
- **原地址里的版本号**　链接里的 v2.0.1 是视频入口，现提供 [v4.0.0 完整包](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v4.0.0/xiaxia-design.zip)。之前保存在电脑上的文件不会自动更新。[原入口说明](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/tag/v2.0.1) · [固定 v3.0.0](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v3.0.0/xiaxia-design.zip) · [历史 v2.0.1 原包](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v2.0.1/xiaxia-design-v2.0.1.zip) · [校验文件](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/SHA256SUMS)

## 本地运行

下载并解压 [xiaxia-design.zip](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip)，进入有 `SKILL.md` 的 `xiaxia-design` 文件夹。在这里打开终端，电脑需要 Python 3。以下命令任选一条，文件写在当前目录。Windows 上可按本机情况用 `py -3` 代替 `python3`。同名文件已存在时请换文件名。

```sh
python3 scripts/ui.py --app player --title 落日邮局 --out player.html
python3 scripts/ui.py --style glass,bauhaus,ink,pixel --role switch --title 夜灯 --out switches.html
python3 scripts/ui.py --special 26-switch-lamp --out lamp.html
python3 scripts/webpage.py --kind portfolio --style film --out site.html
python3 scripts/deck.py --theme ink --title 江南的春天 --pages cover,split,process,closing --out spring.pptx
python3 scripts/poster.py --theme bauhaus --template album --title 沿海公路 --ratio 3:4 --out poster.html
python3 scripts/backdrop.py --scene lotus --layout left --out lotus.html
```

生成脚本可用 `--list` 查目录，项目盘点与改造脚本用 `--help`。使用示例与具体参数见[技能说明](xiaxia-design/SKILL.md)。

### 在本机试改和撤销

不写代码也可以直接把[首页完整指令](README.md#已有产品怎么改)发给 AI。以下为手动操作示例。把 `../my-app` 换成产品目录，用独立工作目录存放选款页和清单。应用前确认备份和真实页面范围。

```sh
python3 scripts/ui.py "把我现有产品改成液态玻璃" --project ../my-app --out choices.html
python3 scripts/project.py apply ../my-app --plan choices.json --style glass --page index.html
```

打开 `choices.html` 看方向。第二条只预演。核实入口和范围后在末尾加 `--confirm` 写入。用同一份清单和风格核对或撤销。

```sh
python3 scripts/project.py verify ../my-app --plan choices.json --style glass --page index.html
python3 scripts/project.py undo ../my-app --plan choices.json --style glass --page index.html --confirm
```

多页站试改成功后可改用 `--all-pages`，覆盖可核实的 HTML 入口。全局样式入口可用 `--css src/styles.css`，先确认项目确实加载该文件。单页应用的入口可能影响所有路由。新增页面或业务脚本变动会中止核对，目标入口有后续编辑时撤销也会停止。保留原清单并先核实差异。

```sh
python3 scripts/craft.py --list
python3 scripts/ui.py "做个甘特图和任务看板，拖动卡片改时间后两边一起更新" --out plan.html
python3 scripts/ui.py "双月日期范围，今天之前灰掉，最长 3 天" --out dates.html
```

[完整改造流程](xiaxia-design/references/renew.md) · [补齐与自定义组件](xiaxia-design/references/complete.md)

## 来源与许可

由夏夏的 AI 灵感制作。项目与示例所提品牌无隶属关系。[MIT 许可](LICENSE)适用于本仓库代码，再分发代码或实质性片段时请保留版权及许可全文。部分设计参考记录在 [library.json](xiaxia-design/assets/library.json) 的 refs 和导出注释中。自行添加的照片、音乐、字体和商标请确认使用权。
