"""先分清已有产品、明确的功能缺口与旧版可原样交付的请求。"""
import re
from pathlib import Path
import sys
H=Path(__file__).resolve().parent
if str(H) not in sys.path:sys.path.insert(0,str(H))
import ui

# 功能识别同时供项目体检、离线组件和 AI 补齐时使用。
EXTRAS={
 'control':('开关与滑杆联动',r'(?!)','开关控制滑杆是否可用，关闭时保留上次位置'),
 'roster':('排班日历', r'排班|排课|班次表|值班表|排期日历|轮班|班表|shift.?schedul|shift.?plan|roster|(?:日历|月历).{0,20}(?:跨天|冲突|拖拽|拖动|排期)|(?:冲突|多人|跨天).{0,12}日历', '选择成员，创建或跨日移动班次，同一人时间重叠时阻止并提示'),
 'orders':('订单工作台',r'订单(?:管理|列表|表|数据|中心|工作台|详情页)|(?:批量|多选).{0,4}退款|(?:表格|数据表).{0,25}(?:退款|导出订单)|order.?table|order.?grid|order.?management','订单筛选、首列固定、行内编辑、导出与批量退款确认演示'),
 'gantt':('甘特图',r'甘特|甘特图|gantt|任务依赖|项目排期|依赖.{0,4}(?:工期|前置任务)|(?:前后|任务).{0,4}依赖.{0,4}(?:进度|计划|排期)','移动起始日、调整工期、校验依赖并顺延后序任务'),
 'flow':('流程编排器',r'流程(?:图|编排|编辑|设计器)|(?:流程|工作流|节点)(?:图)?(?:编辑|画布|连线|拖拽)|节点.{0,18}连线|连线.{0,18}节点|工作流编排|node.?editor|flow.?editor|workflow.?builder|flowchart','新增、移动和连接节点，阻止循环并撤销操作'),
 'signature':('电子签名板',r'(?:电子|手写|触屏|触控|压感)签名|签字板|签名板|压感画板|signature.?pad','压感书写、撤销与透明 PNG 下载'),
 'tree':('树形数据表',r'树(?:形|状)?(?:数据)?表格?|层级表格|库存(?:管理|表|目录|清单)|批量修改库存|tree.?table|tree.?grid|inventory.?grid','展开层级、筛选、批改库存和只读项保护'),
 'board':('任务看板',r'(?:任务|项目|拖拽|卡片|敏捷|泳道|迭代|拖动)看板|看板.{0,8}(?:拖动|拖拽|分栏)|kanban','新增、筛选、跨列拖动、键盘移转与撤销'),
 'range':('日期范围',r'日期(?:区间|范围|段)|起止日期|时间范围选择|范围日历|区间日历|双月历|date.?range|日历.{0,8}范围选择','双月切换、起止选择、快捷范围与清空'),
 'files':('文件选择与预览',r'文件上传|上传(?:文件|组件|控件|图片|附件|区)|拖拽上传|图片上传|upload.?file|file.?upload|dropzone','本地拖放、多选、检查格式、预览和移除，不联网传输'),
 'crop':('图片裁切',r'图片裁[剪切]|头像裁[剪切]|裁[剪切][器板]|image.?crop','本地选择图片，移动缩放并导出裁切结果'),
}
PROJECT_NOUN=r'软件|项目|产品|网站|后台|系统|应用|小程序|前端|界面|页面|整站|全站|全局|首页|工作台|app(?![a-z])|ui(?![a-z])|saas|控制面板|外观|代码|源码|仓库|管理端|控制台|主页|网页|官网|客户端|面板|工具|平台|程序'
ACTION=r'美化|重新设计|重设计|改版|翻新|改造|重做|重构|替换|换(?:掉|成|一?套|为|个|下|皮|肤|风格|主题)|配色|改成|改为|好看|统一|升级|优化|调整|焕新|变(?:得)?(?:更|更有)?(?:美|高级|好看|质感|现代|漂亮|简洁)|变个样|太丑|不好看|做得更|更现代|改(?:一下|下|一改)|全换|redesign|reskin|restyle|rebrand|revamp'
EXISTING=r'已有|现有|现成|当前|原本|原来|原有|手头|在用|正在用|自己的|现在的|这个|我有|我做的|我写的|我开发的|我做了|我搭的|我的|旧(?:的|网站|项目|产品|软件|应用|后台|系统)|已上线|已经.{0,5}(?:做好|做了|有)|既有|老项目|旧版|我这|已有的?|这套|这款|上传的|附件|仓库|源码|代码库|工程|existing|current'
AI_FEATURE=r'卡片堆叠|桑基图|旭日图|鱼骨图|瀑布图|雷达地图|拓扑图|脑图|思维导图|地图|富文本|公式编辑|代码编辑器|富媒体编辑|时间轴编辑|轨道剪辑|白板|排座|选座|密码强度|人脸识别|扫码|扫描器|条形码|二维码|颜色选择器|调色盘|取色器|寻色器|色板提取|车位|组织架构|仪器盘|波形剪辑|三维|3D模型|时间选择器|虚拟列表|虚拟滚动|无限滚动|服务端分页|透视表|筛选器|拖拽上传文件夹|级联选择|地址联动|气泡图|地铁图|力导向图|漏斗图|弦图|树图|表格编辑|悬浮球|导航树|画布编辑|流程审批|审批流|在线协作|协同编辑|实时库存|条码|时间轴缩放|货架编辑|拓扑|拖动排期|组织图|multi.?select|combobox|time.?picker|rich.?text|date.?picker|carousel.?editor|diagram|sankey|heatmap.?editor'
MODIFIER=r'冻结[首行列]|行内编辑|单元格编辑|增删改查|批量(?:删除|编辑|修改|导出|选择|操作|处理|标注)|撤回修改|撤销重做|批注|跨天拖|框选|联动筛选|导出(?:表格|excel|csv|数据|svg)|下载(?:excel|csv)|断点续传|实时(?:同步|协作)|多层级|冲突提醒|多语言切换|双向绑定|实时搜索|自定义列|合并单元格|树形展开|排除节假日|滑动删除|拖拽缩放|图片识别|手机号校验|校验规则|异步验证'

