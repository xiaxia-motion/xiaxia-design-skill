# 夏夏设计工坊使用指南

[回首页](README.md) · [打开图鉴](https://xiaxia-motion.github.io/xiaxia-design-skill/) · [让我一步步选](https://xiaxia-motion.github.io/xiaxia-design-skill/#start) · [下载 Skill](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip)

## 选一种用法

| 我现在想做的事 | 怎么开始 |
| --- | --- |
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

- **图鉴暂时打不开**　可以[单独打开播放器](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/player.html)或[直接下载可编辑网站](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v3.0.0/xiaxia-sites.html)。如果只能打开 GitHub，进[播放器文件页](https://github.com/xiaxia-motion/xiaxia-design-skill/blob/main/docs/examples/player.html)，点文件右上方的下载图标（Download raw file），再用浏览器打开。
- **AI 无法访问 GitHub**　把最后一行换成[备用下载地址](https://raw.githubusercontent.com/xiaxia-motion/xiaxia-design-skill/main/xiaxia-design.zip)。仍然失败时下载 ZIP 作为附件，在图鉴点「改需求」→「附上 ZIP」，复制后连同附件发送。
- **只拿到了代码**　请告诉 AI「请实际运行模板脚本，检查输出，只交付可以下载的文件。如果不能执行，请直接说明」。遇到不支持执行的工具，可以使用图鉴或本地运行。
- **返回的效果和选款不一样**　核对样例与风格，再复制完整提示词。选「含下载链接」就保留末行网址，选「附上 ZIP」要同时上传文件，选「已导入 Skill」要在当前任务启用技能。可以补一句「请按指令里的编号调用原版模板」。
- **跟原视频操作**　[视频同款 · 落日邮局](README.md#视频同款--落日邮局)沿用视频中的完整提示词。原片使用豆包电脑版的「工作」→ 新建任务 →「云电脑」，把完整提示词和下载链接一起发送，下载返回的 HTML。这个入口无需手动导入技能。账号、工具权限与网络可能影响结果。
- **原地址里的版本号**　链接里的 v2.0.1 是视频入口，现提供 v3.0.0 完整包。之前保存在电脑上的文件不会自动更新。[原入口说明](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/tag/v2.0.1) · [固定 v3.0.0](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v3.0.0/xiaxia-design.zip) · [历史 v2.0.1 原包](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v2.0.1/xiaxia-design-v2.0.1.zip) · [校验文件](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/SHA256SUMS)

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

每个脚本均支持 `--list`。使用示例与具体参数见[技能说明](xiaxia-design/SKILL.md)。

## 来源与许可

由夏夏的 AI 灵感制作。项目与示例所提品牌无隶属关系。[MIT 许可](LICENSE)适用于本仓库代码，再分发代码或实质性片段时请保留版权及许可全文。部分设计参考记录在 [library.json](xiaxia-design/assets/library.json) 的 refs 和导出注释中。自行添加的照片、音乐、字体和商标请确认使用权。
