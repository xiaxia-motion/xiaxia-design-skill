# 夏夏设计工坊 · Xiaxia Design Skill

拖动一首歌的进度条，海面上的太阳就跟着落山。反过来拖，星空又变回清晨。

[下载完整 Skill · 1.3 MB](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v2.0.1/xiaxia-design.zip)　·　[备用下载](https://raw.githubusercontent.com/xiaxia-motion/xiaxia-design-skill/main/xiaxia-design.zip)　·　[查看使用说明和源码](xiaxia-design/SKILL.md)

![在落日邮局拖动进度条，天空、海面和唱片封面一起切换昼夜](preview/sunset.webp)

## 把这句话发给豆包工作

在电脑端新建工作任务，选择 **云电脑**。复制下面一整段，保留下载链接。收到 HTML 后先下载，再用浏览器打开。点击播放，拖动波形，或从右上角导入一首本地音乐。

> 用这个技能里的玻璃播放器模板做一台「落日邮局」。拖动进度能切换昼夜，还能导入自己的歌。  
> 请下载解压，按 SKILL.md 原样生成，只给我离线 HTML。不安装，不发布，不付费。  
> https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v2.0.1/xiaxia-design.zip

<details>
<summary>想精确指定脚本和导出文件名时，使用这条完整指令</summary>

> 请在云电脑下载并解压 https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v2.0.1/xiaxia-design.zip ，按包内 SKILL.md 调用完整玻璃播放器模板，标题用「落日邮局」。保留拖动进度切换昼夜、导入音乐和三首内置曲。直接运行刚下载的 scripts/ui.py --app player --title 落日邮局，输出文件名用「落日邮局2.html」，只交付可离线打开的 HTML 原文件。不要重画，不用已安装的技能，不安装、不发布、不付费。下载失败请直说。

</details>

这条指令按次读取公开包，无需在技能市场搜索。云端可否访问 GitHub、能否运行 Python 和消耗的工作额度取决于当次环境。如果下载受限，可手动下载本页的 **xiaxia-design.zip** 作为任务附件，删去链接，将「请下载解压」换成「请解压我上传的附件」。仍不可用时可在本地执行下方命令。导入自己的音乐只需要在下载后的本地播放器里操作。

两个版本均在桌面端豆包工作中通过云电脑测试。DeepSeek V4.1 Flash 返回的 HTML 与本地相同标题生成的文件逐字节一致。测试账号已有旧版技能，本次未手动选择技能，未验证其他账号。

## 还有哪些能玩

把上面短指令中播放器的需求换成下面任意一行，保留下载地址。要演示文稿时，将「只给我离线 HTML」换成「只给我可编辑的 PPTX」。

| 想做什么 | 可以直接说 |
| --- | --- |
| 拉链进度条 | 用 27-progress-zipper 做一个可以往返拖动的牛仔布拉链，拉到头能变金色，给我 HTML。 |
| 琴弦音量 | 用 28-volume-string 做一根松手会振动的琴弦，显示调节百分比，给我 HTML。 |
| 四种开关 | 把夜灯开关做成玻璃、包豪斯、水墨和像素四款，放进一个网页，我要能试玩并保存单件。 |
| 专注钟 | 做一个包豪斯风格的专注钟，保留旋钮调时和五秒演示，给我网页。 |
| 旅行手账 | 用剪纸手账模板做一本《海岛来信》，点票根能盖章，改完记录能保存副本。 |
| 上课用的 PPT | 用水墨主题制作《江南的春天》，给我封面、双栏、路线图和留白背景四页可编辑 PPTX。 |
| 专辑海报 | 用包豪斯主题做一张 3∶4 的「沿海公路」专辑封面，保留能改文字和导出 PNG 的网页。 |
| 动态背景 | 做一个金鳞莲塘背景，不加文字。给我可以全屏放映、暂停并存 4K 图片的 HTML。 |

![发光水母、拉链进度条和琴弦音量实机演示](preview/touch.webp)

## 4,020 种组合是怎么算的

| 类别 | 组合方式 | 数量 | 查编号 |
| --- | --- | ---: | --- |
| 前端 UI | 40 种风格 × 50 类功能 | 2,000 | [交互词表](xiaxia-design/references/catalog.md) |
| 动效特写 | 粒子、微交互、键盘、开关、进度、音量 | 60 | [单件编号](xiaxia-design/references/catalog.md) |
| 演示文稿 | 40 套主题 × 25 种页面 | 1,000 | [PPTX 与 SVG](xiaxia-design/references/deck.md) |
| 封面海报 | 40 套主题 × 12 种用途 | 480 | [海报图鉴](xiaxia-design/references/poster.md) |
| 动态背景 | 40 个场景 × 12 种构图 | 480 | [场景清单](xiaxia-design/references/backdrop.md) |

按上述组合统计，不重复计入换标题、改比例或更换照片。另附 **玻璃音乐播放器、包豪斯专注钟、剪纸旅行手账** 三款完整应用。普通 UI 是单件交互示例，播放器控件模拟进度，完整应用可实际播放音频。图表用示意数据，请换成自己的数据。

<details open>
<summary>40 种 UI 风格各看一件</summary>

![四十款不同材质与功能的界面](preview/styles.jpg)

</details>

<details open>
<summary>上课、路演、汇报中可以直接修改的幻灯片</summary>

![节气封面、阅读图表、森林路线、黑胶、飞鹤和光影](preview/deck.jpg)

文字与图形可在演示软件里选中编辑。数据与图形没有 Excel 联动，调整图表数据请重新生成。

</details>

<details>
<summary>封面工作室的八张出图示例</summary>

![封面海报](preview/poster.jpg)

</details>

<details>
<summary>四十种动态背景的静帧</summary>

![从极光、莲塘到星环的四十个场景](preview/backgrounds.jpg)

</details>

## 在本地使用

下载并解压 [xiaxia-design.zip](https://github.com/xiaxia-motion/xiaxia-design-skill/releases/download/v2.0.1/xiaxia-design.zip)，进入包含 SKILL.md 的 xiaxia-design 文件夹。只用 Python 3 标准库，脚本不会覆盖同名文件。每个脚本都支持 `--list`。

```sh
python3 scripts/ui.py --app player --title 落日邮局 --out player.html
python3 scripts/ui.py "苹果透明玻璃风" --out glass.html
python3 scripts/ui.py --style glass,bauhaus,ink,pixel --role switch --title 夜灯 --out switches.html
python3 scripts/ui.py --special 27-progress-zipper --out zipper.html
python3 scripts/deck.py --theme ink --title 江南的春天 --pages cover,data,process,background --out spring.pptx
python3 scripts/poster.py --theme bauhaus --template album --title 沿海公路 --ratio 3:4 --out poster.html
python3 scripts/backdrop.py --scene lotus --layout full --out lotus.html
```

在支持导入 Skill 的其他工具中可选用发行包。包内只有一个 xiaxia-design 目录，入口为 SKILL.md。GitHub 的 Code → Download ZIP 包含仓库预览和文档，请优先使用发行附件。[完整性校验值](SHA256SUMS)

## 来源与许可

由夏夏的 AI 灵感独立制作。延续已公开的交互动效，本版加入了新绘制的场景和演示素材。与示例中提及的平台及品牌无隶属关系。[MIT 许可](LICENSE)适用于本仓库代码。再分发代码或实质性片段时请保留版权及许可全文。部分设计参考记录在 [library.json](xiaxia-design/assets/library.json) 的 refs 和导出注释中。自行添加的照片、音乐、字体和商标请确认使用权。海报编辑副本可能包含导入的照片，分享前请检查。
