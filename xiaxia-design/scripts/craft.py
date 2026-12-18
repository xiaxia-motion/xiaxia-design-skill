"""补充分支。已有组件可运行，未收录的交互由宿主按合约编写并用同一外壳封装。"""
from pathlib import Path
import json
import re
import html
import argparse
import sys
HERE=Path(__file__).resolve().parent
if str(HERE) not in sys.path:sys.path.insert(0,str(HERE))
from language import theme,STYLES,ASSETS,variables,product_css
from intent import recommend,EXTRAS,extra_keys,requested_styles,yes
ROOT=ASSETS/'renew'
DIR=ROOT/'pieces'

def emit(out,data):
    f=Path(out)
    if f.is_symlink():raise ValueError('请选择新文件。')
    with f.open('x',encoding='utf-8',newline='')as h:h.write(data)

def json_js(x):
    return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')

def days_in(s):
    if s.isdigit():return int(s)
    digits='零一二三四五六七八九'
    s=s.replace('两','二')
    if '十' in s:
        if s.count('十')>1:return 0
        left,right=s.split('十')
        if len(left)>1 or len(right)>1:return 0
        return 10*(digits.index(left)if left else 1)+(digits.index(right)if right else 0)
    return digits.index(s)if len(s)==1 else 0

# 只自动执行明确识别的边界。剩余限制交给调用技能的模型实现，避免放宽用户条件。
PAST=r'(?:不(?:允许|能|可|准|让)|禁止|禁选|禁用|不可)(?:选[取择]?|点击|使用)?(?:早于)?(?:过去|今天之?前|今天以前|历史|已过)(?:的?日期)?|只能选(?:择)?(?:今天及以后|今天及未来)|从今天起|(?:今天之?前|今天以前|过往|过去|历史)(?:的?日期)?(?:都|全部|一律)?(?:灰掉|置灰|禁用|禁选|不能选|不可选|不允许选|不让选|不可以选)|不能早于今天'
FUTURE=r'(?:不(?:允许|能|可)|禁止|禁用)(?:选[取择]?)?(?:未来|今天之后)(?:的?日期)?|截止今天|(?:未来|今天之?后|今天以后)(?:的?日期)?(?:都|全部|一律)?(?:灰掉|置灰|禁用|禁选|不能选|不可选|不允许选|不让选)|不能晚于今天'
LIMIT=r'(?:最多|最长|至多|不得超过|不能超过|不超过|上限|限制)(?:只?能|只|为|连续|选择?|限制|是|跨度为|\s)*([0-9零一二两三四五六七八九十]{1,4})\s*(?:个自然日|天|日)'
INDEPENDENT=r'(?:互不|不需(?:要)?|不用|不必|不许|无需|不要|不|不能|禁止|不做|不搞|别)(?:相互|进行|做|有)?(?:联动|同步|相连|共享|影响|关联|互通|共用)|(?:各自|相互|彼此|两个|分别|完全)?独立(?:的|展示|使用|操作|放)|数据分开|分开(?:显示|展示|操作)'
LINK=r'联动|一起更新|同步|关联数据|两边|同一份|共享|双向|同一套|相互|互相|一起变|跟着|随之|改.{0,8}(?:另一|同时)'
def options(q,keys):
    o={}
    if 'range'in keys:
        o['noPast']=yes(PAST,q)
        o['noFuture']=yes(FUTURE,q)
        limit=re.search(LIMIT,q)
        o['days']=days_in(limit[1])if limit else 0
    if set(keys)=={'gantt','board'} and yes(LINK,q) and not yes(INDEPENDENT,q):o['sync']=True
    return o

