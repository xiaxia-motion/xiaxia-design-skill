let data=[['S-1086','橡木书立',12900,'已付款','周五发货'],['S-1085','月光壁灯',32650,'已付款',''],['S-1084','玻璃花器',6900,'待付款',''],['S-1083','帆布收纳篮',8800,'已退款','原路退回'],['S-1082','植物挂画',12990,'已付款',''],['S-1081','棉麻地垫',17900,'已付款','自提']].map(([id,sku,cents,state,memo])=>({id,sku,cents,state,memo}));
const checked=new Set();
const money=v=>'¥'+(v/100).toFixed(2);
let up=0,editing=null;
const metrics=row(root,'metrics'),totals=['当前结果','已选择','待确认退款'].map(n=>{const t=row(metrics,'tile');el('div','label',n,t);return el('div','value',null,t)});
const panel=row(root,'panel column'),tools=row(panel,'line'),left=row(tools),find=field(left,'商品或订单号','search'),state=sel(left,'付款状态',['全部状态','已付款','待付款','已退款']);
const controls=row(tools);
button(controls,'导出 CSV',exportCsv);
const refund=button(controls,'批量退款（演示）',()=>{if(!checked.size)return;detail.textContent='仅在本页模拟退款，已选 '+checked.size+' 笔，金额 '+money(sum())+'。不会向任何支付平台发起请求。';modal.showModal()},'primary');
const wrap=row(panel,'wide');wrap.tabIndex=0;wrap.setAttribute('aria-label','订单表，可横向滚动');const table=el('table','',null,wrap),thead=el('thead','',null,table),theadrow=el('tr','',null,thead);
const th=el('th','pin','',theadrow),all=field(th,'全选当前可退款订单','checkbox');th.append(' 订单号');
el('th','','商品',theadrow);const sorting=button(el('th','','',theadrow),'金额 ↕',()=>{up=up===1?-1:1;paint()},'ghost sm');
for(const n of ['状态','备注','操作'])el('th','',n,theadrow);
const body=el('tbody','',null,table);el('div','quiet','金额按分计算。筛选时清空选择，仅已付款可操作。可在表格内横向滚动。',panel);
const modal=el('dialog','',null,root);modal.setAttribute('aria-label','本地退款确认');el('h2','','确认本地演示',modal);const detail=el('p','',null,modal),foot=row(modal);
button(foot,'取消',()=>modal.close());button(foot,'确认模拟退款',()=>{
 const amount=sum(),count=checked.size;
 if(!count||data.some(x=>checked.has(x.id)&&x.state!=='已付款')){modal.close();return announce('订单状态已变更，请重新选择。',true)}
 data.forEach(x=>{if(checked.has(x.id))x.state='已退款'});checked.clear();modal.close();paint();announce('本地演示已完成，'+count+' 笔，共 '+money(amount)+'，没有实际扣款。')
},'primary');
function query(){return data.filter(x=>(x.id+x.sku).toLowerCase().includes(find.value.trim().toLowerCase())&&(state.value==='全部状态'||x.state===state.value)).sort((x,y)=>(x.cents-y.cents)*up)}
function sum(){return data.reduce((s,x)=>s+(checked.has(x.id)?x.cents:0),0)}
function filtered(){checked.clear();editing=null;paint()}
find.oninput=filtered;state.onchange=filtered;
all.onchange=()=>{checked.clear();if(all.checked)query().filter(x=>x.state==='已付款').forEach(x=>checked.add(x.id));paint()};
function paint(){
 body.replaceChildren();const list=query(),n=list.filter(x=>x.state==='已付款').length;
 totals[0].textContent=list.length+' 笔';totals[1].textContent=checked.size+' 笔';totals[2].textContent=money(sum());
 sorting.textContent='金额 '+(up===1?'↑':up===-1?'↓':'↕');all.disabled=!n;all.checked=!!n&&n===checked.size;all.indeterminate=checked.size>0&&n>checked.size;refund.disabled=!checked.size;
 for(const item of list){
  const tr=el('tr','',null,body);tr.setAttribute('aria-selected',String(checked.has(item.id)));
  const num=el('td','pin',null,tr);const tick=field(num,'选择 '+item.id,'checkbox');num.append(' '+item.id);tick.disabled=item.state!=='已付款';tick.checked=checked.has(item.id);
  tick.onchange=()=>{tick.checked?checked.add(item.id):checked.delete(item.id);paint();body.querySelector('[aria-label="选择 '+item.id+'"]').focus({preventScroll:true})};
  el('td','',item.sku,tr);el('td','',money(item.cents),tr);el('span',item.state==='已付款'?'tag success':'tag',item.state,el('td','',null,tr));
  const note=el('td','',null,tr),op=el('td','',null,tr);
  if(editing===item.id){
    const i=field(note,'订单备注','text',item.memo);i.maxLength=42;i.style.width='155px';
    const save=()=>{item.memo=i.value.trim();editing=null;paint();announce('备注已在本页更新。')};
    button(op,'保存',save,'primary');button(op,'取消',()=>{editing=null;paint()},'ghost');
    i.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing)save();else if(e.key==='Escape'){editing=null;paint()}};
    i.focus()
  }else{note.textContent=item.memo||'—';button(op,'编辑备注',()=>{editing=item.id;paint()},'sm')}
 }
 if(!list.length){const cell=el('td','empty','没有匹配订单',el('tr','',null,body));cell.colSpan=6}
}
function exportCsv(){
 const rows=[['订单号','商品','金额','状态','备注'],...query().map(x=>[x.id,x.sku,(x.cents/100).toFixed(2),x.state,x.memo])];
 const quote=t=>'"'+(/^[\s]*[=+\-@\t\r]/.test(t)?"'":'')+String(t).replaceAll('"','""')+'"';
 const text=rows.map(row=>row.map(quote).join(',')).join('\r\n');
 download(new Blob(['\uFEFF'+text],{type:'text/csv;charset=utf-8'}),'本地订单.csv');announce('已导出当前筛选的 '+(rows.length-1)+' 笔订单。')
}
paint();
