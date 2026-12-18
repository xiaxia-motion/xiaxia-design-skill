let nodes=[{id:1,x:7,y:41,name:'收到需求'},{id:2,x:40,y:13,name:'整理素材'},{id:3,x:40,y:67,name:'编写文案'},{id:4,x:73,y:41,name:'提交审阅'}],edges=[[1,2],[1,3],[2,4]],chosen=3,link=null,uid=5;
const undo=undoable(()=>[nodes,edges,chosen],v=>{[nodes,edges,chosen]=v;link=null;paint()});
const p=row(root,'panel column'),bar=row(p,'line'),stats=el('h2','',null,bar),tools=row(bar);
button(tools,'撤销',()=>undo.undo(),'sm');button(tools,'添加节点',()=>{if(nodes.length>=30)return announce('最多 30 个节点。',true);undo.push();const name='步骤 '+uid;chosen=uid++;nodes.push({id:chosen,x:(17*uid)%65+4,y:(23*uid)%64+10,name});link=null;paint();editor.select()},'primary');
const wrap=row(p,'wide'),canvas=row(wrap,'xx-flow');
const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');svg.setAttribute('viewBox','0 0 900 408');svg.setAttribute('aria-hidden','true');canvas.append(svg);
const toolbar=row(root,'panel column'),actions=row(toolbar,'line'),form=el('form','bar',null,actions),editor=field(form,'节点名称');editor.maxLength=32;editor.required=true;
const apply=el('button','','改名',form);apply.type='submit';
const ops=row(actions);const connect=button(ops,'开始连线',()=>{link=link?null:chosen;paint();announce(link?'选择另一个节点作为终点。':'已取消连线。')},'primary');
const remove=button(ops,'移除节点',()=>{if(nodes.length===1)return;undo.push();nodes=nodes.filter(n=>n.id!==chosen);edges=edges.filter(e=>!e.includes(chosen));chosen=nodes[0].id;link=null;paint()},'danger');
const list=row(toolbar);
const lookup=k=>nodes.find(n=>n.id===k);
form.onsubmit=e=>{e.preventDefault();const n=editor.value.trim();if(!n)return;undo.push();lookup(chosen).name=n;paint()};
function wire(a,b){
 if(a===b||edges.some(e=>e[0]===a&&e[1]===b))return announce('不能重复连接或连接自身。',true);
 function reaches(k,seen){if(k===a)return true;if(seen.has(k))return false;seen.add(k);return edges.some(e=>e[0]===k&&reaches(e[1],seen))}
 if(reaches(b,new Set()))return announce('此连接会形成循环，原图未改变。',true);
 undo.push();edges.push([a,b]);chosen=b;link=null;paint();announce('已连接。')
}
function scales(){
 const width=canvas.clientWidth||900;
 const nodeWidth=canvas.querySelector('.node')?.offsetWidth||146;
 return {width,nodeWidth,sx:(width-nodeWidth-6)/83}
}
function paths(){
 const {width,nodeWidth,sx}=scales();svg.setAttribute('viewBox','0 0 '+width+' 408');svg.replaceChildren();
 for(const [a,b]of edges){
  const s=lookup(a),t=lookup(b),sign=s.x<=t.x?1:-1,x=3+s.x*sx+(sign>0?nodeWidth:0),y=s.y*4.08+31,u=3+t.x*sx+(sign>0?0:nodeWidth),v=t.y*4.08+31;
  const path=document.createElementNS(svg.namespaceURI,'path');
  path.setAttribute('d','M '+x+' '+y+' C '+(x+Math.min(width*.055,60)*sign)+' '+y+' '+(u-Math.min(width*.055,60)*sign)+' '+v+' '+u+' '+v+' m '+(-9*sign)+' -5 l '+(9*sign)+' 5 l '+(-9*sign)+' 5');
  path.setAttribute('class','wire');svg.append(path)
 }
}
function paint(){
 stats.textContent=nodes.length+' 个节点 · '+edges.length+' 条连接';editor.value=lookup(chosen).name;connect.textContent=link?'取消连线':'开始连线';remove.disabled=nodes.length===1;
 canvas.querySelectorAll('button').forEach(e=>e.remove());
 nodes.forEach(n=>{
  const b=button(canvas,n.name,()=>{if(link)return wire(link,n.id);chosen=n.id;paint();canvas.querySelector('[data-id="'+n.id+'"]').focus({preventScroll:true})},'node drag');
  b.title=n.name;b.dataset.id=n.id;b.setAttribute('aria-pressed',String(n.id===chosen));b.style.left=(3+n.x*scales().sx)+'px';b.style.top=n.y+'%';
  function move(dx,dy,commit){const x=Math.min(83,Math.max(.5,n.x+dx/scales().sx)),y=Math.min(84,Math.max(1,n.y+dy/4.08));if(commit){undo.push();n.x=x;n.y=y;chosen=n.id;paint();canvas.querySelector('[data-id="'+n.id+'"]').focus({preventScroll:true})}else{b.style.left=(3+x*scales().sx)+'px';b.style.top=y+'%';const cur=[n.x,n.y];n.x=x;n.y=y;paths();[n.x,n.y]=cur}}
  drawDrag(b,(x,y)=>move(x,y,true),(x,y)=>move(x,y,false));
  b.onkeydown=e=>{if(!/^Arrow/.test(e.key))return;e.preventDefault();move(e.key==='ArrowLeft'?-12:e.key==='ArrowRight'?12:0,e.key==='ArrowUp'?-12:e.key==='ArrowDown'?12:0,true)}
 });
 paths();list.replaceChildren();
 edges.forEach(([s,t],i)=>button(list,lookup(s).name+' → '+lookup(t).name+' ×',()=>{undo.push();edges.splice(i,1);paint();announce('已断开连接。')},'sm','移除连接 '+lookup(s).name+' 到 '+lookup(t).name))
}
paint();el('span','quiet','拖动节点或用方向键移动。选中起点，点「开始连线」再点终点。点下方连接可移除。',p);

new ResizeObserver(()=>{const {sx}=scales();for(const el of canvas.querySelectorAll('.node'))el.style.left=(3+lookup(+el.dataset.id).x*sx)+'px';paths()}).observe(canvas);
