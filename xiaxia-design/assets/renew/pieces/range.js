const today=new Date();today.setHours(12,0,0,0);
let first=new Date(today.getFullYear(),today.getMonth(),1,12),a=null,b=null;
const key=d=>[d.getFullYear(),('0'+(d.getMonth()+1)).slice(-2),('0'+d.getDate()).slice(-2)].join('-');
const dayId=d=>Math.floor(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/86400000);
const {days=0,noPast=false,noFuture=false}=api.options;
const allowed=d=>(!noPast||+d>=+today)&&(!noFuture||+d<=+today);
const valid=d=>allowed(d)&&(!a||b||!days||Math.abs(dayId(d)-dayId(a))<days);
const panel=row(root,'panel column'),bar=row(panel,'line'),title=el('h2','',null,bar),actions=row(bar);
button(actions,'上个月',()=>move(-1),'sm');button(actions,'下个月',()=>move(1),'sm');
if(noPast||noFuture||days)el('div','quiet',[noPast?'不可选过去的日期':'',noFuture?'不可选未来日期':'',days?'最多 '+days+' 天（含首尾）':''].filter(Boolean).join(' · '),panel);
const picker=row(panel,'xx-range');
const foot=row(panel,'line'),quick=row(foot);
for(const len of [7,14,30]){
 if((days&&days<len)||(noPast&&noFuture))continue;
 button(quick,(noPast?'从今天起 ':'近 ')+len+' 天',()=>{b=new Date(today);a=new Date(today);if(noPast)b.setDate(today.getDate()+len-1);else a.setDate(today.getDate()-len+1);first=new Date(a.getFullYear(),a.getMonth(),1,12);paint()},'sm')
}
button(foot,'清空',()=>{a=b=null;paint()},'ghost');
function move(n){first=new Date(first.getFullYear(),first.getMonth()+n,1,12);paint()}
function pick(d){
 if(!valid(d))return announce("此日期超出可选范围。",true);
 if(!a||b){a=d;b=null}
 else if(d<a){b=a;a=d}else b=d;
 paint();picker.querySelector('[data-date="'+key(d)+'"]')?.focus({preventScroll:true})
}
function paint(){
 title.textContent=a?key(a)+' — '+(b?key(b):'选择结束日期'):'选择起止日期';
 announce(b?'共 '+(dayId(b)-dayId(a)+1)+' 天，包含起止两日。':'');
 picker.replaceChildren();
 for(const jump of [0,1]){
  const month=new Date(first.getFullYear(),first.getMonth()+jump,1,12);
  const pane=row(picker,'calendar');el('h3','',month.getFullYear()+' 年 '+(month.getMonth()+1)+' 月',pane);
  const cell=row(pane,'dates');[...'一二三四五六日'].forEach(s=>el('span','label',s,cell));
  const blanks=(month.getDay()+6)%7;
  for(let i=0;i<blanks;i++)el('span','',null,cell);
  for(let n=1;n<=new Date(month.getFullYear(),month.getMonth()+1,0).getDate();n++){
   const d=new Date(month.getFullYear(),month.getMonth(),n,12);
   const on=a&&key(a)===key(d)||b&&key(b)===key(d),inside=a&&b&&a<d&&b>d;
   const btn=button(cell,n,()=>pick(d),inside?'inside':'',key(d));
   btn.disabled=!valid(d);btn.dataset.date=key(d);btn.setAttribute('aria-pressed',String(Boolean(on)));if(key(today)===key(d))btn.setAttribute('aria-current','date');
   btn.onkeydown=e=>{const n={ArrowLeft:-1,ArrowRight:1,ArrowUp:-7,ArrowDown:7}[e.key];if(!n)return;e.preventDefault();const next=new Date(d);next.setDate(d.getDate()+n);if(!picker.querySelector('[data-date="'+key(next)+'"]'))move(Math.sign(n));picker.querySelector('[data-date="'+key(next)+'"]')?.focus()}
  }
 }
}
paint();