def support(query,keys):
    # 交付指令和地址仍由宿主遵循，但不作为组件功能匹配。
    import webpage
    query=webpage.clean_query(query)
    query=re.sub(r'(?:按|阅读|读)\s*SKILL\.md\s*(?:执行|操作|原样生成)?|(?:不安装|不发布|不付费|不给外部发消息|无需安装|使用虚构数据|完成后请实际操作|检查窄屏和失败提示)[，, ]*','',query,flags=re.I)
    rules={
        'control':r'联动|音量|滑杆|滑块|开关|禁用|灰|关上|调节|停用|开启',
        'roster':r'夜班|跨夜|排班|排期|班次|冲突|值班|多人|成员|拖动|移动|拖拽|跨天|换班|新增|新建|周视图|新增班次|撤销|修改',
        'orders':r'订单|退款|首列|金额|备注|行内|编辑|批量|多选|全选|筛选|导出|搜索|csv|冻结|排序',
        'flow':r'节点|连线|撤销|拖拽|拖动|移除|连接|移动|循环|添加|新增|删除|重置',
        'tree':r'库存|层级|展开|折叠|批量|筛选|修改|权限|只读|选择|全选|搜索|多选',
        'gantt':r'任务|依赖|前置|拖动|移动|工期|开始|顺延|拖拽|联动|撤销|调整',
        'board':r'移动|跨列|拖动|拖拽|卡片|新增|添加|新建|撤销|搜索|筛选|键盘',
        'signature':r'压感|书写|签名|透明|擦除|清空|撤销|粗细|下载|png|导出|画笔|笔触|颜色',
        'range':r'今天|未来|过去|起止|选择|范围|清空|月份|日期|跨月|双月|快捷|切换|最近',
        'files':r'拖入|拖拽|拖放|多选|选择|图片|文件|预览|移除|格式|删除|大小|本地',
        'crop':r'裁剪|裁切|图片|拖拽|拖动|缩放|移动|头像|导出|下载|png'
    }
    cfg=options(query,keys)
    reason=[]
    independent=yes(INDEPENDENT,query)
    constraints=re.sub(INDEPENDENT,'',query)
    if len(keys)>1 and (yes(LINK,constraints) or yes('带.{0,12}的|同一页|放一起|一起用|嵌入|整合|同屏|组合到|放进|放入|放在|集成|放到',query) and not independent) and not cfg.get('sync'):
        reason.append('不同控件需接通共享数据与事件，或明确数据是否独立')
    if cfg.get('sync') and yes(r'进度百分比|负责人|协作|按状态|自动分配|甘特图.{0,5}同步.{0,5}进度',query):
        reason.append('需扩展联动排期的字段或规则')
    if 'range' in keys:
        if len(re.findall(LIMIT,query))>1 or cfg['noPast'] and cfg['noFuture']:
            reason.append('需确认多个日期边界')
        constraints=re.sub(PAST+'|'+FUTURE,'',constraints)
        if cfg['days']>0:constraints=re.sub(LIMIT,'',constraints)
        if yes(r'周末|假日|节日|工作日|特定日期|周[一二三四五六日天]|今天|明天|昨天|昨日|今日|过去|未来|历史|下一周|上一周|上周|本月|下月|上月|周起始|灰掉|置灰|禁选|跨年限制|精确到|(?:\d+|[一二三四五六七八九十]+)\s*(?:天|周|个月|年|月|日|号|小时|分钟)|\d{4}[-/年]',constraints):
            reason.append('需扩展日期规则')
    if keys==['control']:
        constraints=re.sub(r'禁用|不可调|停用|不能再动|不能调节|不能用|不能拖动|不能移动|不可用','',constraints)
    if yes(r'最多|最长|最少|最短|至多|不能|不得|不让|不可以|不可(?!用性)|不允许|不支持|不准|不超过|禁用|禁止|固定为|禁选|排除|只允许|最低|至少|上限|下限|一律|只有|仅可|只给|只能|只准|仅限|绝不|强制|无权|不显示|不包含|不带|不保存|不允许|不含|不得|不要|别让|别给|别显示|限制为|不提供|关闭.+功能|不包括',constraints):
        reason.append('要执行指定的边界或排除条件')
    if 'orders' in keys and yes(r'导出.{0,14}(?:只|仅|选中|已|未|待|指定|明细|当天|今天)|(?:仅|只|不要|筛选后).{0,8}(?:退款|导出|选择|查看|编辑|下载)|(?:已|未|待|付款|收款|完成|提交|发货|取消|签收|审核|支付|下单|确认|收货).{0,10}(?:可|才|允|不|禁|退|隐藏|取消|撤销|删)|金额.{0,5}(?:大于|小于|超过|为|满)|权限|分组|勾选后|退款.{0,5}次数',query):
        reason.append('需按订单状态、权限或导出范围补全规则')
    if yes(r'不可撤销|不要(?:有|带|包含|显示)?(?:导出|退款|编辑|删除|清空|下载|新增|搜索|筛选|撤销|金额|署名|标题|星期)|自动保存|本地存储|浏览器存储|保存记录|多人同时|精确到秒|导出全部|导入数据|单位换算|分账|均摊|时区|重试|证明|列宽|批量删除',query):
        reason.append('还需逐条落实限制或扩展操作')
    if yes(r'(?:计算|裁剪|新建|选择|添加|画完|上传|保存|提交|签名|导入|导出|退款|裁切|点击|勾选|筛选|结束|完成|发送)后.{1,18}(?:自动|再|直接|跳转|生成|显示|切换|进入|触发|计算|弹出)|按住.{1,8}秒|仅限|只能上传|上传多张|自定义尺寸|图片比例|按比例|限制大小|工作日|周末不可|天以内|天之内|工作时间|固定日期|起止时间|导入名单|换算单位|时长上限',query):
        reason.append('需实现特定步骤或取值规则')
    for rx,desc in [
        (r'接入|数据库|多人协同|实时同步|同步到|线上支付|到账|在线退款|对接|后端|自动发|上传到|服务器|保存至云端|云存储|多人协作|鉴权|导入.*(?:Excel|表格)|排班算法','需要核实接口与业务规则'),
        (r'自动排班|调休|审批|工时统计|周末跳过|假期|节假日|前后置关系编辑|导出.*(?:pdf|excel|xlsx|svg)|分片|断点续传|大文件|断网续传|无损|人脸|无穷|无限画布|缩放画布|重新连线|多人签名|旋转|水印|角度校正|历史版本|离线持久化|跨会话|刷新.*保留|长期保存|嵌套分组|拖拽排序|自定义列|分页|实时协作|撤回退款|库存预警','超出内置交互，需要实现附加逻辑')]:
        if yes(rx,query):reason.append(desc)
    if re.search('(?:支持|同时|需要|还要|必须|并能|能否|要求|带有|可以|能够|保留)',query):
        pieces=re.split(r'支持|需要|还要|必须|并能|能否|要求|带有|可以|能够|保留',query)[1:]
        pattern='|'.join(rules[k] for k in keys)
        for p in pieces:
            clause=re.split(r'[。！!?？\n]',p,maxsplit=1)[0]
            for part in re.split(r'[，、,；;／/和与及]|并且|同时',clause):
                if part.strip()and not yes(pattern,part)and not yes(r'玻璃|皮肤|风格|样式|手机|键盘|配色|颜色|触屏|主题|离线|页面|HTML|单文件|网页',part):
                    reason.append('需核实「'+part.strip()[:42]+'」')
    return list(dict.fromkeys(reason))

