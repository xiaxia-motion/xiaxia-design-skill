"""静态盘点界面源码，不执行项目，不收集业务正文。"""
import hashlib
import os
from pathlib import Path
import re
from html.parser import HTMLParser
from collections import Counter
from intent import EXTRAS, extra_keys, recommend, yes, AI_FEATURE, MODIFIER, positive
from language import STYLES

PAGES={'.html','.htm'}
NATIVE={'.swift':'SwiftUI / iOS','.kt':'Android / Compose','.dart':'Dart / Flutter','.wxml':'微信小程序','.axml':'小程序','.ux':'快应用','.ets':'ArkUI'}
EXT=PAGES|set(NATIVE)|set('.jsx .tsx .js .ts .mjs .vue .svelte .astro .css .scss .sass .less .wxss .mdx .cshtml .razor .erb .twig .hbs .php .jsp'.split())
CSS={'.css','.scss','.less','.sass','.wxss'}
EXCLUDE=set(('node_modules bower_components vendor vendors target build coverage tests test testing __tests__ __mocks__ fixtures mocks e2e playwright-report playwright snapshots out output dist staticfiles .cache logs backup backups docker archive temp tmp cache generated iosbuild docs stories storybook-static bin obj deps venv examples samples demo third_party third-party releases package_cache deriveddata pods packages-cache xcuserdata miniprogram_npm 数据库 备份 测试 日志').split())
# 不跟踪软链接、私密目录、认证配置、压缩产物、源码地图和依赖树。
PRIVATE=r'(?i)(?:^\.|secret|credential|password|passwd|api[._-]?key|private[._-]?key|access[._-]?token|(?:^|[._-])(?:auth|keys?|certs?|credentials?|tokens?|authdata|config|secrets?|env|localstorage|cookies?|vault|keystore|seeds?|settings\.local)(?:$|[._-])|(?:^|[._-])(?:prod|development|production|staging|bundle|lock|min|test|spec|stories|mock|generated)(?:[._-]|$)|\.d\.ts$|^(?:auth|oauth|jwt|secret|password|token)(?:s)?(?:service|provider|manager|store|client|config|data)|验证码|秘钥|密钥|密码|私钥|凭证|令牌|证书)'
MAX_BYTES=1200*1024
MAX_FILES=3500
MAX_TOTAL=60*1024*1024

def safe_name(n):
    return bool(n not in ('','.','..') and n.lower() not in EXCLUDE and not re.search(PRIVATE,n) and not re.search(r'[\x00-\x1f\\:]',n))

def root_at(path):
    root=Path(path).expanduser().absolute()
    if any(re.search(r'(?i)^\.secrets$|^\.ssh$|^\.gnupg$|^\.aws$|^\.kube$',s) for s in root.parts):
        raise ValueError('请选择应用源码目录。')
    if root.is_symlink() or not root.is_dir():raise ValueError('请选择存在的项目目录，不要使用软链接。')
    root=root.resolve()
    if root in (Path.home(),Path(root.anchor)) or any(re.search(r'(?i)^\.secrets$|^\.ssh$|^\.gnupg$|^\.aws$|^\.kube$',s) for s in root.parts):
        raise ValueError('请选择单个产品的源码目录。')
    return root

def source(root,name):
    rel=Path(name)
    if rel.is_absolute() or not rel.parts or any(not safe_name(x)for x in rel.parts) or rel.suffix.lower() not in EXT:
        raise ValueError('只能访问本次项目内的界面源文件。')
    p=root/rel
    if p.resolve()!=p or p.is_symlink() or not p.is_file() or p.stat().st_nlink!=1 or p.stat().st_size>MAX_BYTES+100000:
        raise ValueError('源文件已移除、过大或属于链接，已跳过。')
    return p

def digest(blob):
    return hashlib.sha256(blob).hexdigest()

class HeadEnd(HTMLParser):
    def __init__(self,text):
        super().__init__()
        self.head=False
        self.end=None
        self.lines=[0]+[m.end() for m in re.finditer('\n',text)]
        self.feed(text)
    def handle_starttag(self,tag,attrs):
        if tag=='head':self.head=True
        if tag=='body':self.head=False
    def handle_endtag(self,tag):
        if tag=='head' and self.head and self.end is None:
            i,k=self.getpos()
            self.end=self.lines[i-1]+k
            self.head=False

