const panel=row(root,'panel column xx-sound');
const top=row(panel,'line'),heading=row(top,'column');
el('div','label','声音设置',heading);
const level=el('output','',null,heading);level.id='xx-volume-value';
const power=button(top,'',()=>{slider.disabled=!slider.disabled;update();announce(slider.disabled?'已关闭。再次打开将恢复原音量。':'已恢复 '+slider.value+'%。')},'xx-power','启用音量调节');
power.setAttribute('role','switch');power.setAttribute('aria-controls','xx-volume');
const scale=row(panel,'xx-meter');
scale.setAttribute('aria-hidden','true');
for(let i=0;i<36;i++){
 const stick=el('i','',null,scale);
 stick.style.height=22+Math.round(64*Math.abs(Math.sin(i*.36)*Math.cos(i*.085)) + 10*Math.sin(i*1.4))+'%';
}
const slider=field(panel,'音量','range','65');slider.id='xx-volume';slider.min=0;slider.max=100;slider.step=1;
const foot=row(panel,'line');el('span','label','0',foot);const hint=el('span','quiet','',foot);el('span','label','100',foot);
function update(){
 const on=!slider.disabled;
 power.setAttribute('aria-checked',String(on));
 slider.setAttribute('aria-valuetext',slider.value+'%');
 level.textContent=on?slider.value+'%':'已关闭';
 hint.textContent=on?'拖动滑杆或使用方向键':'已保留 '+slider.value+'%';
 Array.from(scale.children).forEach((s,i)=>s.classList.toggle('lit',on&&i<Math.round(36*slider.value/100)));
}
slider.oninput=update;update();