def yes(p,q):
    return bool(re.search(p,q,re.I))

def positive(q):
    # 只从候选类型里排除明确否定的片段。保留改造保护词与功能限制给后续检查。
    return re.sub(r'(?:不需要|不用做?|不要再做|不想要|不要做?|不是要?|去掉|除了|别做|别给我|不带)[^，,。；;！!\n]{1,64}?(?=而是|只要|只做|我要|改成|换成|[，,。；;！!\n]|$)',' ',q)

def existing(q):
    if yes(r'(?:不改|不要动|不修改)(?:动)?(?:我的|已有|现有|原)?(?:项目|产品|网站|源码)',q) and yes(r'单独|独立|只做|只要|预览',q):return False
    if yes(r'(?:另|重|全)?新建|全新(?:的)?(?:网站|应用|项目)|从零(?:做|开始)',q) and not yes(r'接入|集成|改造|全站换',q):return False
    if yes(r'(?:redesign|reskin|restyle|revamp|rebrand)\b.*(?:app|site|project|dashboard|product|ui|existing)|(?:existing|current)\s+(?:web)?(?:app|site|project|product|dashboard)',q):return True
    if yes(r'换肤|换皮|全站(?:改|换|统一)|(?:整[个套]|全套|所有|全部)(?:页面|UI|界面).{0,10}(?:换|改|变)|(?:换|改|替换).{0,6}(?:全套|整套|全站|全局)(?:UI|界面|风格|主题|外观)?|保留.{0,14}(?:接口|原功能|事件|数据|逻辑|业务|后端|所有功能|原有|现有功能)|不(?:要)?(?:改|动).{0,6}(?:业务|数据|功能|接口|后端)|(?:功能|逻辑|接口)(?:保持)?不变',q):return True
    if yes(r'(?:我(?:要|想)?|请|帮我|只|直接)?改(?:下|一下|一改)?(?:这个|老的|原有|原来|之前|现有|我项目中|旧版|我的|手头)?的?(?:UI|应用|后台|网站|界面|软件|小程序|整个项目)(?!组件|示例)',q):return True
    if yes(r'这个(?:站|页面|项目|产品|工具|软件|应用|系统|App)?(?:我)?(?:想|能|要|能不能|帮我|请)?.{0,6}(?:变好看|做得更|弄好看|变得漂亮|优化一下|统一风格|换(?:个|一套)?(?:外观|UI|皮肤))',q):return True
    widget=yes(r'表格|订单表|日历|组件|播放器|按钮|控件|弹窗|导航|列表|菜单|看板|表单|图表|排班|支付栏|筛选器|登录页|详情页|工具栏|仪表盘',q)
    if widget and (yes(EXISTING,q) and (yes(ACTION,q) or yes(r'只改|改原|翻修|重画|改掉|重构|丑|保留|沿用|补齐|接入|补充|继续',q))
                   or yes(r'(?:保留|沿用|保持|不动|别动|不改).{0,6}(?:排序|筛选|联动|交互|逻辑|业务|绑定|字段|原来|现有)',q)):
        return True
    noun=yes(PROJECT_NOUN,q)
    return (noun and yes(ACTION,q) and (yes(EXISTING,q) or yes(r'改版|重做|翻新|改造|美化|换一套|统一|替换|全套|整个|整套|优化|重新设计|换个风格|变好看|变高级|(?:页面|项目|后台|界面|网站|官网|app|UI).{0,4}(?:换|改)成',q))) or (
        yes(EXISTING,q) and (noun or yes(r'react|vue|svelte|flutter|swiftui|angular',q))
        and yes(r'接入|集成|加入|增加|修改|换|放进|嵌入|补[上齐]|加(?:个|上|一)|新增|主题|风格|样式|搭配|设计|更漂亮|移植',q))

