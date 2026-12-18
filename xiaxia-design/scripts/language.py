"""把已有 40 套设计的色板和材质翻成可复用的界面变量。"""
import json
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
STYLES = json.loads((ASSETS/'library.json').read_text(encoding='utf-8'))['styles']
# 圆角、基础字号、控件高度、网格步长、反馈毫秒、材质
DETAILS = {
    'glass':(20,15,44,8,240,'glass'), 'minimal':(5,15,42,8,140,'flat'),
    'brut':(3,16,46,8,100,'hard'), 'analog':(14,15,44,8,170,'machined'),
    'soft':(20,15,46,10,190,'soft'), 'jelly':(26,16,48,10,320,'candy'),
    'swiss':(0,15,40,8,140,'rule'), 'bauhaus':(2,16,44,8,180,'print'),
    'ink':(6,16,46,10,300,'ink'), 'pixel':(0,15,44,8,100,'hard'),
    'metal':(12,14,40,6,160,'machined'), 'print':(2,16,44,8,170,'print'),
    'terminal':(1,14,40,6,80,'line'), 'paper':(14,16,44,8,200,'cut'),
    'aurora':(22,15,44,8,280,'glass'), 'news':(0,16,40,8,150,'double'),
    'memphis':(18,16,46,8,240,'hard'), 'clay':(25,16,48,10,300,'candy'),
    'blueprint':(4,14,40,6,140,'grid'), 'eink':(5,16,44,8,100,'line'),
    'y2k':(24,15,46,8,250,'glass'), 'deco':(3,16,44,10,230,'double'),
    'cork':(9,16,44,8,170,'cut'), 'neon':(16,15,44,8,200,'light'),
    'ocean':(18,15,44,8,260,'glass'), 'linen':(12,16,44,10,240,'thread'),
    'hud':(4,14,40,6,100,'line'), 'pop':(20,16,48,8,190,'hard'),
    'wood':(10,16,44,8,190,'ink'), 'orbit':(24,15,44,10,310,'glass'),
    'ticket':(10,15,40,6,150,'thread'), 'minimaljp':(9,16,46,12,320,'ink'),
    'cyber':(2,14,40,6,120,'light'), 'pastel':(20,16,46,10,240,'cut'),
    'synth':(14,15,42,8,210,'light'), 'bento':(18,15,42,8,170,'tile'),
    'circuit':(6,14,40,6,120,'grid'), 'botanic':(15,16,46,10,240,'ink'),
    'film':(6,15,44,8,200,'thread'), 'fold':(4,15,44,8,180,'cut')
}

def rgb(c):
    return tuple(bytes.fromhex(c.lstrip('#')))

def mix(a,b,t):
    return '#'+''.join('%02x'%round(x*(1-t)+y*t) for x,y in zip(rgb(a),rgb(b)))

def luminance(c):
    v=[x/255 for x in rgb(c)]
    v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
    return sum(a*b for a,b in zip(v,(.2126,.7152,.0722)))

def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)))
    return (y+.05)/(x+.05)

def readable(color,bg,ratio=4.6):
    end=max(['#ffffff','#000000'],key=lambda c:contrast(c,bg))
    for i in range(41):
        v=mix(color,end,i/40)
        if contrast(v,bg)>=ratio:return v
    return end

