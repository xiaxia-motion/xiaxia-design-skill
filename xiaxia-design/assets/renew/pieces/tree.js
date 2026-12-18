const groups=[{key:'客厅',rows:[['L-011','橡木茶几',20,true],['L-012','藤编沙发',4,false],['L-013','落地台灯',26,true]]},{key:'餐厅',rows:[['D-003','云纹餐盘',90,true],['D-004','胡桃餐椅',33,true],['D-005','格纹桌布',18,false]]},{key:'书房',rows:[['S-007','月光壁灯',32,true],['S-008','轻木书架',9,true]]}];
const selected=new Set(),collapsed=new Set(),all=groups.flatMap(g=>g.rows),past=undoable(()=>all.map(v=>v[2]),values=>{all.forEach((x,i)=>x[2]=values[i]);paint()});
const panel=row(root,'panel column'),top=row(panel,'line'),heading=el('h2','','库存目录',top),find=field(top,'搜索品类、商品或编号','search');
const toolbar=row(panel,'bar'),approve=el('span','tag','',toolbar),mode=sel(toolbar,'批改方式',['设置为','增加','减少']),amount=field(toolbar,'库存数量','number',5);
amount.min=0;amount.max=99999;amount.step=1;
const go=button(toolbar,'批量修改',apply,'primary');button(toolbar,'撤销',()=>past.undo());
const table=el('table','',null,row(panel,'wide')),tr=el('tr','',null,el('thead','',null,table)),head=el('th','pin',null,tr);
const check=field(head,'全选可编辑商品','checkbox');head.append(' 名称');
for(const name of ['编号','库存','权限'])el('th','',name,tr);
const body=el('tbody','',null,table);
el('span','quiet','示例中只允许改动可编辑项。折叠或筛选后清除隐藏的选择。正式应用仍按服务端权限校验。',panel);
function filtered(g){const q=find.value.trim().toLowerCase();return g.rows.filter(x=>(x[0]+x[1]+g.key).toLowerCase().includes(q))}
function visible(){return groups.filter(g=>!collapsed.has(g.key)).flatMap(filtered).filter(x=>x[3])}
check.onchange=()=>{selected.clear();if(check.checked)visible().forEach(x=>selected.add(x[0]));paint()};
find.oninput=()=>{selected.clear();collapsed.clear();paint()};
function apply(){
 const targets=visible().filter(x=>selected.has(x[0])&&x[3]);const num=Number(amount.value);
 if(!amount.value||!Number.isInteger(num)||num<0||num>99999||!targets.length)return announce('请选择可编辑项并输入 0 到 99999 的整数。',true);
 const delta=x=>mode.value==='设置为'?num:x[2]+(mode.value==='增加'?num:-num);
 if(targets.some(x=>delta(x)<0||delta(x)>99999))return announce('库存越界，没有执行这批修改。',true);
 past.push();targets.forEach(x=>x[2]=delta(x));selected.clear();paint();announce('已更新 '+targets.length+' 项库存。')
}
function paint(){
 body.replaceChildren();const count=visible().length;check.disabled=!count;check.checked=count>0&&count===selected.size;check.indeterminate=selected.size>0&&selected.size<count;
 go.disabled=!selected.size;approve.textContent='已选 '+selected.size+' 项';heading.textContent='库存目录 · '+all.reduce((s,x)=>s+x[2],0)+' 件';
 for(const g of groups){
  const items=filtered(g);if(!items.length)continue;
  const parent=el('tr','',null,body),cell=el('td','pin',null,parent);
  const btn=button(cell,(collapsed.has(g.key)?'▸ ':'▾ ')+g.key+' · '+items.length,()=>{if(collapsed.has(g.key))collapsed.delete(g.key);else{collapsed.add(g.key);items.forEach(x=>selected.delete(x[0]))}paint()},'ghost');btn.setAttribute('aria-expanded',String(!collapsed.has(g.key)));
  el('td','quiet','小计',parent);el('td','',items.reduce((s,x)=>s+x[2],0),parent);el('td','','',parent);
  if(collapsed.has(g.key))continue;
  for(const x of items){
   const r=el('tr','',null,body);r.dataset.stock=x[0];r.setAttribute('aria-selected',String(selected.has(x[0])));
   const box=el('td','pin',null,r);box.style.paddingLeft='24px';const tick=field(box,'选择 '+x[1],'checkbox');tick.checked=selected.has(x[0]);tick.disabled=!x[3];box.append(' '+x[1]);tick.onchange=()=>{if(!x[3])return;tick.checked?selected.add(x[0]):selected.delete(x[0]);paint();body.querySelector('[data-stock="'+x[0]+'"] input').focus({preventScroll:true})};
   el('td','quiet',x[0],r);el('td','stock',x[2],r);el('td',x[3]?'success':'quiet',x[3]?'可编辑':'只读',r)
  }
 }
 if(!body.children.length)el('td','empty','暂无匹配商品',el('tr','',null,body)).colSpan=4
}
paint();