def extra_keys(q):
    q=positive(q)
    return [k for k,(_,p,_) in EXTRAS.items() if yes(p,q)]

def requested_styles(q):
    hits=ui.matches(positive(q),ui.styles,ui.S)
    if hits:return hits
    for p,k in [('柔和浮雕','soft'),('暗色|深色|暗黑|dark','aurora'),('干净|清爽|简洁|简约','minimal')]:
        if yes(p,q):return [k]
    return []

def bare_style(q):
    names=[key for key in ui.styles]+[a for v in ui.S.values() for a in v]+[a for v in ui.styles.values() for a in v[:2]]
    s=ui.norm(q)
    for n in sorted(set(map(ui.norm,names)),key=len,reverse=True):s=s.replace(n,'')
    s=re.sub(r'我想要?|给我|做|生成|来|一个|几个|一些|一[套组个]|的|展示|看看|给|来点|试[一试下]*|风格?|款式|设计|示例|样例|对比|演示|组件|动效|控件|界面|预览|组件库|苹果|和|与|或者|切换|样式|效果|ui|show|me|style|examples?|\d+|[ 。！？?!、,，/「」“”+~.]','',s)
    return not s

def purpose(q):
    # 一句话中常把“我要的成品”和“操作时顺带点的按钮”写在一起。
    lead=re.split(r'[，。；；,;！!\n]|支持|可以|能够|需要|能让|点击后|完成后|选中后|按下后|再一键|并且',q)[0]
    lead=re.sub(r'^\s*(?:帮我|给我|我想要?|我需要|麻烦|请|用|做|来|一个|一套|给)*','',lead).strip()
    return lead

def extra_constraints(q):
    return yes(r'自动(?:均摊|分配|计算|提醒|排班|保存)|点击.{0,8}(?:自动|触发|导出|计算|生成|进入)|保存到|持久化|跨设备|同步到|真实(?:文件|数据|支付|报表|接口)|绑定(?:数据|接口)|读取(?:本地|文件|订单)|导出(?:结算|记录|清单|报表|图片|PDF|xlsx|结果)|从.{0,10}导入(?:文件|数据|订单)|手势缩放|到账|多层(?:嵌套|展开)|粘贴|快捷键|计算(?:金额|费用)|登录后|拖动.{0,8}调节.{0,8}(?:音频|亮度|温度)',q)

def unknown_object(q):
    head=purpose(q)
    if not head:return False
    known=ui.matches(head,ui.roles,ui.R) or ui.matches(head,ui.fx,ui.F)
    return (not known and not bare_style(head) and
            yes(r'器|工具|工作台|面板|编辑|看板|图谱|地图|分账|记账|图表|管理|看盘|视图|画布|向导|控件|仪表|清单|日程|估算|报价|游戏|转盘|抽奖|组件|提醒|评估|计分|概率|计时|换算|插件|校验|列表|单据|选择|录音|可视化',head))

