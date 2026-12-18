"""现有界面盘点、离线选款、局部试改、应用检查和精确撤销。"""
import argparse
from pathlib import Path
import json
import tempfile
import stat
import re
import os
import sys

HERE=Path(__file__).resolve().parent
if str(HERE) not in sys.path:sys.path.insert(0,str(HERE))
import survey
from intent import requested_styles,EXTRAS
from language import STYLES,ASSETS,theme,product_css,variables
from survey import source,root_at,digest,scan,position

def only_create(p,text):
    if p.is_symlink() or p.exists():raise ValueError('已有同名文件，请另选输出名。')
    with p.open('x',encoding='utf-8',newline='') as out:out.write(text)

def view(plan):
    config={k:plan[k] for k in ('stacks','styles','levels','areas','pages','skipped','uncovered','candidate','missing','brief','review')}
    config['files']=len(plan['records'])
    config['themes']=[]
    for k in plan['styles']:
        t=theme(k,plan['compact'])
        config['themes'].append({a:t[a]for a in ['id','name','en','material','gesture','tokens']})
    config['targets']={s:[r['path']for r in plan['records']if r['target']==s]for s in ('html','css')}
    txt=json.dumps(config,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    return (ASSETS/'renew/preview.html').read_text(encoding='utf-8').replace('@@PLAN@@',txt)

def describe(plan):
    counts={k:sum(x['level']==k for x in plan['areas'].values()) for k in plan['levels']}
    return {'技术':plan['stacks'],'文件':len(plan['records']),'页面线索':len(plan['pages']),
            '按控件类别归纳':{plan['levels'][k]:v for k,v in counts.items()},
            '推荐先看':plan['candidate'],'候选风格':[STYLES[k][0] for k in plan['styles']],
            '需核实':plan['skipped'],'未覆盖页面':plan['uncovered'],'补齐时先核实':[plan['areas'][k]['name'] for k in plan['missing']],'还需人工核实':plan['review']}

def inspect(project,query,out,style='',compact=False):
    root=root_at(project)
    dest=Path(out).expanduser().absolute()
    meta=dest.with_suffix('.json')
    if dest.suffix.lower()!='.html':raise ValueError('选择一个新的 HTML 输出文件。')
    if dest.exists() or meta.exists()or dest.is_symlink() or meta.is_symlink():raise ValueError('预览或清单已存在，请换个名字。')
    if style and style not in STYLES:raise ValueError('请按目录选择一个风格。')
    plan=scan(root,query)
    if style:plan['styles']=list(dict.fromkeys([style]+plan['styles']))[:3]
    plan['compact']=compact
    html=view(plan)
    only_create(meta,json.dumps(plan,ensure_ascii=False,indent=2))
    try:only_create(dest,html)
    except BaseException:
        meta.unlink()
        raise
    print(json.dumps(describe(plan),ensure_ascii=False))
    print('只读盘点已完成。',dest.name,'为示意选款，',meta.name,'为本机清单。未改源码，未执行项目。')
    return plan

def load_plan(root,f):
    f=Path(f)
    if f.suffix.lower()!='.json' or f.is_symlink() or not f.is_file() or f.stat().st_size>12000000:raise ValueError('需要本次扫描生成的 .json 清单。')
    plan=json.loads(f.read_text(encoding='utf-8'))
    if not isinstance(plan,dict) or plan.get('format')!='xiaxia-project-4' or plan.get('root_id')!=digest(str(root).encode())[:24]:
        raise ValueError('清单不属于当前项目目录，请重新扫描。')
    if not isinstance(plan.get('records'),list) or not all(isinstance(r,dict) and isinstance(r.get('path'),str) and isinstance(r.get('sha256'),str) for r in plan['records']):
        raise ValueError('清单记录不完整，请重新扫描。')
    return plan

def inject(b,k,kind,st,compact):
    text=b.decode('utf-8')
    if '/* 夏夏界面改造 ' in text or 'data-xx-v4=' in text:raise ValueError('已有主题层，先用原清单检查或撤销。')
    sheet=product_css(st,compact)
    mark=st+('-compact' if compact else '')
    sheet='/* 夏夏界面改造 '+mark+' */\n'+sheet.rstrip()+'\n/* 夏夏界面结束 */'
    if kind=='html':
        idx=position(text)
        if idx is None:raise ValueError('此网页没有适合插入样式的位置。请通过原有全局样式接入。')
        fragment='<style data-xx-v4="'+mark+'">\n'+sheet+'\n</style>\n'
        return (text[:idx]+fragment+text[idx:]).encode()
    if kind!='css' or not survey.known_css(k) or re.search(r'(?i)tailwind utilities|(?i:GENERATED FILE|DO NOT EDIT|sourceMappingURL=)',text):
        raise ValueError('请选择已被应用加载的可编辑全局 CSS。')
    return b+('\n'+sheet+'\n').encode()

def compare(b,r,style,compact):
    if digest(b)==r['sha256']:return '原始',b
    # 反向移除单个完整样式块，只有能逐字节还原当时的源码才允许撤销。
    pos=b.find('/* 夏夏界面改造 '.encode())
    end='/* 夏夏界面结束 */'.encode()
    tail=b.find(end,pos)
    if pos<0 or tail<0:return '已变动',b
    if r['target']=='css':
        original=b[:pos-1]+b[tail+len(end)+1:]
    else:
        a=b.rfind(b'<style data-xx-v4=',0,pos);z=b.find(b'</style>\n',tail)
        if a<0 or z<0:return '已变动',b
        original=b[:a]+b[z+len(b'</style>\n'):]
    if digest(original)!=r['sha256']:return '已变动',b
    if inject(original,r['path'],r['target'],style,compact)!=b:return '风格不一致',b
    return '已应用',original

def replace_one(f,old,new):
    # 临时文件同目录原子替换。任何源文件有新改动就停，不覆盖他人的编辑。
    if f.is_symlink() or f.resolve()!=f or f.stat().st_nlink!=1 or f.read_bytes()!=old:
        raise ValueError('执行前文件发生变化，请重新比对。')
    mode=stat.S_IMODE(f.stat().st_mode)
    fd,name=tempfile.mkstemp(dir=f.parent,prefix='.xx-change-')
    temp=Path(name)
    try:
        with os.fdopen(fd,'wb') as stream:
            stream.write(new);stream.flush();os.fsync(stream.fileno())
        temp.chmod(mode)
        if f.is_symlink() or f.resolve()!=f or f.read_bytes()!=old:raise ValueError('检测到并发编辑。')
        os.replace(temp,f)
    finally:
        if temp.exists():temp.unlink()

def inspect_changes(root,plan,style,all_pages,chosen,cmd):
    # 除样式入口外，另核对这次盘点过的文件。新页面、业务代码变化不能算作通过。
    latest=scan(root,'')
    def extra(p):
        reasons=('目录层级超限','扫描上限','单文件超限','无法读取目录','链接目录','页面不可读或编码不符','已排除的页面文件名','无安全 head 的页面')
        return {k:v for k,v in p['skipped'].items()if k in reasons}
    for p in (plan,latest):
        if all_pages and (p.get('uncovered') or extra(p)):
            raise ValueError('全页操作无法覆盖全部 HTML 入口，请核实 '+json.dumps([extra(p),p.get('uncovered',[])[:12]],ensure_ascii=False)+'。可明确指定可用的 --page。')
    before={r['path']:r for r in plan['records']}
    now={r['path']:r for r in latest['records']}
    if len(before)!=len(plan['records']):raise ValueError('清单文件有重复项。')
    changed=[]
    for name in sorted(set(before)&set(now)-set(chosen)):
        r=before[name]
        if r['sha256']==now[name]['sha256']:continue
        if r.get('target') in ('css','html'):
            state,_=compare(source(root,name).read_bytes(),r,style,plan['compact'])
            if state=='已应用':continue
        changed.append(name)
    changes={'新增':sorted(now.keys()-before.keys()),'移除或无法读取':sorted(before.keys()-now.keys()),'有其他改动':changed}
    if any(changes.values()) or latest['skipped']!=plan['skipped']:
        change={k:v[:12] for k,v in changes.items() if v}
        if latest['skipped']!=plan['skipped']:change['未检查范围有变化']=latest['skipped']
        raise ValueError('项目与清单有差异。核实后再继续。'+json.dumps(change,ensure_ascii=False))
    if cmd=='verify' and latest['skipped']:
        print('本次静态检查未覆盖',json.dumps(latest['skipped'],ensure_ascii=False))
    return len(now)

def process(cmd,project,planfile,style,pages=(),all_pages=False,css='',confirm=False):
    root=root_at(project);plan=load_plan(root,planfile)
    if style not in STYLES:raise ValueError('请指定 --style 风格编号，例如 glass。')
    if sum(bool(x) for x in (pages,all_pages,css))!=1:raise ValueError('选择 --page、--all-pages 或 --css 中的一种。')
    targets={r['path']:r for r in plan['records'] if r.get('target') in ('css','html')}
    if all_pages:
        chosen=[k for k,r in targets.items() if r['target']=='html']
    elif css:chosen=[css]
    else:chosen=list(dict.fromkeys(pages))
    if not chosen:raise ValueError('未找到可自动试改的 HTML 入口。请核实公共样式入口或按项目说明接入。')
    changes=[];status={};compact=plan['compact']
    for name in chosen:
        r=targets.get(name)
        if not r or r['target']!=('css' if css else 'html'):raise ValueError('文件不是本次清单中对应的 HTML 或全局 CSS 入口。')
        if (css and not survey.known_css(name))or (not css and Path(name).suffix.lower()not in survey.PAGES):
            raise ValueError('入口类型不符。')
        f=source(root,name);b=f.read_bytes()
        state,original=compare(b,r,style,compact)
        status[name]=state
        if state not in ('原始','已应用'):raise ValueError(f'{name} {state}。未写入，请核对原清单和改动。')
        if cmd=='apply' and state=='原始':
            changes.append((f,b,inject(b,name,r['target'],style,compact)))
        if cmd=='undo' and state=='已应用':changes.append((f,b,original))
    if cmd!='undo':
        count=inspect_changes(root,plan,style,all_pages,chosen,cmd)
    if cmd=='verify':
        print(json.dumps(status,ensure_ascii=False))
        if set(status.values())!={'已应用'}:raise ValueError('尚有入口未应用指定主题。')
        if plan.get('missing'):print('新增功能需单独实现和测试，样式比对不能验证这些需求。')
        print('已核对',len(chosen),'个样式入口，移除本次主题后，这些入口与原文件一致。共比对',count,'个清单内源文件。未覆盖忽略目录和运行时业务，需另测实际操作。')
        return
    if not confirm:
        print('仅预演。拟改动',len(changes),'个文件。',json.dumps(status,ensure_ascii=False));return
    done=[]
    try:
        for f,b,new in changes:
            replace_one(f,b,new);done.append((f,b,new))
            if f.read_bytes()!=new:raise ValueError('写入后复核失败。')
    except BaseException as problem:
        failed=[]
        for f,b,new in reversed(done):
            try:replace_one(f,new,b)
            except Exception:failed.append(str(f.relative_to(root)))
        if failed:raise ValueError('部分文件有后续编辑，需人工核对：'+', '.join(failed)) from problem
        raise
    print('已应用' if cmd=='apply' else '已撤销',len(done),'个文件，未动其余文件。')
    if cmd=='apply':print('请启动项目复核页面，确认业务流程、交互和布局。样式层不新增业务逻辑。')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    parts=p.add_subparsers(dest='cmd',required=True)
    audit=parts.add_parser('scan',help='只读扫描，输出选款 HTML 和本机 JSON 清单')
    audit.add_argument('project');audit.add_argument('--query',default='');audit.add_argument('--style',default='')
    audit.add_argument('--out',required=True);audit.add_argument('--compact',action='store_true')
    for cmd,label in [('apply','按清单添加样式层'),('undo','精确撤销'),('verify','核对已改文件')]:
        sp=parts.add_parser(cmd,help=label);sp.add_argument('project');sp.add_argument('--plan',required=True)
        sp.add_argument('--style',required=True)
        select=sp.add_mutually_exclusive_group(required=True)
        select.add_argument('--page',action='append',default=[])
        select.add_argument('--all-pages',action='store_true')
        select.add_argument('--css',default='')
        if cmd!='verify':sp.add_argument('--confirm',action='store_true',help='用户已同意时写入，省略只预演')
    a=p.parse_args()
    if a.cmd=='scan':inspect(a.project,a.query,a.out,a.style,a.compact)
    else:process(a.cmd,a.project,a.plan,a.style,a.page,a.all_pages,a.css,getattr(a,'confirm',False))
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError,TypeError,AttributeError,RuntimeError) as e:sys.exit('未完成。'+str(e))