def position(text):
    if re.search(r'<meta\b[^>]*content-security-policy|<base\b|<frameset\b',text,re.I):return None
    try:return HeadEnd(text).end
    except (AssertionError,ValueError):return None

# 只报告识别依据，不从文件名猜用户的真实业务。
FAMILIES={
 'navigation':('导航与路由','adapt',r'<nav\b|router-link|NavLink|NavigationStack|<Link\b|NavigationBar|TabBar|role=.navigation|<navigator\b|class(?:Name)?=["\x27][^"\x27]*(?:sidebar|navbar)'),
 'buttons':('操作按钮','reuse',r'<(?:[\w.-]+-)?button\b|\bButton\s*[(<{]|Button[^\w].*onClick|<\w+Button\b|role=.button|type=["\x27]submit'),
 'fields':('表单与验证','adapt',r'<(?:[\w.-]+-)?(?:form|input|select|textarea|picker)\b|TextField|EditText|FormField|TextInput|onSubmit|FormControl'),
 'toggles':('开关与选项','reuse',r'(?:<[\w.-]*(?:switch|toggle)\b|type=["\x27](?:radio|checkbox)|role=["\x27]switch|Toggle\s*\()'),
 'cards':('卡片与面板','reuse',r'(?:<[a-z.-]*(?:card|panel)\b|class(?:Name)?=["\x27][^"\x27]*(?:card|panel|widget|tile)|\bCard\()'),
 'dialog':('弹窗与抽屉','adapt',r'(?:(?:<[\w.-]*)?(?:modal|dialog|drawer)\b|showDialog|UIAlertController)'),
 'tabs':('分段和选项卡','reuse',r'<[\w.-]*tabs?\b|\bTabView|role=["\x27]tab'),
 'list':('列表与筛选','adapt',r'<(?:ul|ol|[\w.-]*list)\b|\bListView|LazyColumn|ForEach\(|v-for=|wx:for=|\.map\('),
 'table':('数据表与行操作','preserve',r'<(?:[\w.-]*table|[\w.-]*grid)\b|\b(?:DataTable|DataGrid|AgGrid|TableView|RecyclerView|TanStackTable)|role=["\x27](?:grid|table)'),
 'graph':('图表、画布与地图','preserve',r'<canvas|echarts|recharts|highcharts|mapbox|mapview|chart\.js|<[\w.-]*chart\b|d3\.|<svg[^>]*role=.img'),
 'media':('音视频播放器','preserve',r'<(?:audio|video)\b|HTMLMediaElement|new Audio\(|AVPlayer|MediaPlayer'),
 'access':('权限与交易入口','preserve',r'退款|下单|支付|结算|交易|login\b|登录|登入|authenticat|permission|canEdit|canDelete|isAdmin|role\s*[!=]=|readOnly|refund|checkout|payment|signIn\b'),
 'data':('数据与状态连接','preserve',r'fetch\s*\(|axios[.(]|useQuery|useMutation|@Query|localStorage|sessionStorage|IndexedDB|graphql|WebSocket|useStore\(|dispatch\(|\.request\('),
 'drag':('拖拽、快捷键与手势','preserve',r'on(?:drag|drop|pointer|keydown)|on:(?:drag|drop)|@(?:drag|drop|key)|useDrag|DragGesture|GestureDetector|draggable|Sortable|touchstart|pointerdown|keydown')
}
SENSORS={
 'roster':r'ShiftCalendar|ShiftPlanner|Roster|排班|班次|排课|值班',
 'orders':r'订单列表|订单管理|OrderTable|OrderList|OrderGrid|OrderManagement|refund|订单号',
 'flow':r'ReactFlow|VueFlow|WorkflowEditor|FlowEditor|NodeEditor|节点连线',
 'signature':r'SignaturePad|SignatureCanvas|签字板|签名板',
 'gantt':r'gantt|甘特图','tree':r'TreeGrid|TreeTable|树形表|InventoryTable',
 'board':r'Kanban|任务看板|看板拖动','range':r'RangePicker|date.?range|日期范围',
 'files':r'dropzone|el-upload|type=.file|FileUpload|上传文件','crop':r'cropper|ImageCrop|裁剪头像'
}
LEVELS={'reuse':'复用视觉规范','adapt':'适配已有组件','custom':'按需补齐','preserve':'保留业务实现'}
def detect_stack(p,t):
    st=set()
    ext=p.suffix.lower()
    if ext in NATIVE:st.add(NATIVE[ext])
    if ext in PAGES:st.add('HTML')
    if ext=='.vue' or 'v-if=' in t or 'v-model=' in t:st.add('Vue')
    if ext in ('.jsx','.tsx')or yes(r'from [\'"]react|useState\(|ReactDOM\.',t):st.add('React')
    for pat,label in [(r'\bnext/(?:link|navigation|router|image)','Next.js'),(r'@angular/|ngFor|ngModel','Angular'),(r'@tailwind|tailwindcss|(?:hover|sm|lg|md):(?:grid|flex|block|bg-)','Tailwind'),(r'@mui/|Mui[A-Z]\w+','MUI'),(r'\bantd\b|\bant-btn','Ant Design'),(r'element-plus|<el-\w+','Element Plus'),(r'flutter/','Flutter'),(r'@Composable\b','Compose'),(r'react-native','React Native')]:
        if re.search(pat,t):st.add(label)
    if ext in ('.svelte','.astro'):st.add(ext[1:].title())
    if ext in CSS:st.add('CSS')
    return st

