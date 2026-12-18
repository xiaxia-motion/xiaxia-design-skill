let tasks=[['资料整理',0,3,-1],['结构设计',3,3,0],['视觉规范',3,5,0],['界面实现',8,4,2],['可用性测试',12,3,3],['交付',15,1,4]].map(([name,day,len,pre],id)=>({id,name,day,len,pre}));
let current=2;
const initial=new Date();initial.setHours(12,0,0,0);initial.setDate(initial.getDate()-(initial.getDay()+6)%7);
const when=d=>{const a=new Date(initial);a.setDate(initial.getDate()+d);return (a.getMonth()+1)+'/'+a.getDate()};
const undo=undoable(()=>[tasks,current],a=>{[tasks,current]=a;paint()});
const p=row(root,'panel column'),top=row(p,'line'),title=el('h2','',null,top),bar=row(top);
button(bar,'撤销',()=>undo.undo(),'sm');
button(bar,'新任务',()=>{if(tasks.length>=80)return announce('最多 80 项任务。',true);undo.push();current=tasks.length;tasks.push({id:current,name:'新任务 '+(current+1),day:0,len:1,pre:-1});paint();name.focus();name.select()},'primary');
const wrap=row(p,'wide');wrap.tabIndex=0;wrap.setAttribute('aria-label','任务时间轴，可横向滚动');
const chart=row(wrap,'xx-gantt'),hint=el('div','quiet','按住色块左右拖动，或选中后按左右方向键。后序任务会自动顺延。',p);
// 看板和时间轴共用同一份任务数据、依赖校验与撤销记录。
let lanes=null;
if(api.options.sync){
 const section=row(root,'panel column xx-plan');
 const head=row(section,'line');el('h2','','任务看板',head);
 const pager=row(head);
 function shift(sign){lanes.scrollBy({left:sign*160})}
 button(pager,'←',()=>shift(-1),'sm','前一天');button(pager,'→',()=>shift(1),'sm','后一天');
 el('div','quiet','将卡片拖到另一天，或用左右方向键调整。点选后可编辑名称和工期。',section);
 lanes=row(section,'xx-lanes');lanes.tabIndex=0;lanes.setAttribute('aria-label','按开始日期分组的任务');
}
function drawBoard(days){
 const left=lanes.scrollLeft;
 lanes.replaceChildren();
 for(let day=0;day<Math.min(366,Math.max(days+6,18));day++){
  const col=row(lanes,'xx-lane');col.dataset.schedDay=day;
  const items=tasks.filter(t=>t.day===day);
  const heading=row(col,'line');el('strong','',when(day),heading);el('span','label',items.length,heading);
  for(const t of items){
   const card=button(col,'',()=>{current=t.id;paint();selectCard(t.id)},'xx-board-card drag',t.name+'，开始于 '+when(day));
   card.dataset.task=t.id;card.setAttribute('aria-pressed',String(t.id===current));
   el('b','',t.name,card);el('small','',t.len+' 天 · 至 '+when(t.day+t.len-1),card);
   function jump(date){
    if(date===t.day)return;
    update({...t,day:date});selectCard(t.id)
   }
   card.onkeydown=e=>{if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();jump(t.day+(e.key==='ArrowRight'?1:-1))}};
   drawDrag(card,(x,y,over)=>{
    const dst=over?.closest('[data-sched-day]');
    if(dst&&lanes.contains(dst))jump(Number(dst.dataset.schedDay));
   });
  }
 }
 lanes.scrollLeft=left;
}
function selectCard(id){
 const active=lanes.querySelector('[data-task="'+id+'"]');
 if(active){active.focus({preventScroll:true});const col=active.parentElement;const x=col.getBoundingClientRect().left-lanes.getBoundingClientRect().left;
 if(x<0||x+col.offsetWidth>lanes.clientWidth)lanes.scrollLeft+=x}
}
const f=el('form','panel bar',null,root);
function entry(l){const box=el('label','column',null,f);el('span','label',l,box);return box}
const name=field(entry('任务名称'),'任务名称'),start=field(entry('第几天开始'),'开始日','number'),len=field(entry('工期 / 天'),'工期','number'),before=sel(entry('前置任务'),'前置任务',[]);
for(const n of [start,len]){n.min=1;n.max=366;n.step=1;n.required=true}
name.required=true;name.maxLength=42;
const save=el('button','primary','应用调整',f);save.type='submit';
f.onsubmit=e=>{e.preventDefault();update({...tasks[current],name:name.value.trim(),day:+start.value-1,len:+len.value,pre:+before.value})};
function update(t,focus=false){
 if(!t.name||t.day<0||t.len<1||t.day>365||t.len>366||!Number.isInteger(t.len)||!Number.isInteger(t.day))return announce('请核对任务与日期。',true);
 const copy=tasks.map(x=>x.id===t.id?{...t}:{...x});
 const active=new Set(),seen=new Set();
 function order(i){
  if(active.has(i))return false;if(seen.has(i))return true;active.add(i);
  const a=copy[i];if(a.pre>=0){if(!order(a.pre))return false;const pre=copy[a.pre];a.day=Math.max(a.day,pre.day+pre.len)}
  active.delete(i);seen.add(i);return true
 }
 if(!copy.every(x=>order(x.id)))return announce('依赖形成循环，已保留原计划。',true);
 if(copy.some(x=>x.day+x.len>366))return announce('示例时间轴最多一年。',true);
 const adjusted=copy[t.id].day!==t.day,shifted=copy.filter((x,i)=>i!==t.id&&tasks[i].day!==x.day).length;
 undo.push();current=t.id;tasks=copy;paint();
 if(focus)chart.querySelector('[data-id="'+current+'"]').focus({preventScroll:true});
 announce((adjusted?'起始日已按前置任务校正。':'已更新。')+(shifted?'顺延 '+shifted+' 个关联任务。':''))
}
function paint(){
 const days=Math.max(...tasks.map(x=>x.day+x.len)),size=Math.max(18,days+1);
 if(lanes)drawBoard(days);
 title.textContent='交付排期 · '+days+' 天';
 chart.replaceChildren();chart.style.minWidth=(160+size*43)+'px';chart.style.setProperty('--n',size);
 const head=row(chart,'timeline');el('b','caption','任务 / 起点',head);
 const dates=row(head,'cells');
 for(let d=0;d<size;d++)el('span',d%7>=5?'muted':'',when(d),dates);
 for(const t of tasks){
  const line=row(chart,'timeline'),a=el('div','caption',null,line);el('b','',t.name,a);el('small','',t.pre<0?'无前置':'接 '+tasks[t.pre].name,a);
  const area=row(line,'cells band');
  const item=button(area,t.len+' 天',()=>{current=t.id;paint();chart.querySelector('[data-id="'+t.id+'"]').focus({preventScroll:true})},'drag xx-task',t.name+' '+when(t.day)+'，工期 '+t.len+' 天');
  item.dataset.id=t.id;item.style.gridColumn=(t.day+1)+' / span '+t.len;item.setAttribute('aria-pressed',String(current===t.id));
  function move(delta){update({...t,day:t.day+delta},true)}
  drawDrag(item,x=>move(Math.round(x/(area.getBoundingClientRect().width/size))));
  item.onkeydown=e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();move(e.key==='ArrowLeft'?-1:1)}}
 }
 const t=tasks[current];name.value=t.name;start.value=t.day+1;len.value=t.len;
 before.replaceChildren(new Option('无前置','-1'));tasks.filter(x=>x.id!==current).forEach(x=>before.add(new Option(x.name,String(x.id))));before.value=String(t.pre)
}
paint();
