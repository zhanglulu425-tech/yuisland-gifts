'use strict';
const positions=['初爻','二爻','三爻','四爻','五爻','上爻'];
const kinds={6:[0,true,'老陰'],7:[1,false,'少陽'],8:[0,false,'少陰'],9:[1,true,'老陽']};
function assemble(totals, table){
 if(totals.length!==6||totals.some(t=>!Object.hasOwn(kinds,t)))throw new Error('Invalid six lines');
 const rows=totals.map((total,i)=>{const [bit,moving,name]=kinds[total];return {position:positions[i],total,bit,moving,name};});
 const base=table[rows.map(r=>r.bit).join('')];
 const moves=rows.filter(r=>r.moving).map(r=>r.position);
 const changed=moves.length?table[rows.map(r=>r.moving?1-r.bit:r.bit).join('')]:null;
 if(!base||(moves.length&&!changed))throw new Error('Missing hexagram');
 return {rows,base,moves,changed};
}
function cast(random=crypto){
 const raw=random.getRandomValues(new Uint8Array(18)), totals=[];
 for(let i=0;i<18;i+=3)totals.push(6+(raw[i]&1)+(raw[i+1]&1)+(raw[i+2]&1));
 return totals;
}
// A take-home slip contains only six already chosen line totals, bottom first.
function carriedTotals(hash){
 if(typeof hash!=='string'||hash.length!==11)return null;
 const parts=/^#yao=([6789]{6})$/.exec(hash);
 return parts?Array.from(parts[1],Number):null;
}
function slipText(outcome,timestamp,question=''){
 const {base,moves,changed,rows}=outcome;
 const written=question.trim();
 return ['晴大仙六爻舖｜六爻卦單',timestamp?'起卦：'+timestamp:'來源：外帶卦單（原起卦時間未附）',
   ...(written?['問事：'+written]:[]),'本卦：'+base.title,base.judgment,
   moves.length?'動爻：'+moves.join('、'):'靜卦，無動爻',
   ...(changed?['變卦：'+changed.title,changed.judgment]:[]),
   '由下往上：'+rows.map(r=>r.position+r.name+'（'+r.total+'）').join('、')].join('\n');
}
if(typeof module!=='undefined'&&module.exports)module.exports={assemble,cast,carriedTotals,slipText};
if(typeof document!=='undefined'){
 const el=id=>document.getElementById(id);
 const table=JSON.parse(el('source-data').textContent);
 const stage=el('stage'), turn=el('turn'), slip=el('slip'), result=el('result'), spoken=el('spoken'), copy=el('copy'), field=el('copybox');
 const device=el('device'), resultScroll=el('result-scroll'), resultTitle=el('result-title');
 const restArt=el('rest-art'), settledArt=el('settled-art'), motionArt=el('motion-art'), windFrames=el('wind-frames');
 const noteDialog=el('question-dialog'), noteText=el('question-text');
 const includeQuestion=el('include-question');
 const noteTabs=[...document.querySelectorAll('[data-question-tab]')], notePaper=el('question-paper'), noteTitle=el('question-title');
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 const space=document.documentElement.dataset.ritualSpace==='annex'?'annex':'public';
 const noteKey='liuyao:question-draft:v1:'+space;
 let openedNoteFrom=null, paperAnimation=null;
 try{noteText.value=(sessionStorage.getItem(noteKey)||'').slice(0,noteText.maxLength);}catch{}
 function noteIndicator(){for(const tab of noteTabs)tab.querySelector('.note-dot').hidden=!noteText.value.trim();}
 function fitNote(){
   if(!noteDialog.open)return;
   const v=window.visualViewport;
   if(v){noteDialog.style.setProperty('--note-vh',v.height+'px');noteDialog.style.setProperty('--note-y',(v.offsetTop+v.height/2)+'px');}
   if(document.activeElement===noteText){
     const missing=noteText.getBoundingClientRect().bottom-noteDialog.getBoundingClientRect().bottom;
     if(missing>0)noteDialog.scrollTop+=missing+9;
   }
 }
 function foldFrames(tab){
   const art=tab.querySelector('svg').getBoundingClientRect(), paper=notePaper.getBoundingClientRect();
   if(!paper.width||!art.width)return null;
   const shiftX=art.left+art.width/2-(paper.left+paper.width/2), shiftY=art.top-paper.top, scale=art.width/paper.width;
   return [
     {transform:`translate(${shiftX}px,${shiftY}px) scale(${scale})`,clipPath:'inset(0 0 55%)',opacity:.6},
     {transform:'translate(0,5px) scale(1)',clipPath:'inset(0 0 55%)',opacity:1,offset:.51},
     {transform:'translate(0,0) scale(1)',clipPath:'inset(0 0 0)',opacity:1}
   ];
 }
 function canFold(){return !reduced.matches&&typeof notePaper.animate==='function'&&(!window.visualViewport||window.visualViewport.height>innerHeight*.70);}
 noteIndicator();
 for(const tab of noteTabs)tab.addEventListener('click',()=>{
   if(noteDialog.open)return;
   openedNoteFrom=tab;
   noteDialog.showModal();
   noteTitle.focus({preventScroll:true});noteDialog.scrollTop=0;fitNote();
   tab.dataset.unfolded='true';
   const frames=canFold()&&foldFrames(tab);
   if(frames){
     noteDialog.dataset.paperMotion='opening';
     const animation=notePaper.animate(frames,{duration:420,easing:'cubic-bezier(.22,.69,.25,1)'});
     paperAnimation=animation;
     const enabled=()=>{clearTimeout(fallback);if(paperAnimation===animation&&noteDialog.open)delete noteDialog.dataset.paperMotion;};
     const fallback=setTimeout(enabled,510);animation.finished.then(enabled,enabled);
   }

 });
 noteText.addEventListener('input',()=>{
   try{if(noteText.value)sessionStorage.setItem(noteKey,noteText.value);else sessionStorage.removeItem(noteKey);}catch{}
   noteIndicator();
   resetConsent();
 });
 noteDialog.addEventListener('click',event=>{
   if(event.target!==noteDialog)return;
   const r=noteDialog.getBoundingClientRect();
   if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)noteDialog.close();
 });
 noteDialog.addEventListener('close',()=>{
   paperAnimation?.cancel();paperAnimation=null;delete noteDialog.dataset.paperMotion;
   if(openedNoteFrom){
     delete openedNoteFrom.dataset.unfolded;openedNoteFrom.focus({preventScroll:true});
     if(!reduced.matches)openedNoteFrom.querySelector('svg').animate?.(
       [{transform:'rotate(-4deg) scale(.97)'},{transform:'none'}],
       {duration:175,easing:'ease-out'});
   }
   openedNoteFrom=null;
 });
 window.visualViewport?.addEventListener('resize',fitNote);
 window.visualViewport?.addEventListener('scroll',fitNote);
 let phase='rest', readySlip=null;
 function setPhase(next){
   phase=next;
   if(next==='opening'&&!reduced.matches){
     motionArt.replaceChildren(windFrames.content.cloneNode(true));
   }else{
     // Remove the animated SVG before revealing the settled PNG or scrolling; opacity
     // alone can leave clipped layers painted on mobile WebKit.
     motionArt.replaceChildren();
   }
   restArt.hidden=next!=='rest';
   settledArt.hidden=next!=='open';
   stage.dataset.phase=next;
   for(const tab of noteTabs)tab.disabled=next==='opening';
 }
 function mark(bit){
   const line=document.createElement('span');line.className='y-mark';line.setAttribute('aria-hidden','true');line.append(document.createElement('i'));
   if(bit===0)line.append(document.createElement('i'));return line;
 }
 function displayHex(title,outcome){
   const card=document.createElement('section'), head=document.createElement('h3'), label=document.createElement('span'), name=document.createElement('span'), note=document.createElement('p');
   card.className='hex-card';head.className='hex-heading';
   label.className='hex-kind';label.textContent=title;name.className='hex-name';name.textContent=outcome.title;note.className='hex-note';note.textContent=outcome.judgment;
   head.append(label,document.createTextNode(' '),name);card.append(head,note);return card;
 }
 function render(outcome,timestamp){
   const {rows,base,moves,changed}=outcome, hex=el('hex-list'), lines=el('lines');
   el('summary-base').textContent=base.title;
   el('summary-direction').hidden=!changed;
   el('summary-changed').textContent=changed?.title||'';
   el('summary-changed').hidden=!changed;
   el('moves').textContent=moves.length?'動爻：'+moves.join('、'):'靜卦';
   hex.replaceChildren(displayHex('本卦',base));if(changed)hex.append(displayHex('變卦',changed));
   lines.replaceChildren();
   for(const r of [...rows].reverse()){
     const row=document.createElement('li'), place=document.createElement('span'), type=document.createElement('span');
     place.textContent=r.position;type.textContent=r.name+(r.moving?'・動':'');if(r.moving)type.className='is-moving';
     row.append(place,mark(r.bit),type);lines.append(row);
   }
   resetConsent();
   readySlip={outcome,timestamp};
   el('turn-label').textContent='看卦單';
   spoken.textContent='卦成了，本卦'+base.title+'。'+el('moves').textContent;
 }
 function showResult(firstView=false){
   if(!readySlip)return;
   device.hidden=true;
   result.hidden=false;
   resultScroll.scrollTop=0;
   turn.setAttribute('aria-expanded','true');
   if(firstView)slip.classList.add('revealed');
   resultTitle.focus({preventScroll:true});
 }
 function showDevice(){
   result.hidden=true;
   slip.classList.remove('revealed');
   turn.setAttribute('aria-expanded','false');
   device.hidden=false;
   turn.focus({preventScroll:true});
 }
 el('back-to-device').addEventListener('click',showDevice);
 turn.addEventListener('click',()=>{
   if(phase==='opening')return;
   if(phase==='open'){showResult();return;}
   setPhase('opening');turn.disabled=true;el('turn-label').textContent='開匣中…';
   const outcome=assemble(cast(),table);
   const timestamp=new Intl.DateTimeFormat('zh-Hant',{timeZone:'Asia/Shanghai',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'}).format(new Date())+'（上海時間）';
   const finish=()=>{setPhase('open');render(outcome,timestamp);turn.disabled=false;showResult(true);};
   if(reduced.matches)finish();else setTimeout(finish,1670);
 });
 let copyFeedbackTimer;
 function clearPreview(){
   field.hidden=true;field.value='';announceCopy('複製','');
 }
 function resetConsent(){
   includeQuestion.checked=false;
   el('copy-option').hidden=!noteText.value.trim();
   clearPreview();
 }
 includeQuestion.addEventListener('change',clearPreview);
 window.addEventListener('pageshow',resetConsent);
 const includedNote=()=>includeQuestion.checked ? noteText.value : '';
 function announceCopy(label,message){
   clearTimeout(copyFeedbackTimer);
   copy.textContent=label;el('copied').textContent=message;
   if(label!=='複製')copyFeedbackTimer=setTimeout(()=>{copy.textContent='複製';},2700);
 }
 function showManualCopy(text){
   field.value=text;field.hidden=false;field.focus({preventScroll:true});field.select();
   const excess=field.getBoundingClientRect().bottom-resultScroll.getBoundingClientRect().bottom;
   if(excess>0)resultScroll.scrollTop+=excess+12;
 }
 copy.addEventListener('click',async()=>{
   const reading=readySlip;
   if(!reading)return;
   const question=includedNote();
   const text=slipText(reading.outcome,reading.timestamp,question);
   try{
     if(!navigator.clipboard)throw new Error('Clipboard unavailable');
     await navigator.clipboard.writeText(text);
     if(readySlip!==reading||includedNote()!==question)return;
     field.hidden=true;announceCopy('已複製','卦單已複製');
   }catch{
     if(readySlip!==reading||includedNote()!==question||result.hidden)return;
     showManualCopy(text);announceCopy('長按複製','已選取卦單，可以長按複製');
   }
 });
 el('reset').addEventListener('click',()=>{
   if(space==='public'&&carriedTotals(location.hash)){
     // End the imported reading before the next cast; reload will not resurrect it.
     try{history.replaceState(history.state,'',location.pathname+location.search);}catch{}
   }
   readySlip=null;resetConsent();spoken.textContent='';
   el('lines').replaceChildren();el('hex-list').replaceChildren();
   el('turn-label').textContent='起卦';setPhase('rest');showDevice();
 });

 if(space==='public'){
   const totals=carriedTotals(location.hash);
   if(totals){
     setPhase('open');
     render(assemble(totals,table),null);
     showResult();
   }
 }
}
