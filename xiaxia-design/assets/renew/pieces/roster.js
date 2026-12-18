// 以本地日历日期和墙上时间排班，不用毫秒跨越夏令时计算时长。
const people=['乔一','陈夏','林禾','周晴'];
const days=['周一','周二','周三','周四','周五','周六','周日'];
const stamp=(t)=>Date.UTC(t.getFullYear(),t.getMonth(),t.getDate())/86400000;
const today=stamp(new Date()),monday=today-(new Date().getDay()+6)%7;
const iso=d=>new Date(d*86400000).toISOString().slice(0,10);
const fmt=m=>String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
const clock=t=>Number(t.slice(0,2))*60+Number(t.slice(3));
const end=a=>a.day*1440+a.b+(a.b<a.a?1440:0),start=a=>a.day*1440+a.a;
let uid=30,week=monday,chosen=1,shifts=[
 [0,0,9,13],[1,0,14,18],[0,1,9,16],[2,1,10,18],[2,2,22,6],[3,2,12,17],
 [1,3,12,18],[3,4,9,18],[0,5,10,15],[1,6,9,13],[2,4,11,16],[3,0,19,23]
].map(([person,d,a,b],i)=>({id:i+1,person,day:monday+d,a:a*60,b:b*60}));
const stack=undoable(()=>[shifts,week,chosen],s=>{[shifts,week,chosen]=s;paint();load()});
const panel=row(root,'panel column'),top=row(panel,'line'),head=el('h2','',null,top),nav=row(top);
button(nav,'‹',()=>moveWeek(-7),'sm','上一周');button(nav,'本周',()=>moveWeek(monday-week),'sm');button(nav,'›',()=>moveWeek(7),'sm','下一周');
button(nav,'新增班次',()=>{chosen=null;load();paint();person.focus()},'primary');
const holder=row(panel,'wide');holder.tabIndex=0;holder.setAttribute('aria-label','可左右滚动的周排班');
const grid=row(holder,'xx-shifts');
const meta=row(panel,'line');const info=el('span','quiet','',meta);
el('span','quiet','点班次可编辑，也可拖到其他日期或成员。',meta);
const editor=row(root,'panel column'),caption=row(editor,'line'),editing=el('h2','',null,caption);
button(caption,'撤销',()=>stack.undo(),'sm');
const form=el('form','bar',null,editor);
function control(label){const box=el('label','column',null,form);el('span','label',label,box);return box}
const person=sel(control('成员'),'成员',people.map((n,i)=>[i,n])),date=field(control('日期'),'日期','date'),
a=field(control('开始'),'开始','time'),b=field(control('结束'),'结束','time');
for(const i of [date,a,b])i.required=true;
const save=el('button','primary','保存班次',form);save.type='submit';
const remove=button(form,'删除',()=>{if(!chosen)return;stack.push();shifts=shifts.filter(x=>x.id!==chosen);chosen=null;load();paint();announce('已删除，可撤销。')},'danger');
el('div','quiet','结束早于开始表示次日下班。冲突检查同时覆盖前一天和后一天。',editor);
function load(){
 const s=shifts.find(x=>x.id===chosen);person.value=String(s?.person??0);date.value=iso(s?.day??week);
 a.value=fmt(s?.a??540);b.value=fmt(s?.b??1020);editing.textContent=s?'编辑班次':'新增班次';remove.disabled=!s
}
function moveWeek(n){week+=n;chosen=null;load();paint()}
function update(s){
 if(!Number.isInteger(s.day)||s.day<0-719162||s.day>2932896||!Number.isFinite(s.a+s.b)||s.a===s.b)return announce('请设置不同的上下班时间。',true);
 const hit=shifts.find(x=>x.person===s.person&&s.id!==x.id&&start(x)<end(s)&&end(x)>start(s));
 if(hit)return announce(people[s.person]+' 有排班冲突，原班次未动。请避开 '+iso(hit.day)+' '+fmt(hit.a)+' – '+fmt(hit.b)+'。',true);
 stack.push();
 if(s.id==null){s.id=uid++;shifts.push(s)}else shifts=shifts.map(x=>x.id===s.id?s:x);
 chosen=s.id;week=s.day-((s.day-monday)%7+7)%7;paint();load();announce('已保存 '+people[s.person]+' 的班次。')
}
form.onsubmit=e=>{e.preventDefault();update({id:chosen,person:+person.value,day:Date.parse(date.value+'T00:00:00Z')/86400000,a:clock(a.value),b:clock(b.value)})};
function paint(){
 head.textContent=iso(week).slice(5).replace('-',' / ')+' — '+iso(week+6).slice(5).replace('-',' / ');
 grid.replaceChildren();el('div','who','成员',grid);
 for(let d=0;d<7;d++)el('div','day'+(today===week+d?' today':''),days[d]+' '+iso(week+d).slice(-2),grid);
 let mins=0;
 people.forEach((name,p)=>{
  const who=el('div','who',name,grid);
  for(let d=week;d<week+7;d++){
   const cell=row(grid,'slot');cell.dataset.person=p;cell.dataset.day=d;
   const slots=shifts.filter(x=>x.person===p&&x.day<=d&&end(x)>d*1440).sort((x,y)=>start(x)-start(y));
   for(const x of slots){
    const cross=x.a>x.b,tail=x.day<d;
    const range=tail?'续至 '+fmt(x.b):fmt(x.a)+' – '+(cross?'次日':'')+fmt(x.b);
    const tile=button(cell,range,()=>{chosen=x.id;load();paint();grid.querySelector('[data-id="'+x.id+'"]')?.focus({preventScroll:true})},'shift drag '+(tail?'tail':''),name+' '+iso(d)+' '+range);
    tile.setAttribute('aria-pressed',String(chosen===x.id));tile.dataset.id=x.id;
    drawDrag(tile,(_,__,over)=>{const dst=over?.closest('.slot');if(!dst||!grid.contains(dst))return;update({...x,day:Number(dst.dataset.day)-(tail?1:0),person:Number(dst.dataset.person)})});
    mins+=Math.min((d+1)*1440,end(x))-Math.max(d*1440,start(x))
   }
   if(!slots.length||slots.every(s=>s.day<d))button(cell,'＋',()=>{chosen=null;load();date.value=iso(d);person.value=String(p);paint();a.focus()},'ghost add',name+' '+iso(d)+' 新增班次')
  }
 });
 info.textContent=people.length+' 位成员 · 本周 '+Number((mins/60).toFixed(2))+' 小时';
}
load();paint();