def handoff(q,style,keys=(),why=()):
    # 未收录的请求要交给调用本 Skill 的模型继续制作，不能把提纲当作成品。
    base={'status':'needs_implementation','request':q,
          'style':style,'material':theme(style)['material'],'look':STYLES[style][2],
          'available':{k:EXTRAS[k][2] for k in keys},'review':list(why),
          'next':'继续阅读 references/complete.md。先复用可用的逻辑，按原始需求补全缺项，再用 craft.py --spec 封装或在原项目接入，实际操作后交付。未输出成品。'}
    print(json.dumps(base,ensure_ascii=False))
    return base

def custom(spec):
    path=Path(spec)
    if path.suffix!='.json' or path.is_symlink() or path.stat().st_size>1500000:raise ValueError('请提供本次编写的 JSON 组件。')
    raw=json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(raw,dict) or not all(isinstance(raw.get(k),str)and raw[k].strip()for k in ('name','html','css','script')):
        raise ValueError('请在本次定义里提供 name、html、css 和 script。')
    if not isinstance(raw.get('checks'),list)or not all(isinstance(x,str) and x.strip() for x in raw['checks'])or len(raw['checks'])<2:
        raise ValueError('至少提供两条可操作的验收情景，包括边界情况。')
    markup,sty,script=raw['html'],raw['css'],raw['script']
    if re.search(r'<\s*(?:script|style|iframe|embed|object|base|link|html|body|meta|form[^>]*\baction)\b|[\s/]on[a-z]+=|javascript\s*:',markup,re.I)or re.search(r'</\s*(?:style|script)\b|@import\b',sty+'\n'+script,re.I):
        raise ValueError('片段只放组件本体。使用 script 字段绑定事件，不要嵌入外壳或外部脚本。')
    if not re.search(r'addEventListener|\.on[a-z]+\s*=',script):
        raise ValueError('未找到组件交互。请接通真实操作并验证。')
    code='root.innerHTML='+json_js(markup)+';\n'+script
    return {'key':'custom','name':raw['name'][:54],'tip':str(raw.get('tip','本地交互'))[:150],'code':code,'css':sty,'checks':raw['checks']}