def theme(key,compact=False):
    if key not in DETAILS: raise ValueError('风格不在目录内，请用 ui.py --list 查看。')
    cn,en,gesture,bg,paper,text,accent=STYLES[key]
    rad,fs,height,step,ms,material=DETAILS[key]
    bg,paper,text,accent=['#'+x for x in (bg,paper,text,accent)]
    dark=luminance(paper)<.25
    if compact: rad=min(rad,12);height=36;step=min(step,6);fs=14
    text=readable(text,paper,7)
    page=mix(paper,bg,.68 if dark else .35)
    if contrast(text,page)<5:page=mix(page,paper,.6)
    link=readable(accent,paper)
    inverse=max(['#ffffff','#111111','#000000'],key=lambda c:contrast(c,accent))
    muted=readable(mix(paper,text,.66),paper,4.85)
    stroke=mix(paper,text,.18 if dark else .14)
    font='-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif'
    titlefont=font
    if key in ('pixel','blueprint','terminal','hud','ticket','cyber','metal','eink','circuit'):
        titlefont='ui-monospace,"SFMono-Regular",Consolas,'+font
    elif key in ('ink','news','wood','deco','minimaljp','botanic','linen','cork'):
        titlefont='Georgia,"Songti SC","Noto Serif CJK SC",serif'
    duration=str(ms)+'ms'
    easing='cubic-bezier(.2,.86,.24,1)'
    if material=='candy':easing='cubic-bezier(.24,1.45,.36,1)'
    if key in ('pixel','terminal'):easing='steps(3,end)'
    shadow='0 10px 30px -16px '+text+'35'
    edge='1px solid '+stroke
    surface=paper
    pattern='none'
    blur='none'
    push='none'
    if material=='glass':
        edge='1px solid #ffffff'+('38' if dark else 'ca')
        shadow='inset 0 1px 0 #ffffff55,0 18px 46px -26px '+('#000000b0' if dark else text+'64')
        blur='saturate(135%) blur(18px)'
        surface=paper+('ed' if dark else 'dc')
        pattern=f'radial-gradient(ellipse at 5% 0%,{accent}22,transparent 46%),radial-gradient(ellipse at 96% 14%,{bg}b3,transparent 53%)'
        if key=='glass':pattern='radial-gradient(ellipse at 92% 18%,#cbb1ff80,transparent 58%),radial-gradient(ellipse at 14% 95%,#63cdd960,transparent 49%),linear-gradient(150deg,#a8c7fe64,transparent 57%)'
    elif material=='soft':
        shadow='-6px -6px 14px #ffffffba,8px 8px 18px #55658138';edge='1px solid #ffffff35'
        push='inset 3px 3px 7px #63738e55,inset -3px -3px 8px #ffffff99'
    elif material=='candy':
        shadow='inset 0 -5px 0 '+text+'14,inset 0 3px 1px #ffffffc9,0 9px 16px -8px '+text+'40'
    elif material in ('hard','cut','print'):
        edge=('2px solid '+text if material=='hard' else '1px solid '+stroke)
        shadow='4px 4px 0 '+(text if material=='hard' else mix(bg,text,.22))
        push='0 1px 0 '+text
    elif material=='grid':
        pattern=f'linear-gradient({accent}0d 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,{accent}0d 1px,transparent 1px) 0 0/24px 24px'
        edge='1px solid '+accent+'55';shadow='none'
    elif material=='light':
        shadow=f'inset 0 0 0 1px {accent}36,0 0 22px {accent}16'
    elif material=='machined':
        shadow='inset 0 1px 0 #ffffff, inset 0 -2px 0 '+text+'22,0 3px 9px '+text+'22'
    elif material=='double':
        edge='3px double '+mix(text,paper,.35);shadow='none'
    elif material=='thread':
        edge='1px dashed '+mix(text,paper,.5)
    elif material in ('line','flat','rule','ink'):
        shadow='none'
        if material in ('line','rule'): edge='1px solid '+mix(text,paper,.42)
    t=dict(page=page,base=bg,paper=paper,ink=text,muted=muted,line=stroke,accent=accent,
           on=inverse,link=link,soft=mix(paper,accent,.13 if dark else .08),
           ring=readable(accent,paper,3.1),danger=readable('#c14339',paper),
           success=readable('#147255',paper),surface=surface,pattern=pattern,edge=edge,shadow=shadow,
           press=push,blur=blur,radius=f'{rad}px',small=f'{round(rad*.55)}px',type=font,
           heading=titlefont,unit=f'{step}px',size=f'{fs}px',height=f'{height}px',time=duration,
           ease=easing,mode='dark' if dark else 'light')
    if material=='glass':gesture='半透明面板与浅色高光，重点控件保留清晰对比'
    return {'id':key,'name':cn,'en':en,'gesture':gesture,'material':material,'tokens':t}

def variables(t):
    return ''.join('--xx-'+k+':'+v+';' for k,v in t['tokens'].items())

def product_css(key,compact=False):
    sheet=(ASSETS/'renew'/'product.css').read_text(encoding='utf-8')
    # 保留框架内置的危险、成功、告警、无效、选中和禁用等语义。
    state=','.join('[class*="'+name+'" i]' for name in (
       'danger','destructive','warning','success','error','invalid','negative','delete','disabled','is-link','is-circle','icon-only','icon-button','iconbutton'))
    state+=',[data-variant="destructive"],[data-color="error"],[data-status],[data-intent="danger"],[data-state="invalid"],[aria-invalid=true],[aria-disabled=true],:disabled,.is-error *,.has-error *,.ant-form-item-has-error *,.Mui-error *'
    t=theme(key,compact)
    frost=''
    if t['material']=='glass':
        layer='body :is([data-xx-frost],nav a:not(:has(*)),nav button:not(:has(*)),.tabs button:not(:has(*)),button.primary:not(:has(*)),[data-xx=nav]:not(:has(*))):not(:where([data-xx-keep],[data-xx-keep] *,'+state+'))'
        frost=layer+'{background-image:linear-gradient(125deg,#ffffff16,transparent 46%,#ffffff06 70%,#ffffff10);-webkit-backdrop-filter:var(--xx-blur);backdrop-filter:var(--xx-blur)}'
        frost+='\n@media (prefers-reduced-transparency:reduce){\n  :root{--xx-surface:var(--xx-paper);--xx-blur:none}\n  '+layer+'{background-image:none;-webkit-backdrop-filter:none;backdrop-filter:none}\n}'
    return sheet.replace('@@VARS@@',variables(t)).replace('@@STATUS@@',state).replace('@@FROST@@',frost)
