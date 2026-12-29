'use strict';
(()=>{
  const $=id=>document.getElementById(id);
  const utf8=new TextEncoder();
  const prefix='DQIV1\0';
  const codes=['XY','SL','NW','AL','SZ','CM','MK'];
  const invite=/^https:\/\/cochranek\.github\.io\/drop-universe\/\?v=2#invite\/[a-f0-9]{32}$/;
  const types={png:'image/png',gif:'image/gif',zip:'application/zip'};
  const intro=$('feedback').textContent;
  const idle=5*60*1000, away=30000;
  let current=null,deadline,hiddenAt=0,timer;
  let active=0,kind='png',viewNumber=0,viewURL=null,swipe=null;
  const objects=new Set();

  function tell(id,text,error=false){
    $(id).textContent=text;
    $(id).classList.toggle('error',error);
  }
  function object(blob){
    const url=URL.createObjectURL(blob);
    objects.add(url);
    return url;
  }
  function discard(url){
    if(objects.delete(url))URL.revokeObjectURL(url);
  }
  function stillOpen(session){
    return session===current && !session.controller.signal.aborted;
  }

  // The GitHub draft is opened by the owner in a separate tab. Neither the
  // invitation URLs nor the management code are sent in HTTP requests.
  async function unseal(session,file,size){
    const catalog=file==='index.bin';
    const generation=catalog?'catalog':session.book.batch;
    const response=await fetch('./store/'+file,{
      signal:session.controller.signal,mode:'same-origin',redirect:'error',
      credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store'
    });
    if(!response.ok)throw new Error('unavailable');
    const bytes=new Uint8Array(await response.arrayBuffer());
    if(!stillOpen(session))throw new Error('locked');
    if(bytes.length<34||(catalog?bytes.length>65536:bytes.length!==size+34)||
       new TextDecoder().decode(bytes.subarray(0,6))!==prefix)throw new Error('format');
    const data=await crypto.subtle.decrypt({
      name:'AES-GCM',iv:bytes.subarray(6,18),
      additionalData:utf8.encode(prefix+generation+'/'+file)
    },session.key,bytes.subarray(18));
    if(!stillOpen(session))throw new Error('locked');
    return new Uint8Array(data);
  }
  function readBook(data){
    const book=JSON.parse(new TextDecoder().decode(data));
    const validSize=n=>Number.isInteger(n)&&n>0&&n<12000000;
    if(book.version!==1||!/^[a-f0-9]{24}$/.test(book.batch)||!validSize(book.ownerSize)||
       !Array.isArray(book.cards)||book.cards.length!==codes.length||
       !book.cards.every((card,i)=>card.slot==='0'+(i+1)&&card.code===codes[i]&&
         /^[\p{L}\p{N}·_-]{1,5}$/u.test(card.name)&&invite.test(card.url)&&
         validSize(card.sizes.png)&&validSize(card.sizes.gif)))throw new Error('catalog');
    return book;
  }
  function clearPreview(){
    ++viewNumber;
    $('preview').hidden=true;
    $('preview').removeAttribute('src');
    $('preview').alt='';
    discard(viewURL);viewURL=null;
    $('retry').hidden=true;
    $('loading').textContent='';
  }
  function manualOff(){
    $('manual').hidden=true;
    $('manual').value='';
  }
  function lock(message){
    const old=current;
    current=null;
    old?.controller.abort();
    clearTimeout(timer);
    if($('confirm').open)$('confirm').close();
    $('ready').onclick=null;
    $('secret').value='';
    $('enter').disabled=false;
    $('secret').disabled=false;
    $('desk').hidden=$('exit').hidden=true;
    $('home').hidden=$('gate').hidden=$('location').hidden=false;
    document.body.classList.remove('unlocked');
    $('pilots').replaceChildren();
    $('person').textContent=$('call').textContent=$('count').textContent='';
    $('all').disabled=$('owner').disabled=$('png').disabled=$('gif').disabled=false;
    active=0;kind='png';swipe=null;
    manualOff();
    clearPreview();
    for(const url of objects)discard(url);
    tell('feedback',message||intro);
    tell('status','');
  }
  function timers(activity=false){
    if(!current)return;
    const now=Date.now();
    const end=hiddenAt?Math.min(deadline,hiddenAt+away):deadline;
    if(now>=end){lock('已自动锁定。重新粘贴管理码即可打开。');return}
    if(activity&&!document.hidden)deadline=now+idle;
    clearTimeout(timer);
    timer=setTimeout(timers,hiddenAt?end-now:deadline-now);
  }
  for(const action of ['pointerdown','keydown','wheel','touchstart']){
    document.addEventListener(action,()=>timers(true),{passive:true,capture:true});
  }
  document.addEventListener('visibilitychange',()=>{
    timers();
    hiddenAt=document.hidden?Date.now():0;
    if(document.hidden)$('secret').value='';
    timers();
  });
  window.addEventListener('pagehide',()=>lock());
  $('exit').onclick=()=>{lock('已锁定。共用设备上请清理剪贴板和下载记录，并退出 GitHub。');$('github').focus()};
  async function unlock(){
    if(current)return;
    const code=$('secret').value.trim();
    $('secret').value='';
    if(!/^DQ1-[A-Za-z0-9_-]{43}$/.test(code)){
      tell('feedback','请粘贴草稿里以 DQ1- 开头的整行管理码。',true);
      $('secret').focus();return;
    }
    $('secret').disabled=$('enter').disabled=true;
    tell('feedback','正在打开邀请簿…');
    const session=current={controller:new AbortController()};
    deadline=Date.now()+idle;timers();
    try{
      const raw=Uint8Array.from(atob(code.slice(4).replace(/-/g,'+').replace(/_/g,'/')+'='),c=>c.charCodeAt(0));
      try{
        session.key=await crypto.subtle.importKey('raw',raw,'AES-GCM',false,['decrypt']);
      }finally{raw.fill(0)}
      const data=await unseal(session,'index.bin');
      if(!stillOpen(session))return;
      try{session.book=readBook(data)}finally{data.fill(0)}
      $('gate').hidden=$('home').hidden=$('location').hidden=true;
      $('desk').hidden=$('exit').hidden=false;
      document.body.classList.add('unlocked');
      mount(session);
      $('person').focus({preventScroll:true});
      window.scrollTo(0,0);
    }catch(error){
      if(!stillOpen(session))return;
      lock();
      tell('feedback',error.name==='OperationError'?'管理码与邀请簿不匹配，请重新复制。':'暂时无法读取邀请簿，请检查网络后重试。',true);
      $('secret').focus();
    }
  }
  if(window.top!==window.self||!window.isSecureContext||!window.crypto?.subtle){
    $('secret').disabled=$('enter').disabled=true;
    tell('feedback','请在独立浏览器窗口中通过项目集的 HTTPS 网址打开本页。',true);
    return;
  }
  $('enter').onclick=unlock;
  $('secret').addEventListener('keydown',e=>{if(e.key==='Enter')unlock()});
  $('secret').addEventListener('input',()=>tell('feedback',intro));
  $('github').onclick=()=>tell('feedback','复制草稿里的管理码，回到这里粘贴。请保留草稿。');


  function mount(session){
    for(const [index,card] of session.book.cards.entries()){
      const button=document.createElement('button');
      const image=new Image();
      image.alt='';
      image.src='../drop-universe/guide/panels-'+card.code+'-robot.jpg';
      button.append(image,document.createTextNode(card.name));
      button.setAttribute('aria-label',card.name+' · '+card.code);
      button.onclick=()=>choose(index);
      $('pilots').append(button);
    }
    choose(0);
  }
  function choose(index){
    active=(index+codes.length)%codes.length;
    const card=current.book.cards[active];
    $('person').textContent=card.name;
    $('call').textContent=card.code;
    $('count').textContent=card.slot+' / 07';
    for(const [i,b] of Array.from($('pilots').children).entries()){
      b.setAttribute('aria-pressed',String(i===active));
    }
    current.images={};
    manualOff();
    $('png').disabled=$('gif').disabled=false;
    tell('status','海报 1080 × 1440　·　动图 600 × 800');
    preview('png');
  }
  // Cache only the current pair while the page is unlocked. A previous
  // response cannot replace a more recent selection or a locked screen.
  function asset(session,card,format){
    const file=card.slot+'-'+format[0]+'.bin';
    const load=async()=>new Blob([await unseal(session,file,card.sizes[format])],{type:types[format]});
    if(card!==session.book.cards[active])return load();
    const saved=session.images;
    return saved[format]??=load().catch(err=>{delete saved[format];throw err});
  }
  async function preview(format){
    const session=current;
    clearPreview();
    const id=viewNumber;
    const card=session.book.cards[active];
    kind=format;
    $('still').setAttribute('aria-pressed',String(format==='png'));
    $('motion').setAttribute('aria-pressed',String(format==='gif'));
    $('loading').textContent=format==='png'?'正在展开海报…':'正在载入变形动图…';
    try{
      const blob=await asset(session,card,format);
      if(!stillOpen(session)||id!==viewNumber)return;
      const image=$('preview');
      image.src=viewURL=object(blob);
      image.alt=card.name+'的'+(format==='png'?'邀请海报':'机甲变形动图');
      await image.decode();
      if(!stillOpen(session)||id!==viewNumber)return;
      $('loading').textContent='';
      image.hidden=false;
    }catch{
      if(!stillOpen(session)||id!==viewNumber)return;
      $('loading').textContent='未能打开这张卡，请重试。';
      $('retry').hidden=false;
    }
  }
  $('still').onclick=()=>preview('png');
  $('motion').onclick=()=>preview('gif');
  $('retry').onclick=()=>preview(kind);
  document.addEventListener('keydown',e=>{
    if(!current?.book||$('confirm').open||e.target===$('manual'))return;
    if(e.key==='Escape'){$('exit').click();return}
    if(e.key==='ArrowRight'||e.key==='ArrowLeft'){
      e.preventDefault();choose(active+(e.key==='ArrowRight'?1:-1));
      $('pilots').children[active].focus({preventScroll:true});
    }
  });
  $('frame').onpointerdown=e=>{if(e.isPrimary&&e.pointerType==='touch')swipe=e};
  $('frame').onpointerup=e=>{
    if(swipe?.pointerId!==e.pointerId)return;
    const dx=e.clientX-swipe.clientX,dy=e.clientY-swipe.clientY;
    swipe=null;
    if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.6)choose(active+(dx<0?1:-1));
  };
  $('frame').onpointercancel=()=>{swipe=null};
  $('copy').onclick=async()=>{
    const session=current,card=session.book.cards[active];
    manualOff();
    try{
      await navigator.clipboard.writeText(card.url);
      if(stillOpen(session))tell('status','已复制'+card.name+'的邀请链接，请单独发给本人。');
    }catch{
      if(!stillOpen(session)||card!==session.book.cards[active])return;
      $('manual').value=card.url;
      $('manual').hidden=false;
      $('manual').focus();
      $('manual').select();
      tell('status','浏览器限制了剪贴板，请手动复制上面的链接。');
    }
  };
  function save(blob,name){
    const url=object(blob);
    const a=document.createElement('a');
    a.href=url;a.download=name;
    document.body.append(a);a.click();a.remove();
    setTimeout(()=>discard(url),60000);
  }
  for(const format of ['gif','png']){
    const button=$(format);
    button.onclick=async()=>{
      const session=current,card=session.book.cards[active];
      button.disabled=true;
      tell('status','正在准备'+card.name+'的'+format.toUpperCase()+'…');
      try{
        const blob=await asset(session,card,format);
        if(!stillOpen(session))return;
        save(blob,'滴球-'+card.name+'.'+format);
        tell('status','已请求下载'+card.name+'的'+format.toUpperCase()+'，请检查浏览器下载列表。');
      }catch{
        if(stillOpen(session))tell('status','下载未完成，请检查网络后重试。',true);
      }finally{
        if(stillOpen(session))button.disabled=false;
      }
    };
  }


  // A small ZIP32 writer for these 14 already-compressed images. Store each
  // file without another compression pass, and never put CK in this archive.
  const crcTable=Uint32Array.from({length:256},(_,v)=>{
    for(let i=0;i<8;i++)v=(v>>>1)^(v&1?0xedb88320:0);
    return v;
  });
  async function pack(session){
    const parts=[],directory=[];
    let cursor=0,count=0;
    const now=new Date();
    for(const card of session.book.cards){
      for(const format of ['png','gif']){
        tell('status','正在打包七人卡片　'+(++count)+' / 14');
        const blob=await asset(session,card,format);
        const data=new Uint8Array(await blob.arrayBuffer());
        if(!stillOpen(session))throw new Error('locked');
        let crc=-1;
        for(let i=0;i<data.length;i++)crc=crcTable[(crc^data[i])&255]^(crc>>>8);
        const name=utf8.encode('滴球-'+card.name+'.'+format);
        const header=new Uint8Array(30);
        const view=new DataView(header.buffer);
        view.setUint32(0,0x04034b50,true);
        view.setUint16(4,20,true);
        view.setUint16(6,0x800,true); // UTF-8
        view.setUint16(10,(now.getHours()<<11)|(now.getMinutes()<<5)|(now.getSeconds()>>1),true);
        view.setUint16(12,((now.getFullYear()-1980)<<9)|((now.getMonth()+1)<<5)|now.getDate(),true);
        view.setUint32(14,~crc,true);
        view.setUint32(18,blob.size,true);
        view.setUint32(22,blob.size,true);
        view.setUint16(26,name.length,true);
        const record=new Uint8Array(46);
        record.set([80,75,1,2,20,0]);
        record.set(header.subarray(4),6);
        new DataView(record.buffer).setUint32(42,cursor,true);
        parts.push(header,name,blob);
        directory.push(record,name);
        cursor+=header.length+name.length+blob.size;
      }
    }
    const end=new DataView(new ArrayBuffer(22));
    end.setUint32(0,0x06054b50,true);
    end.setUint16(8,count,true);
    end.setUint16(10,count,true);
    end.setUint32(12,directory.reduce((n,b)=>n+b.length,0),true);
    end.setUint32(16,cursor,true);
    return new Blob([...parts,...directory,end],{type:types.zip});
  }
  function confirmDownload(owner){
    const session=current;
    $('warning').textContent=owner?'下载 CK 机主凭证？':'打包七位朋友的卡片？';
    $('warning-text').textContent=owner?
      '压缩包包含可直接驾驶 CK 的专属凭证。请只在自己的设备上保存，切勿转发。':
      '压缩包包含七张海报和七张变形动图，约 47 MB。请在自己的设备上保存，每次只分享一位朋友的文件。';
    $('ready').onclick=async()=>{
      $('confirm').close();
      $('ready').onclick=null;
      $('all').disabled=$('owner').disabled=true;
      try{
        tell('status','正在准备下载…');
        const blob=owner?new Blob([await unseal(session,'owner.bin',session.book.ownerSize)],{type:types.zip}):await pack(session);
        if(!stillOpen(session))return;
        save(blob,owner?'滴球-CK机主凭证.zip':'滴球-七人邀请卡.zip');
        tell('status','已请求下载，请妥善保存压缩包。');
      }catch{
        if(stillOpen(session))tell('status','打包未完成，请检查网络后重试。',true);
      }finally{
        if(stillOpen(session))$('all').disabled=$('owner').disabled=false;
      }
    };
    $('confirm').showModal();
  }
  $('owner').onclick=()=>confirmDownload(true);
  $('all').onclick=()=>confirmDownload(false);
  $('cancel').onclick=()=>$('confirm').close();
})();
