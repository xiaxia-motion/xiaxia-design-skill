const lanes=['待开始','进行中','已完成'];
let cards=[['画一版动效分镜','创意',1],['调整首屏层级','设计',0],['补交互状态','开发',1],['整理素材授权','内容',2],['测试窄屏和键盘','测试',0],['确认发布档期','内容',2]].map(([text,tag,state],id)=>({id,text,tag,state}));
let uid=10;
const past=undoable(()=>cards,x=>{cards=x;paint()});
const tools=row(root,'tile line'),add=el('form','bar',null,tools),name=field(add,'新任务');name.required=true;name.maxLength=64;
const go=el('button','primary','添加任务',add);go.type='submit';const bar=row(tools),find=field(bar,'搜索任务','search');
button(bar,'撤销',()=>past.undo());const grid=row(root,'xx-board');
find.oninput=paint;
add.onsubmit=e=>{e.preventDefault();if(!name.value.trim())return;past.push();cards.push({id:uid++,text:name.value.trim(),tag:'新任务',state:0});name.value='';find.value='';paint();announce('已添加到待开始。')};
function move(t,d){if(d<0||d>=lanes.length||d===t.state)return;past.push();t.state=d;paint();grid.querySelector('[data-card="'+t.id+'"] button:not(:disabled)')?.focus({preventScroll:true});announce('已移至'+lanes[d]+'。')}
function paint(){
 grid.replaceChildren();
 lanes.forEach((s,i)=>{
  const col=row(grid,'panel column');col.dataset.lane=i;
  const stack=cards.filter(c=>c.state===i&&(c.text+c.tag).toLowerCase().includes(find.value.trim().toLowerCase()));
  const head=row(col,'line');el('h2','',s,head);el('span','tag',stack.length,head);
  stack.forEach(c=>{
   const card=row(col,'taskcard');card.dataset.card=c.id;
   const grip=el('div','drag',null,card);el('span','label','⠿　'+c.tag,grip);el('h3','',c.text,grip);
   const actions=row(card,'line');
   const prev=button(actions,'←',()=>move(c,i-1),'sm',c.text+' 移向左列'),next=button(actions,'→',()=>move(c,i+1),'sm',c.text+' 移向右列');
   prev.disabled=i===0;next.disabled=i===2;
   drawDrag(grip,(x,y,over)=>{const target=over?.closest('[data-lane]');if(target&&grid.contains(target))move(c,+target.dataset.lane)})
  });
  if(!stack.length)empty(col,'可拖入任务')
 })
}
paint();
