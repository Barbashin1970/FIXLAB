(()=>{'use strict';
const byId=id=>document.getElementById(id);
const course=window.FIXLAB_COURSE||[];
const param=new URLSearchParams(location.search).get('lesson');
const index=Math.max(0,course.findIndex(e=>e.id===param));const lesson=course[index];
if(!lesson){byId('title').textContent='Материалы не найдены';return;}
const fmt=s=>{const n=Math.max(0,Math.floor(s||0));return Math.floor(n/60)+':'+String(n%60).padStart(2,'0')};
const video=byId('video');video.src=lesson.video;document.title='FixLab · '+lesson.id+' · '+lesson.title;
byId('number').textContent='ЗАНЯТИЕ '+lesson.id+' / 16';byId('title').textContent=lesson.title;
byId('meta').textContent=lesson.chapters.length+' слайдов · видео '+fmt(lesson.duration)+' · 90 мин занятия + 45 мин самостоятельной работы';
byId('pdf').href=lesson.pdf;byId('download').href=lesson.video;byId('terms').href='glossary.html?lesson='+lesson.id;if(['01','02','05','08','14','16'].includes(lesson.id)){byId('doc-practice').hidden=false;byId('doc-practice').href='documentation.html#lesson-'+lesson.id;}
for(const [id,delta] of [['prev',-1],['next',1]]){const el=byId(id);const target=course[index+delta];if(target)el.href='lesson.html?lesson='+target.id;else{el.setAttribute('aria-disabled','true');el.tabIndex=-1;}}
let seekPending=null;
function seek(time){const t=Math.max(0,Math.min(time,lesson.duration));if(video.readyState<1){seekPending=t;video.load()}else video.currentTime=t;}
video.addEventListener('loadedmetadata',()=>{if(seekPending!==null){video.currentTime=seekPending;seekPending=null;}});
const buttons=[];const chapters=byId('chapters'),transcript=byId('transcript');
for (const c of lesson.chapters){const li=document.createElement('li'),b=document.createElement('button');b.type='button';b.className='chapter';b.dataset.start=c.start;const time=document.createElement('time');time.textContent=fmt(c.start);const label=document.createElement('span');label.textContent=c.id+' · '+c.title;b.append(time,label);b.addEventListener('click',()=>seek(c.start));li.append(b);chapters.append(li);buttons.push(b);
const h=document.createElement('h3');h.textContent=c.id+' · '+c.title;const p=document.createElement('p');p.textContent=c.text;transcript.append(h,p);}
function highlight(){const t=video.currentTime;let n=0;lesson.chapters.forEach((c,i)=>{if(t>=c.start)n=i;});buttons.forEach((b,i)=>b.setAttribute('aria-current',String(i===n)));}
video.addEventListener('timeupdate',highlight);highlight();
video.addEventListener('error',()=>{const p=byId('video-error');p.hidden=false;p.textContent='Не удалось загрузить видео. Попробуйте скачать MP4 или проверить соединение.';});
byId('status').textContent=lesson.status;
const labs=byId('labs');if(lesson.labs.length){for(const l of lesson.labs){const a=document.createElement('a');a.href=l.path;a.textContent='↓ '+l.name;a.download='';labs.append(a);}}else{labs.textContent='Практику выполняйте по шагам в видео и слайдах. Самостоятельный стартовый пакет этой главы пока не опубликован.';}
const key='fixlab-2027-study-v11';function statuses(){try{const a=JSON.parse(localStorage.getItem(key)||'[]');return Array.isArray(a)?a:[]}catch{return[]}}
function markText(){const done=statuses().includes(lesson.id);byId('mark').textContent=done?'✓ Изучено — снять отметку':'Отметить изученным';byId('mark').setAttribute('aria-pressed',String(done));}
byId('mark').addEventListener('click',()=>{try{const a=statuses();localStorage.setItem(key,JSON.stringify(a.includes(lesson.id)?a.filter(x=>x!==lesson.id):[...a,lesson.id]));markText()}catch{byId('feedback-state').textContent='Браузер блокирует сохранение отметок.'}});markText();
byId('capture').addEventListener('click',()=>{byId('time').value=fmt(video.currentTime);});
function remark(){const msg=byId('comment').value.trim();if(!msg){byId('feedback-state').textContent='Добавьте описание замечания.';byId('comment').focus();return null;}const ts=byId('time').value.trim();return ['FIXLAB v1.1 — замечание добровольца','Занятие '+lesson.id+' · '+lesson.title,'Время: '+ts,'Тип: '+byId('type').value,'Наблюдение / предлагаемая правка:',msg].join('\n');}
byId('email-remark').addEventListener('click',event=>{const s=remark();if(!s){event.preventDefault();return;}const subject='FixLab v1.1 — замечание к занятию '+lesson.id;event.currentTarget.href='mailto:barbashin1970@yandex.ru?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(s);byId('feedback-state').textContent='Черновик подготовлен; отправьте письмо в почтовом приложении.';});
byId('copy').addEventListener('click',async()=>{const s=remark();if(!s)return;try{if(navigator.clipboard&&navigator.clipboard.writeText){await navigator.clipboard.writeText(s);}else{const t=document.createElement('textarea');t.value=s;document.body.append(t);t.select();const ok=document.execCommand('copy');t.remove();if(!ok)throw Error('copy');}byId('feedback-state').textContent='Скопировано. Передайте замечание автору: barbashin1970@yandex.ru';}catch{byId('feedback-state').textContent='Копирование недоступно. Нажмите «Скачать TXT».';}});
byId('save').addEventListener('click',()=>{const s=remark();if(!s)return;const u=URL.createObjectURL(new Blob([s],{type:'text/plain;charset=utf-8'}));const a=document.createElement('a');a.href=u;a.download='fixlab-feedback-'+lesson.id+'.txt';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);byId('feedback-state').textContent='Файл подготовлен. Передайте его автору: barbashin1970@yandex.ru';});
})();
