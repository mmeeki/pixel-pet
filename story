 let roundId=0;
 function invite(){
  const p=page, token=++roundId;
  const unread=data.pages.slice().reverse().find(q=>q!==p&&q.gift&&q.phase>(q.sung||0));
  if(unread)head.append(button('● 第 '+unread.id+' 幅有回音',()=>{page=unread;display()}));
  if(!p||meeting)return;
  const box=document.createElement('section');box.className='bird';view.after(box);
  let label=document.createElement('strong'),line=document.createElement('div'),row=document.createElement('footer');
  box.append(label,line,row);line.setAttribute('aria-live','polite');
  const gifts=['','星灯','花枝'],s=p.sung||0;
  label.textContent='蓝鸟来信  ·  '+s+' / 3';
  if(!p.gift){
   line.textContent='给蓝鸟留件礼物吧。它会记住你选的那一件。';
   for(let i=1;i<3;i++)row.append(button(i===1?'点一盏星灯':'种一枝花',()=>{
    p.gift=i;save();frame();display();trialCount('birdGift');play()
   }));
   return
  }
  let light=p.gift===1;
  const tales=light?['它顺着你点的星灯飞来了。','它把灯芯织进巢里，夜里也能找到家。','小鸟提着三盏灯，照亮了你画的路。']:['它从花枝上衔走了一片花瓣。','它用你的花瓣给鸟巢铺了张软床。','小鸟把花籽撒在了你画的路上。'];
  const next=['画好约一分钟后，听听窗外。','画满一天，回来看看它在哪儿安家。','画满七天，来听小鸟的第一首歌。','故事收齐了。试试和从前的它合影吧。'];
  label.textContent+='　'+gifts[p.gift];
  tip.textContent=tip.textContent.split('。')[0]+'。';
  if(p.phase<=s){
   line.textContent=(s?tales[s-1]:'礼物放在画里啦。')+next[s];
   if(!s)row.append(button('先玩 15 秒抛接',()=>{if(away())return;document.getElementById('petStage').scrollIntoView({block:'center'});document.getElementById('stagePlayBtn').click()}));
   return
  }
  const seq=Array.from({length:s+3},(_,j)=>(p.kind+p.gift+p.id+j+(j>1?s+1:0))%3);
  const notes=['啾','咕','叮'];
  let pos=0,busy=false;
  line.textContent=(s?tales[s-1]+' ':'')+['蓝鸟在敲窗。','巢里传来了新声音。','小鸟想和你合唱。'][s];
  const keys=notes.map((n,i)=>button(n,()=>{
    if(busy||token!==roundId)return;
    window.PixelSFX.knock(i,true);
    if(seq[pos]!==i){line.textContent='再试这个音「'+notes[seq[pos]]+'」 · '+seq.map(j=>notes[j]).join('  ');return}
    pos++;line.textContent=seq.map((j,k)=>k<pos?'✓':notes[j]).join('   ');
    if(pos===seq.length){
     busy=true;p.sung=s+1;save();frame();trialCount('bird'+p.sung);
     echo.remember(light?1:0,p.name+'和你一起唱完了第'+p.sung+'段。'+tales[s]);
     display();play();say(tales[s],4500)
    }
  }));
  function sing(){
   if(busy)return;busy=true;pos=0;row.replaceChildren(...keys);
   keys.forEach(b=>b.disabled=true);line.textContent='听一听，跟着亮起的音唱。';
   seq.forEach((n,j)=>setTimeout(()=>{
    if(token!==roundId)return;
    keys[n].classList.add('on');window.PixelSFX.knock(n,true);setTimeout(()=>keys[n].classList.remove('on'),330)
   },j*540));
   setTimeout(()=>{if(token!==roundId)return;busy=false;keys.forEach(b=>b.disabled=false);line.textContent='轮到你啦　'+seq.map(j=>notes[j]).join('  ');row.append(button('再听',sing))},540*seq.length)
  }
  row.append(button('听第 '+(s+1)+' 段，跟它唱',sing))
 }
