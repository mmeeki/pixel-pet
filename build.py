s=open('PIXEL-PETT-v1.6.html').read().replace('一人一笔 1.6','蓝鸟来信 1.7').replace('</head>','''<style>
#ink .bird{background:#e0efe4;border:1px solid #a0b9a2;border-radius:10px;padding:10px;color:#274744;margin:7px 0}
.bird div{margin:4px 0}.bird footer:not(:empty){margin-top:8px}
#ink .bird button{min-height:40px;min-width:52px;background:#fffbee;color:#274744;border-color:#557268}
#ink .bird button:first-child{background:#ffe093}
#ink .bird button.on{background:#17716a;color:white;opacity:1;transform:translateY(-3px)}
</style></head>''').replace(" function display(pair=false){",open('story').read()+" function display(pair=false){").replace("  paint(view,page,clock())\n }","  invite();paint(view,page,clock())\n }").replace("'inkPrint','inkPlay']","'inkPrint','inkPlay','birdGift','bird1','bird2','bird3']").replace('保存画作,再走一遍','保存画作,再走一遍,留礼物,首次合唱,筑巢合唱,离巢合唱').replace('1.6-trial','1.7-trial')
s=s.replace('    if(phase>=2){oval','    if(phase>=2){oval').replace('   if(phase&&!duo){','''   if(p.gift){
    for(let j=0;j<1+(p.sung||0);j++){
     let [xx,yy]=at(.16+j*.19);xx=clamp(xx,7,172);yy=clamp(yy+9,16,81);
     if(p.gift===1){let h=yy-6+sin(t*2+j)*2;oval('#fa8c4966',xx,h,6,6);oval('#df6841',xx,h,4,4);star(xx,h,'#ffff9a',3);B('#773544',xx-1,h-5,3,2)}
     else{B('#26644f',xx,yy-7,1,8);oval('#68b54f',xx+2,yy-2,2,1);for(let l=0;l<5;l++)oval('#ff83aa',xx+3*cos(l*1.257+t*.4),yy-8+3*sin(l*1.257+t*.4),2,2);oval('#fff39c',xx,yy-8,2,2)}
    }
   }
   if(phase&&!duo){''').replace('num(p.phase,3)&&','num(p.phase,3)&&(p.gift===undefined||[1,2].includes(p.gift))&&(p.sung===undefined||[1,2,3].includes(p.sung))&&')
open('PIXEL-PETT-v1.7.html','w').write(s)
