# 夏夏设计工坊

给已有产品换整套 UI，按需补齐缺少的交互组件。也能从零做网站、动效、PPT、海报和动态背景。

**[打开在线图鉴](https://xiaxia-motion.github.io/xiaxia-design-skill/)**　·　[下载 Skill](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip)　·　[视频同款「落日邮局」](#视频同款--落日邮局)　·　[完整教程](GUIDE.md)

| 你想做什么 | 先点这里 | 下一步 |
| --- | --- | --- |
| 给已有产品换 UI | [同一套订单，切换三种风格](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/renew.html) | 选中风格，点「复制完整指令」，发给能打开你项目的 AI。 |
| 需要一个库里没见过的组件 | [试试排班、流程图、签名板和联动看板](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html) | 选最接近的，复制后把第一行改成你想要的操作。 |
| 找现成设计 | [查 4,020 种组合](https://xiaxia-motion.github.io/xiaxia-design-skill/#index) | 搜「拉链」「摄影作品集」或「水墨 PPT」，打开样例试玩、下载。 |
| 没想好用什么 | [跟着选](https://xiaxia-motion.github.io/xiaxia-design-skill/#start) | 选用途和外观，或让 AI 先给三个方案。 |

直接试玩无需安装。要 AI 生成文件，请用能下载解压并运行 Python 3 的工具。已导入 Skill 的用户可以直接说需求。[链接打不开怎么办？](GUIDE.md#下载或生成有问题)

## 已有产品怎么改

在能读写你项目的 AI 工具里打开项目，把这三行一起发给它。没定风格，就把第一句换成「先给我三个方向，再试改一页」。

```text
把这个产品的全套 UI 换成液态玻璃。先试改最常用的一页，给我看前后对比，我确认后再改其他页面。
请下载解压，读 SKILL.md。保留原来的业务、数据、接口和权限，缺的交互按同一风格补齐。实际测试后告诉我怎么撤销。不发布，不付费。
https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip
```

[![同一个虚构门店的订单页，依次为改造前、液态玻璃、极光弥散。点击操作](preview/renew.png)](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/renew.html)

**试个细节**　在[门店示例](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/renew.html)里把第一笔订单的数量从 2 改为 3，换个风格再点「报表」。销售额应从 ¥4,515 变成 ¥5,775，已签收的订单仍不能编辑。只有截图也可以先看改版效果，真正接入需要源码。

## 没有合适的组件怎么办

说清楚你要做什么、什么情况下不能做。例如「帮我补个选座图。已售座位不能选，每次最多选两座，提交前能撤回一步。」

Skill 会引导 AI 先检查原项目和现成组件，能复用的接着用，缺的部分按同一风格写出来并测试。能否接入真实数据取决于项目和工具权限。[查看补齐方法与边界](GUIDE.md#补齐缺少的组件)

v4 增加了 [10 个交互示例和 2 个联动示例](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/plus.html#sync)，可以切换 40 种外观。原图鉴仍按 [4,020 种设计组合](https://xiaxia-motion.github.io/xiaxia-design-skill/#all)计数，网站、完整应用和这些新增示例单列。

## 视频同款 · 落日邮局

[打开音乐播放器](https://xiaxia-motion.github.io/xiaxia-design-skill/#app/player)，点播放，再拖动波形。太阳会随进度落下，海面从白天变到夜晚。想用自己的歌，点「下载示例」，用浏览器打开下载的文件，再点「导入音乐」。[单独打开播放器](https://xiaxia-motion.github.io/xiaxia-design-skill/examples/player.html)

也可以把下面三行一起发给 AI，**保留最后一行链接**。收到 HTML 文件后下载，用浏览器打开。

```text
用这个技能里的玻璃播放器模板做一台「落日邮局」。拖动进度能切换昼夜，还能导入自己的歌。
请下载解压，按 SKILL.md 原样生成，只给我离线 HTML。不安装，不发布，不付费。
https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v2.0.1/xiaxia-design.zip
```

[![拖动波形切换昼夜，点击试玩「落日邮局」](preview/sunset.webp)](https://xiaxia-motion.github.io/xiaxia-design-skill/#app/player)

## 按用途选

| 你要做什么 | 先试这一款 | 还有哪些 |
| --- | --- | --- |
| 界面控件 | [液态玻璃开关](https://xiaxia-motion.github.io/xiaxia-design-skill/#ui/switch/glass) | [50 类功能 × 40 种风格](https://xiaxia-motion.github.io/xiaxia-design-skill/#ui) |
| 交互动效 | [金属拉链进度条](https://xiaxia-motion.github.io/xiaxia-design-skill/#fx/27-progress-zipper) | [60 个独立动效](https://xiaxia-motion.github.io/xiaxia-design-skill/#fx) |
| 可编辑 PPT | [水墨路线图](https://xiaxia-motion.github.io/xiaxia-design-skill/#ppt/process/ink) | [25 种版式 × 40 套主题](https://xiaxia-motion.github.io/xiaxia-design-skill/#ppt) |
| 封面海报 | [包豪斯专辑封面](https://xiaxia-motion.github.io/xiaxia-design-skill/#poster/album/bauhaus) | [12 种用途 × 40 套主题](https://xiaxia-motion.github.io/xiaxia-design-skill/#poster) |
| 动态背景 | [金鳞莲塘 · 左侧留白](https://xiaxia-motion.github.io/xiaxia-design-skill/#bg/lotus/left) | [40 个场景 × 12 种构图](https://xiaxia-motion.github.io/xiaxia-design-skill/#bg) |
| 单页网站 | [胶片摄影作品集](https://xiaxia-motion.github.io/xiaxia-design-skill/#site/portfolio/film) | [7 类网站](https://xiaxia-motion.github.io/xiaxia-design-skill/#site) |
| 完整应用 | [剪纸旅行手账](https://xiaxia-motion.github.io/xiaxia-design-skill/#app/journal) | [3 款应用](https://xiaxia-motion.github.io/xiaxia-design-skill/#app) |

找指定款时，打开[组合清单](https://xiaxia-motion.github.io/xiaxia-design-skill/#index)，选「PPT」并搜索「水墨」，就能看到同一主题下的 25 种版式。点[路线图](https://xiaxia-motion.github.io/xiaxia-design-skill/#ppt/process/ink)试效果，再按需换主题。海报可在网页里导出 PNG，动态背景可保存 4K 静帧。

## 一句话建站

只有一句「我想做一个网站」也能开始。把下面整段发给 AI，逐项选用途、风格和内容。满意后回复「确认，开始制作」。

```text
我想做一个网站。先问我想给谁看、希望访客做什么，再给我三种合适的方案，每种配一个理由。
请下载解压，读 SKILL.md 和网站目录。一次只问一个问题，已经说清的不用再问。等我确认用途、风格和内容后，生成可编辑的离线 HTML。不安装，不发布，不付费。
https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip
```

打开网页，点「改内容」换标题和图片 →「应用修改」→「保存网页」。留一份可编辑版给自己，另存展示版给别人。网页在本地运行，收款、接单和上线需要另行接入。

## 其他用法

- **还没想好做什么**　[让 AI 先问再做](https://xiaxia-motion.github.io/xiaxia-design-skill/#ask)。选好样例后也能在「跟着选」最后一步选「先让 AI 问我」。
- **想长期使用**　[下载 Skill 压缩包](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/latest/download/xiaxia-design.zip)，按工具要求导入 ZIP 或解压后的 `xiaxia-design` 文件夹。选中技能后直接说「做一个胶片风的摄影作品集，能分类看大图」。[更多示例](GUIDE.md#导入后怎么说)
- **在自己电脑上用**　[下载可编辑网站](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v4.0.0/xiaxia-sites.html)，或按[本地运行步骤](GUIDE.md#本地运行)生成指定文件。

[完整教程与常见问题](GUIDE.md)　·　[更新记录](https://github.com/xiaxia-motion/xiaxia-design-skill/releases)　·　[MIT 许可](LICENSE)
