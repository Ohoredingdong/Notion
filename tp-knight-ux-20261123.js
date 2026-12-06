/* THE PLAY ARCHIVE · Knight's Tour: timed three-board challenge and free practice. */
(function(){
'use strict';
if(typeof ktInit!=='function'||typeof stage!=='function')return;
const name='기사의 여행', sizes=[6,7,8], jumps=[[1,2],[2,1],[2,-1],[1,-2],[-1,-2],[-2,-1],[-2,1],[-1,2]];
const rule='1인 히든 스테이지. 나이트를 L자로 움직여 모든 칸을 한 번씩 방문합니다. 6×6 → 7×7 → 8×8을 하나의 60분 제한 안에 완주하세요. 방문한 칸을 다시 밟거나 이동이 막히면 해당 판만 초기화됩니다. 자유 연습에서는 힌트·무르기를 사용할 수 있습니다.';
extensionDetails[name].rule=rule;extensionDetails[name].desc='60분 · 6→7→8 연속 도전';supported[name]=rule;ruleStatus[name]='방송 핵심 규칙 · 1인 도전';
let clock=null,deadline=null,tick=null;
const stop=()=>{if(tick!==null)clearInterval(tick);tick=null;};
const elapsed=()=>clock===null?0:Math.max(0,Math.floor((Date.now()-clock)/1000));
const remaining=()=>deadline===null?3600:Math.max(0,Math.ceil((deadline-Date.now())/1000));
const fmt=v=>String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0');
const live=()=>current===name&&st.ext==='kt'&&!!st.kt;
function board(mode,size,step=0,retries=0,note='시작 칸을 선택하세요.'){st={ext:'kt',path:[],hint:null,kt:{mode,size,step,retries,phase:'setup',assists:0,undid:false,note}};}
function timeout(){if(!live()||finishText||st.kt.mode!=='challenge'||deadline===null||Date.now()<deadline)return false;st.kt.phase='ended';st.kt.frozen=0;st.kt.note='60분이 지났습니다. 미션 실패.';stop();finish(false,'60분 제한 시간 초과');render();return true;}
function ticker(){stop();tick=setInterval(()=>{if(!live()||finishText){stop();return;}if(timeout())return;const el=document.querySelector('.ktx-clock');if(el)el.textContent=fmt(st.kt.mode==='challenge'?remaining():elapsed());},250);}
const oldStart=start,oldHome=home;
start=function(){stop();clock=deadline=null;return oldStart.apply(this,arguments);};
home=function(){stop();clock=deadline=null;return oldHome.apply(this,arguments);};
ktInit=function(){stop();clock=deadline=null;board('challenge',6);};
ktNeighbors=function(i,visited){const n=st.kt?.size||8;if(!Number.isInteger(i)||i<0||i>=n*n)return [];const r=Math.floor(i/n),c=i%n;return jumps.map(([dr,dc])=>[r+dr,c+dc]).filter(([a,b])=>a>=0&&a<n&&b>=0&&b<n).map(([a,b])=>a*n+b).filter(x=>!visited.has(x));};
window.tpKMode=function(mode){if(!live()||finishText||st.kt.phase!=='setup'||deadline!==null||!['practice','challenge'].includes(mode))return;stop();clock=null;board(mode,6);render();};
window.tpKSize=function(n){if(!live()||finishText||st.kt.phase!=='setup'||st.kt.mode!=='practice'||![5,6,7,8,9,10].includes(n))return;board('practice',n);render();};
function retry(note){const k=st.kt;board(k.mode,k.size,k.step,k.retries+1,note);render();}
window.tpKReset=function(){if(!live()||finishText||timeout())return;const k=st.kt;if(k.mode==='challenge'){if(k.phase==='board-win')return;retry('이 판을 다시 시작합니다. 남은 시간은 그대로입니다.');}else{stop();clock=null;board('practice',k.size);render();}};
window.tpKNext=function(){if(!live()||finishText||timeout())return;const k=st.kt;if(k.mode!=='challenge'||k.phase!=='board-win'||k.step>=2)return;board('challenge',sizes[k.step+1],k.step+1,k.retries,'다음 판의 시작 칸을 선택하세요. 시간은 계속 흐릅니다.');render();};
ktMove=function(i){if(!live()||finishText||timeout())return;const k=st.kt,n=k.size;if(!Number.isInteger(i)||i<0||i>=n*n)return;
if(k.phase==='setup'){if(n%2&&(Math.floor(i/n)+i%n)%2!==0)return;if(k.mode==='challenge'){if(deadline===null){clock=Date.now();deadline=clock+3600000;ticker();}}else{clock=Date.now();ticker();}st.path=[i];k.phase='playing';k.note='나이트를 L자 방향으로 이동하세요.';render();return;}
if(k.phase!=='playing'||!ktNeighbors(st.path.at(-1),new Set()).includes(i))return;
if(st.path.includes(i)){if(k.mode==='challenge')retry('이미 방문한 칸입니다. 이 판을 초기화합니다.');return;}
st.path.push(i);st.hint=null;k.note=st.path.length+'번째 칸에 도착했습니다.';
if(st.path.length===n*n){k.phase='board-win';k.note=n+'×'+n+' 완주!';if(k.mode==='practice'||k.step===2){k.frozen=k.mode==='challenge'?remaining():elapsed();stop();const total=k.mode==='challenge'?3600-k.frozen:k.frozen;const key='tp_knight_best_'+k.mode+'_'+n;try{const saved=localStorage.getItem(key);if(!k.assists&&!k.undid&&(saved===null||total<Number(saved)))localStorage.setItem(key,String(total));}catch(e){}finish(true,(k.mode==='challenge'?'6→7→8 연속 완주':'보드 완주')+' · '+fmt(total));}}
else if(!ktNeighbors(i,new Set(st.path)).length){if(k.mode==='challenge'){retry('더 이상 이동할 곳이 없습니다. 이 판을 초기화합니다.');return;}k.note='이동할 곳이 없습니다. 무르기 또는 다시 시작을 선택하세요.';}
render();};
ktUndo=function(){if(!live()||finishText||st.kt.mode!=='practice'||st.kt.phase!=='playing'||st.path.length<=1)return;st.path.pop();st.hint=null;st.kt.undid=true;st.kt.note='마지막 이동을 되돌렸습니다.';render();};
ktHint=function(){if(!live()||finishText||st.kt.mode!=='practice'||st.kt.phase!=='playing')return;const v=new Set(st.path),opts=ktNeighbors(st.path.at(-1),v);if(!opts.length)return;opts.sort((a,b)=>ktNeighbors(a,new Set([...v,a])).length-ktNeighbors(b,new Set([...v,b])).length);st.hint=opts[0];st.kt.assists++;st.kt.note='다음 이동 후보를 강조했습니다.';render();};
ktDraw=function(){if(!live())return;const k=st.kt,n=k.size,challenge=k.mode==='challenge',setup=k.phase==='setup',play=k.phase==='playing',locked=!!finishText||!setup&&!play,used=new Set(st.path),last=st.path.at(-1),possible=play?ktNeighbors(last,used):[],legal=play?ktNeighbors(last,new Set()):[];
const sizeButtons=[5,6,7,8,9,10].map(x=>`<button class="${x===n?'on':''}" onclick="tpKSize(${x})" ${!setup||locked?'disabled':''}>${x}×${x}</button>`).join('');
const cells=Array.from({length:n*n},(_,i)=>{const visited=used.has(i),validStart=n%2===0||(Math.floor(i/n)+i%n)%2===0,enabled=!locked&&(setup&&validStart||(challenge?legal:possible).includes(i)),hint=i===st.hint;return `<button type="button" class="ktx-cell ${i===last?'current':''} ${visited?'visited':''} ${enabled?'available':''} ${hint?'hint':''}" onclick="ktMove(${i})" ${enabled?'':'disabled'} aria-label="${Math.floor(i/n)+1}행 ${i%n+1}열 ${i===last?'현재 위치':visited?'방문 완료':enabled?'이동 가능':'빈칸'}">${i===last?'♞':visited?st.path.indexOf(i)+1:hint?'✦':''}</button>`;}).join('');
const modeLocked=!setup||deadline!==null||locked;
const opts=`<div class="ktx-config"><b>플레이 방식</b><button class="${challenge?'on':''}" onclick="tpKMode('challenge')" ${modeLocked?'disabled':''}>방송 챌린지</button><button class="${challenge?'':'on'}" onclick="tpKMode('practice')" ${modeLocked?'disabled':''}>자유 연습</button>${challenge?'<small>6×6 → 7×7 → 8×8 · 총 60분</small>':'<b>보드 크기</b>'+sizeButtons}</div>`;
const progress=`<div class="ktx-head"><strong>${challenge?'라운드 '+(k.step+1)+'/3':'자유 연습'} · ${n}×${n}</strong><span>${challenge?'남은 시간':'경과 시간'} <span class="ktx-clock">${fmt(k.frozen??(challenge?remaining():elapsed()))}</span></span></div><div class="ktx-track"><i style="width:${st.path.length/(n*n)*100}%"></i></div>`;
const controls=`<div class="ktx-actions">${challenge?'':`<button onclick="ktUndo()" ${!play||st.path.length<=1?'disabled':''}>↶ 한 수 무르기</button><button onclick="ktHint()" ${!play||!possible.length?'disabled':''}>✦ 다음 수 힌트</button>`}<button onclick="tpKReset()" ${finishText||challenge&&k.phase==='board-win'?'disabled':''}>↻ 이 판 다시 시작</button>${challenge&&k.phase==='board-win'&&!finishText?'<button class="primary" onclick="tpKNext()">다음 보드 →</button>':''}</div>`;
stage(`<section class="ktx-wrap">${progress}${opts}<div class="ktx-board" style="--kn:${n}">${cells}</div><div class="ktx-note" role="status">${k.note}</div>${controls}<div class="ktx-foot">방문 ${st.path.length}/${n*n} · 이동 후보 ${possible.length} · ${challenge?'재시도 '+k.retries+'회':'힌트 '+k.assists+'회'}</div></section>`,`<p class="muted">${rule} 첫 시작 칸을 선택하면 타이머가 시작되며, 판 교체·재시도 중에도 계속 흐릅니다. 피스 보상은 연결하지 않았습니다.</p>`);
const kicker=document.querySelector('.match-kicker');if(kicker)kicker.innerHTML='THE PLAY ARCHIVE <span>·</span> 데블스 2 <span>·</span> SOLO CHALLENGE';const meta=document.querySelector('.match-meta-strip span:last-child');if(meta)meta.textContent='데블스 2 · SOLO CHALLENGE';};
})();
