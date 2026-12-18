const p=row(root,'panel column'),bar=row(p,'line'),choose=field(bar,'选择图片','file');choose.accept='image/png,image/jpeg,image/webp';
const save=button(bar,'下载裁切结果',()=>canvas.toBlob(blob=>download(blob,'裁切结果.png'),'image/png'),'primary');
const board=row(p,'cropbox'),canvas=el('canvas','imagecrop drag',null,board),g=canvas.getContext('2d');
canvas.width=canvas.height=960;canvas.tabIndex=0;canvas.setAttribute('aria-label','裁切预览，可用方向键移动');
const ops=row(p,'line'),zbox=row(ops);el('span','label','缩放',zbox);const zoom=field(zbox,'缩放','range',100);zoom.min=100;zoom.max=360;
const factor=el('span','tag','100%',zbox);
button(ops,'复位',()=>{x=y=0;zoom.value=100;draw()});
el('div','quiet','选取本机图片，拖动确定位置。导出 960 × 960 像素的正方形 PNG。',p);
let image=null,x=0,y=0,next=0;
function draw(dx=0,dy=0,commit=true){
 factor.textContent=zoom.value+'%';save.disabled=!image;zoom.disabled=!image;g.clearRect(0,0,960,960);
 if(!image){g.fillStyle='#315c88';g.font='40px sans-serif';g.textAlign='center';g.fillText('请先选择图片',480,480);return}
 const ratio=Math.max(960/image.width,960/image.height)*Number(zoom.value)/100,w=image.width*ratio,h=image.height*ratio;
 const bound=(c,m)=>Math.min(m,Math.max(-m,c));
 const xx=bound(x+dx,(w-960)/2),yy=bound(y+dy,(h-960)/2);
 if(commit){x=xx;y=yy}g.drawImage(image,(960-w)/2+xx,(960-h)/2+yy,w,h)
}
choose.onchange=()=>{
 const id=++next,f=choose.files[0];if(!f)return;
 if(!['image/png','image/jpeg','image/webp'].includes(f.type)||f.size>20*1024*1024){choose.value='';return announce('请选不超过 20 MB 的 PNG、JPEG 或 WebP。',true)}
 const im=new Image(),url=URL.createObjectURL(f);
 im.onload=()=>{URL.revokeObjectURL(url);if(id!==next)return;image=im;x=y=0;zoom.value=100;draw();announce('本地图片已加载。')};
 im.onerror=()=>{URL.revokeObjectURL(url);if(id===next)announce('无法读取这张图片。',true)};im.src=url
};
zoom.oninput=()=>draw();const scale=()=>960/canvas.getBoundingClientRect().width;
drawDrag(canvas,(dx,dy)=>draw(dx*scale(),dy*scale()),(dx,dy)=>draw(dx*scale(),dy*scale(),false));
canvas.onkeydown=e=>{if(!/^Arrow/.test(e.key))return;e.preventDefault();draw(e.key==='ArrowLeft'?-12:e.key==='ArrowRight'?12:0,e.key==='ArrowUp'?-12:e.key==='ArrowDown'?12:0)};
draw();