def is_page(f,t):
    p=Path(f)
    if p.suffix.lower() in PAGES:return True
    if p.suffix.lower() in CSS:return False
    if p.suffix.lower()in ('.js','.ts','.mjs')and not yes(r'<main\b|<Router|createApp\b|createRoot\b|\bPage\s*\(',t):return False
    return yes(r'(^|/)(?:pages?|views?|routes?|screens?)/.+|(?:^|/)(?:\+?page|app|index|home|dashboard|main|layout|root|.*(?:page|screen|view|activity))\.[a-z]+$',f) or yes(r'<main\b|<router-view|<RouterProvider|<Routes\b|@main\b|MaterialApp\(|@Entry\b',t)

def known_css(k):
    p=Path(k)
    return p.suffix.lower()=='.css' and '.module.' not in k.lower() and p.stem.lower() in ('app','index','main','global','globals','site','common','styles','base','style','theme','root','layout','application')

def brief(query):
    # 仅回显简短设计要求。遇到本机地址、业务资料或超长需求，改为提醒回到原对话。
    q=re.sub(r'(?im)^https://github\.com/xiaxia-motion/xiaxia-design-skill/releases/(?:latest/download|download/v[\d.]+)/xiaxia-design\.zip\s*$','',query.strip()).strip()
    private=r'(?i)https?://|file:|www\.|[\\/]|\.secrets|(?<![a-z])(?:sk-|gh[opsu]_|AKIA|bearer|cookie|password|token|oauth|api[-_ ]?key|secret)|密[钥码]|秘钥|凭证|口令|手机号|银行卡|身份证|验证码|令牌|[\w.+-]+@[\w.-]+|\d{7,}|[a-z0-9_=-]{25,}|[<>{}\x00-\x08]'
    text=q if q and len(q)<=480 and not re.search(private,q) else ''
    return {'text':text,'withheld':bool(q and not text)}

def pending(query,found):
    q=positive(query)
    keys=extra_keys(q)
    unknown=yes(AI_FEATURE+'|'+MODIFIER,q) or yes(r'补个|补一|补上|补做|补充|补齐|增加|新增|缺少|还缺|加一|加个|加上|也要|顺便|接入|集成|缺的|最多|只能|不能选|限制|仅限|联动|撤回|换班|自动计算|自定义|加到|新功能|实现|自创|没有的|没收录|完善|加[入进]|支持|需要能|可拖|add\b|implement',q)
    # 清单只推断，不依据关键词宣布功能已实现。
    if unknown:
        return '对照本次需求，逐项确认新增能力和操作限制。已有的沿用，未实现的补齐。'
    if any(k in found for k in keys):
        return '核对已有组件能否完成指定操作，不能只看名称。'
    return ''