def classify(query,style='',project=False):
    import webpage
    q=webpage.clean_query(query).strip()
    pos=positive(q)
    if project:return 'project',[]
    # 保护原三行，即使播放器的说明中含有“不要安装”等限制也不改路线。
    if yes('落日邮局|日落邮局',q) and yes(r'玻璃播放器模板|原样生成',q) and not yes(r'我(?:已有|的)(?:项目|产品)|现有|改版|源码',q):return 'classic',[]
    # 清除明确的风格名，避免把「工程蓝图」误当项目、「赛车仪表」误当另一个控件。
    subject=q
    for key in ui.matches(pos,ui.styles,ui.S):
        name=ui.styles[key][0]
        if name in subject and (name in ('工程蓝图','赛车仪表') or name+'风格' in subject or '「'+name+'」' in subject):
            subject=subject.replace(name,'')
    if existing(subject):return 'project',[]
    extras=extra_keys(q)
    if extras:return 'extras',extras
    if yes(AI_FEATURE,pos) or yes(MODIFIER,pos):return 'custom',[]
    if webpage.is_website(pos):return 'classic',[]
    # 站点与完整应用保持原入口，复杂能力不允许静默退回模拟控件。
    roles=ui.matches(positive(subject),ui.roles,ui.R) or ui.matches(pos,ui.roles,ui.R)
    st=style.split(',') if style else requested_styles(q)
    if yes(r'播放器|随身听|听歌',pos) and yes(r'导入|本地音乐|自己的歌|真播放|上传歌曲',pos) and (st and st!=['glass'] or yes('组件|控件|对比|并排',pos)):return 'custom',[]
    if ui.matches(pos,ui.fx,ui.F):return 'classic',[]
    if yes('落日邮局|日落邮局|播放器|音乐播放页|听歌|随身听|专注钟|专注计时|番茄钟|专注时钟|旅行手[账帐]|旅行日记',pos):
        return 'classic',[]
    if unknown_object(pos) or extra_constraints(pos):return 'custom',[]
    if roles:
        if set(roles)=={'switch','slider'} and yes(r'联动|禁用|不可调|停用|关闭时|关上后|关了|关掉后|才能调|滑杆.{0,5}灰|开关.{0,6}控制',pos):
            if not yes(r'远程|实际设备|系统音量|硬件|蓝牙|定时|倒计时|保存|持久|记住|定制|范围|\d',pos):return 'extras',['control']
            return 'custom',[]
        if yes(r'禁用|禁止|不能|不允许|联动|同步|一起更新|只能|才可以|才能|上限|下限|不超过|最多|最少|触发后|点击时|之后再|有条件|在.{0,7}后自动|关闭后|开启后|开启时|关掉后|选中后|回调|跟随变化|传递|绑定|校验|提交到|限制|一键生成',pos):return 'custom',[]
        if yes(r'(?:支持|需要|能够|能让|兼容|带有|还要|并且|能否).{2,}',pos) and not yes(r'并排|组件对比|对比四|切换风格',pos):return 'custom',[]
        return 'classic',[]
    if ui.matches(pos,ui.styles,ui.S) or style:
        return ('classic' if bare_style(pos) else 'custom'),[]
    return 'custom',[]

def recommend(q,found=()):
    asked=requested_styles(q)
    dense=any(i in found for i in ('orders','tree','gantt','table','roster')) or yes('后台|数据|系统|表格|交易|财务|管理|订单',q)
    if dense:defaults=['bento','swiss','blueprint']
    elif yes('阅读|文[章字]|文化|博客|杂志|书|笔记',q):defaults=['news','ink','minimaljp']
    elif yes('创作|影音|音乐|播放器|游戏|视频',q):defaults=['aurora','film','glass']
    elif yes('运动|硬件|效率|开发|工具',q):defaults=['minimal','metal','hud']
    else:defaults=['glass','minimal','bauhaus']
    return list(dict.fromkeys(asked+defaults+['bento','minimal','glass']))[:3]
