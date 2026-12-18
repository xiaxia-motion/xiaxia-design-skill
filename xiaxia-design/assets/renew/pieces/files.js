let items=[],uid=1;
const panel=row(root,'panel column'),top=row(panel,'line'),heading=el('h2','',null,top);
button(top,'清空',()=>{items.forEach(x=>URL.revokeObjectURL(x.url));items=[];paint();announce('文件已从本页移除。')},'ghost');
const zone=button(panel,'＋　选择图片、PDF 或文本文件',()=>pick.click(),'droparea');
const pick=field(panel,'选择本机文件','file');pick.multiple=true;pick.accept='image/png,image/jpeg,image/webp,application/pdf,text/plain';pick.hidden=true;
el('div','quiet','也可将文件拖到虚线内。上限 12 项，每项最多 10 MB。仅本地预览，未连接上传服务。',panel);
const list=row(panel,'column');
function take(files){
 const failures=[];
 for(const f of files){
  if(items.length>=12){failures.push('超过 12 项');break}
  if(!['image/png','image/jpeg','image/webp','application/pdf','text/plain'].includes(f.type)){failures.push('格式不支持');continue}
  if(!f.size||f.size>10*1024*1024){failures.push('文件为空或过大');continue}
  if(items.some(x=>x.file.name===f.name&&x.file.size===f.size&&x.file.lastModified===f.lastModified)){failures.push('已跳过重复文件');continue}
  items.push({id:uid++,file:f,url:URL.createObjectURL(f)})
 }
 pick.value='';paint();announce([...new Set(failures)].join('、')||'文件仅保存在本次页面内。',!!failures.length)
}
pick.onchange=()=>take(pick.files);
zone.ondragover=e=>{e.preventDefault();zone.classList.add('over')};zone.ondragleave=()=>zone.classList.remove('over');
zone.ondrop=e=>{e.preventDefault();zone.classList.remove('over');take(e.dataTransfer.files)};
function paint(){
 list.replaceChildren();heading.textContent='本地文件 · '+items.length+' / 12';
 for(const x of items){
  const box=row(list,'fileline'),s=x.file;
  if(s.type.startsWith('image/')){const img=el('img','thumb',null,box);img.src=x.url;img.alt='本地缩略图';img.onerror=()=>{img.replaceWith(document.createTextNode('无法预览'))}}
  else el('span','tag',s.type==='text/plain'?'TXT':'PDF',box);
  const meta=row(box,'meta');el('b','',s.name,meta);el('small','',(s.size/1024).toFixed(1)+' KB',meta);
  if(s.type==='text/plain')s.slice(0,300).text().then(s=>el('p','quiet',s.slice(0,64),meta));
  button(box,'移除',()=>{URL.revokeObjectURL(x.url);items=items.filter(y=>y!==x);paint();announce('已从本页移除。')},'sm')
 }
 if(!items.length)empty(list,'等待选择文件')
}
paint();