def scan(root,query,ignore=()):
    root=root_at(root)
    records=[]
    stacks=set()
    members={}
    pages=[]
    skipped=Counter()
    uncovered=[]
    def inaccessible(error):
        skipped['无法读取目录']+=1
    total=0
    sample=[]
    for folder,dirs,files in os.walk(root,followlinks=False,onerror=inaccessible):
        d=Path(folder)
        skipped['链接目录']+=sum(1 for x in dirs if safe_name(x) and (d/x).is_symlink())
        dirs[:]=sorted(x for x in dirs if safe_name(x) and not (d/x).is_symlink() and (d/x).resolve()==d/x)
        if len(d.relative_to(root).parts)>14:
            skipped['目录层级超限']+=1;dirs[:]=[];continue
        for n in sorted(files):
            p=d/n
            if p in ignore or p.suffix.lower()not in EXT:continue
            if not safe_name(n):
                if p.suffix.lower() in PAGES:skipped['已排除的页面文件名']+=1
                continue
            k=p.relative_to(root).as_posix()
            if len(records)>=MAX_FILES or total>=MAX_TOTAL:skipped['扫描上限']+=1;continue
            try:
                f=source(root,k)
                if f.stat().st_size>MAX_BYTES and f not in ignore:
                    # 允许已应用的主题层占用少量额外空间。只检查原上限内的开头。
                    with f.open('rb')as h:sample_head=h.read(MAX_BYTES)
                    if '/* 夏夏界面改造 '.encode() not in sample_head:
                        skipped['单文件超限']+=1
                        if p.suffix.lower() in PAGES:uncovered.append(k)
                        continue
                b=f.read_bytes()
                if b'<!-- xx-local-preview -->' in b[:110]:continue
                if b'\0' in b:raise ValueError('文件不属于 UTF-8 文本')
                t=b.decode('utf-8')
            except (OSError,ValueError,RuntimeError,UnicodeError):
                if p.suffix.lower() in PAGES:
                    skipped['页面不可读或编码不符']+=1
                    uncovered.append(k)
                else:skipped['链接或文件不可读']+=1
                continue
            total+=len(b)
            st=detect_stack(p,t);stacks.update(st)
            html=p.suffix.lower() in PAGES
            family=[]
            if p.suffix.lower() not in CSS:
                for key,(label,mode,rule)in FAMILIES.items():
                    if yes(rule,t):
                        family.append(key)
                        members.setdefault(key,{'name':label,'level':mode,'files':[]})['files'].append(k)
                for key,rx in SENSORS.items():
                    if yes(rx,k+'\n'+t):
                        family.append(key)
                        members.setdefault(key,{'name':EXTRAS[key][0],'level':'preserve','files':[]})['files'].append(k)
            rec={'path':k,'sha256':digest(b),'areas':family,'kind':'page' if is_page(k,t)else 'style' if p.suffix.lower()in CSS else 'source',
                 'target':'html' if html and position(t)!=None else 'css' if known_css(k) else None}
            if rec['kind']=='page':pages.append(k)
            if html and not rec['target']:
                skipped['无安全 head 的页面']+=1
                uncovered.append(k)
            if html or family:sample.append((len(family)+3*int(rec['kind']=='page')+2*int(bool(re.search(r'(^|/)(?:index|app|home|dashboard)\.',k,re.I))),k))
            records.append(rec)
    if not records:raise ValueError('没有读到可用的界面源码。请提供应用目录或关键页面，截图只能做改版预览。')
    missing=[]
    review=pending(query,members)
    for key in extra_keys(query):
        if key not in members:
            members[key]={'name':EXTRAS[key][0],'level':'custom','files':[]}
            missing.append(key)
    if review:
        members['request']={'name':'原需求中的功能与限制','level':'custom','files':[]}
        missing.append('request')
    if not members or not any(i['areas'] for i in records):
        skipped['未识别控件，需人工检查页面']+=1
    style_ids=recommend(query,members)
    return {'format':'xiaxia-project-4','root_id':digest(str(root).encode())[:24],
            'stacks':sorted(stacks),'styles':style_ids,'levels':LEVELS,'areas':members,'pages':pages,
            'candidate':max(sample,default=(0,None))[1],'missing':missing,'review':review,'brief':brief(query),
            'skipped':{k:v for k,v in skipped.items() if v},'uncovered':uncovered,'records':records}
