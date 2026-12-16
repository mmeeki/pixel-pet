import json
s=open('PIXEL-PETT-v1.7.html').read().replace('蓝鸟来信 1.7','蓝鸟邮局 1.8')
template=json.dumps(open('card').read(),ensure_ascii=False).replace('</script>',r'<\/script>')
s=s.replace("    buttons.append(button('存成图片',print));","""    buttons.append(button('存成图片',print));
    buttons.append(button('寄互动明信片',()=>{
      const c=newCanvas(),frames=[];
      for(let i=0;i<40;i++){paint(c,page,i*Math.PI/20/[.82,.51,1.28][page.voice],true);frames.push(c.toDataURL())}
      const html=TEMPLATE.replaceAll('TITLE',names[page.kind]).replace('FRAMES',JSON.stringify(frames));
      let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([html],{type:'text/html;charset=utf-8'}));a.download='Bluebird.html';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),30000);
      tip.textContent='把 Bluebird.html 发给朋友，用浏览器打开就能接画。只包含这幅画的动画和接画工具。'
    }));""".replace('TEMPLATE',template))
open('PIXEL-PETT-v1.8.html','w').write(s)
