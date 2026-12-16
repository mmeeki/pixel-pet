s=open('PIXEL-PETT-v1.8.html').read()
s=s.replace('</head>','''<style>
#guide{order:-12;margin:10px 0;padding:12px 13px;background:#224e47;color:#fff8de;border:2px solid #332932;border-radius:15px;box-shadow:0 3px #392f39;font:14px/1.5 system-ui}
#guide small{display:block;color:#bde6cd;letter-spacing:1px;font-size:12px}
#guide strong{display:block;margin:4px 0 9px}
#guide footer{display:flex;gap:7px}
#guide button{flex:1;border:0;border-radius:9px;background:#ffda86;color:#422d25;padding:10px 4px;font:bold 14px system-ui;cursor:pointer;min-height:42px}
#guide button+button{background:#39675e;color:white}
#guide button:active{transform:translateY(2px)}
#app:has(.away) #guide,#app:has(.away) #garden,#app:has(.away) #loom{display:none}
#app:has(.away) #trip{order:-11}
#app .right.composing #ink{order:-10;margin-top:5px}
#app .right.composing #guide{display:none}
#guide[hidden]{display:none}
</style></head>''').replace('<section id="ink">','<section id="guide" aria-live="polite"></section><section id="ink">')
s=s.replace("done?30:book.length?600:25","book.length?30:25").replace("done?'30 秒':book.length?'10 分钟':'25 秒'","book.length?'30 秒':'25 秒'").replace('之后每天首趟 10 分钟，同日再游 30 秒','之后每趟 30 秒').replace("date:new Date(f.start).toLocaleDateString('sv-SE')","date:today()")
s=s.replace("trialCount('sketch');","trialCount('sketch');root.parentElement.classList.remove('composing');window.dispatchEvent(new Event('artchange'));").replace("trialCount('inkReturn');","trialCount('inkReturn');window.dispatchEvent(new Event('artchange'));")
s=s.replace(' function finish(a){',''' root.compose=()=>{page=null;display();root.parentElement.classList.add('composing');
 const quit=button('先回小屋',()=>{root.parentElement.classList.remove('composing');page=find(data.frame);display()});buttons.append(quit)};
 root.revisit=id=>{page=find(id);display()};
 root.latest=()=>data.pages.at(-1);
 function finish(a){''')
s=s.replace('  function showTrip(){','''  function guide(){
    const box=$('#guide'),ink=$('#ink'),last=book.at(-1),p=ink.latest?.(),f=flying();
    box.hidden=!!f;if(f)return;
    const recent=last?.date===today(),next=chosen??(((last?.step??-1)+1)%7);
    const place=route[next][0],item=last&&route[last.step][3+last.path*3];
    const focus=e=>e.scrollIntoView({block:'center'});
    const go=()=>{chosen=next;showTrip();trip.querySelector('.paths button')?.click();if(flying())focus($('#petStage'))};
    const draw=()=>{ink.compose();focus(ink)};
    const look=()=>{ink.revisit(p.id);focus(ink)};
    const pick=()=>{const d=trip.querySelector('details');d.open=true;focus(d)};
    const title=document.createElement('small'),line=document.createElement('strong'),row=document.createElement('footer');
    box.replaceChildren(title,line,row);
    function panel(label,words,...actions){
      title.textContent=label+'  ·  '+flowers().size+'/7 朵花';
      line.textContent=words;
      for(const [name,fn] of actions){let b=document.createElement('button');b.textContent=name;b.onclick=fn;row.append(b)}
    }
    const start=['去'+place+' · '+(book.length?30:25)+'秒',go];
    if(chosen!=null||!last)return panel('一起出门',flowers().has(next)?'这次换条路，看看它会带回什么。':'路上点一下金色星星，回来种在窗台上。',start,['换个地方',pick]);
    if(!recent){
      const bird=p?.phase&&p.at>=last.start;
      return panel('上次的回信',route[last.step][4+last.path*3],start,bird?['看蓝鸟的新变化',look]:['换个地方',pick])
    }
    if(!p||p.at<last.start||p.place!==last.step)return panel('从'+route[last.step][0]+'回来了','带回了「'+item+'」。画一笔，让'+state.name+'接着画吧。',['一起画',draw],flowers().has(last.step)?['看看窗台',()=>focus($('#garden'))]:['补找花种',seedBook]);
    panel(['画已挂到窗边','蓝鸟来做客','窗外有了鸟巢','小鸟学会飞了'][p.phase],['一分钟后，画里会来一位小客人。','去看看蓝鸟在画里做了什么。','回到画里，听听鸟巢里的动静。','翻翻画册，看看你们一起走过的路。'][p.phase],p.phase?['去看画',look]:['玩一局抛接',()=>{focus($('#petStage'));$('#stagePlayBtn').click()}],start)
  }
  window.addEventListener('artchange',guide);
  function showTrip(){''')
s=s.replace('garden(f);PetScore','$(".right").classList.remove("composing");garden(f);guide();PetScore').replace('garden(flying());if(fromAlbum)','garden(flying());guide();if(fromAlbum)').replace("logEvent('进入数字家园');","guide();logEvent('进入数字家园');")
s=s.replace('Math.max(1,Math.floor((Date.now()-now.start)/1000))','Math.max(1,Math.floor((Date.now()-now.start)/1000))')
open('PIXEL-PETT-v1.9.html','w').write(s)