def make(out,keys,style,title='',spec='',compact=False,query=''):
    if not str(out).lower().endswith('.html'):raise ValueError('请提供 .html 输出。')
    if style not in STYLES:raise ValueError('请按 --list 选择一套风格。')
    selected=[]
    opts=options(query,keys)
    if opts.get('sync'):keys=['gantt']
    for k in dict.fromkeys(keys):
        if k not in EXTRAS:raise ValueError('未知组件。查看 craft.py --list 或以 --spec 传入本次实现。')
        selected.append({'key':k,'name':EXTRAS[k][0],'tip':EXTRAS[k][2],
                         'code':(DIR/(k+'.js')).read_text(encoding='utf-8'),'css':(DIR/(k+'.css')).read_text(encoding='utf-8') if (DIR/(k+'.css')).is_file() else ''})
    if opts.get('sync'):
        selected[0].update(name='排期与任务看板',tip='在任务看板改日期，甘特图同步更新。调整工期会带动后续任务。')
    if spec:selected.append(custom(spec))
    if not selected:raise ValueError('需要组件类型或自定义实现。')
    if len(title)>54:raise ValueError('标题最多 54 字。')
    label=title or (selected[0]['name'] if len(selected)==1 else '工作台')
    config={'options':opts,'style':style,'themes':{k:{'name':t['name'],'tokens':t['tokens'],'material':t['material']}
                                    for k in STYLES for t in [theme(k,compact)]},
            'parts':[{i:p[i] for i in ('name','tip','key')}for p in selected]}
    def renderer(part):
        helpers='' if part['key']=='custom' else 'const {el,button,field,sel,announce,download,row,empty,undoable,drawDrag}=api;\n'
        return 'function(root,api){\n"use strict";\n'+helpers+part['code']+'\n}'
    js=',\n'.join(map(renderer,selected))
    markers={'@@CONFIG@@':json_js(config),'@@TITLE@@':html.escape(label),'@@VARS@@':variables(theme(style,compact)),
             '@@RENDER@@':js,'@@CUSTOM@@':'\n'.join(p['css']for p in selected),
             '@@SHEET@@':(ROOT/'widgets.css').read_text(encoding='utf-8'),
             '@@LICENSE@@':(ASSETS/'LICENSE.txt').read_text(encoding='utf-8')}
    text=re.sub(r'@@[A-Z]+@@',lambda m:markers[m[0]],(ROOT/'widgets.html').read_text(encoding='utf-8'))
    emit(out,text)
    print(str(out),'·',style,'·',', '.join(p['key']for p in selected),'·',len(text.encode()),'bytes')
    if spec:print('待操作验证',json.dumps(selected[-1]['checks'],ensure_ascii=False))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--list',action='store_true');p.add_argument('--style',default='glass');p.add_argument('--title',default='')
    p.add_argument('--feature',default='');p.add_argument('--spec',default='');p.add_argument('--out',default='')
    p.add_argument('--compact',action='store_true');p.add_argument('--tokens',action='store_true');p.add_argument('--css',action='store_true')
    a=p.parse_args()
    if a.list:
        for k,(cn,_,use)in EXTRAS.items():print(k,cn,'·',use)
        return
    if a.tokens or a.css:
        result=product_css(a.style,a.compact)if a.css else json.dumps(theme(a.style,a.compact),ensure_ascii=False,indent=2)
        if a.out:emit(a.out,result)
        else:print(result)
        return
    make(a.out,a.feature.split(',')if a.feature else [],a.style,a.title,a.spec,a.compact)
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,TypeError)as e:sys.exit('未导出。'+str(e))
