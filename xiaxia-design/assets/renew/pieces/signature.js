const panel=row(root,'panel column'),top=row(panel,'line'),tools=row(top);
const pen=field(tools,'笔迹颜色','color','#183464');pen.style.height='38px';pen.style.width='55px';
const w=field(tools,'笔触粗细','range',5);w.min=1;w.max=14;w.step=1;
const size=el('output','tag','5 px',tools);w.oninput=()=>size.textContent=w.value+' px';
const ops=row(top);
const canvas=el('canvas','pad',null,panel);canvas.width=1800;canvas.height=750;canvas.setAttribute('aria-label','签名区，支持鼠标、手指和压感笔');canvas.setAttribute('role','img');
const g=canvas.getContext('2d');
let strokes=[],current=null;
const undo=button(ops,'撤销',()=>{if(current)return;strokes.pop();redraw()});
const clear=button(ops,'清空',()=>{strokes=[];current=null;redraw()},'ghost');
const save=button(ops,'导出透明 PNG',()=>canvas.toBlob(blob=>{download(blob,'手写签名.png');announce('已导出透明底 PNG，未上传。')},'image/png'),'primary');
const info=row(panel,'line');
el('div','quiet','在白色区域书写。支持笔压的设备可改变线宽，网格不会导出。',info);
const report=el('span','tag','',info);
function stroke(last,p,ink,thick){
 g.lineCap='round';g.lineJoin='round';g.strokeStyle=ink;g.fillStyle=ink;g.lineWidth=thick*2*(.25+p[2]*1.5);
 g.beginPath();if(!last){g.arc(p[0],p[1],g.lineWidth/2,0,Math.PI*2);g.fill()}else{g.moveTo(last[0],last[1]);g.lineTo(p[0],p[1]);g.stroke()}
}
function buttons(){undo.disabled=clear.disabled=save.disabled=!strokes.length;report.textContent=strokes.length+' 笔'}
function redraw(){g.clearRect(0,0,canvas.width,canvas.height);strokes.forEach(s=>s.pts.forEach((p,i)=>stroke(s.pts[i-1],p,s.ink,s.w)));buttons()}
function sample(e){
 const b=canvas.getBoundingClientRect(),p=[(e.clientX-b.left)*canvas.width/b.width,(e.clientY-b.top)*canvas.height/b.height,e.pointerType==='pen'&&e.pressure>0?Math.min(1,e.pressure):.5];
 const pts=current.pts;stroke(pts[pts.length-1],p,current.ink,current.w);pts.push(p)
}
canvas.onpointerdown=e=>{if(current||e.button!==0)return;canvas.setPointerCapture(e.pointerId);current={ptr:e.pointerId,ink:pen.value,w:+w.value,pts:[]};strokes.push(current);sample(e);buttons();announce('')};
canvas.onpointermove=e=>{if(!current||current.ptr!==e.pointerId)return;const list=e.getCoalescedEvents?.()||[];(list.length?list:[e]).forEach(sample)};
canvas.onpointercancel=canvas.onlostpointercapture=canvas.onpointerup=e=>{if(current?.ptr===e.pointerId)current=null};buttons();
