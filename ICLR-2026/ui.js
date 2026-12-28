'use strict'
const all = x => Array.from(document.querySelectorAll(x))
const doc=document.documentElement
const form=document.getElementById('q')
const articles=all('article')
const count=document.getElementById('results')
const filterButtons=all('button[data-filter]')
let choice='all'
let lang='zh'
let high='zh'
const query=new URLSearchParams(location.search)
const localLinks=all('a[href]').filter(a=>/\.html([?#]|$)/.test(a.getAttribute('href'))&&!a.getAttribute('href').startsWith("http"))
const words={zh:['查题名、编号、内容','共显示 ',' 篇','没有匹配的记录，请更换关键词或分组。'],en:['Search titles, IDs or text','Showing ',' papers','No match. Try another group or search term.'],both:['查题名或编号 / Search','显示 / Showing ','','无匹配 / No match']}
const search=articles.map(a=>(a.textContent+' '+a.dataset.extra).normalize('NFKC').toLowerCase())
function update(){
 if(!form) return
 let terms=form.value.trim().normalize('NFKC').toLowerCase().split(/\s+/)
 let shown=0
 articles.forEach((a,i)=>{
  let t=a.dataset.tier
  const ok=(choice==='all'?['1','2','3'].includes(t):t===choice)&&terms.every(q=>search[i].includes(q))
  a.hidden=!ok
  if(ok)shown++
 })
 const w=words[lang]
 count.textContent=shown ? w[1]+shown+((shown===1&&lang==='en')?' paper':w[2]) : w[3]
 form.placeholder=w[0]
 filterButtons.forEach(b=>b.setAttribute('aria-pressed',String(choice===b.dataset.filter)))
}
function setLanguage(l,save){
 lang=['en','both','zh'].includes(l)?l:'zh'
 doc.dataset.language=lang
 doc.lang=lang==='en'?'en':'zh-CN'
 all('[data-lang]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.lang===lang)))
 localLinks.forEach(a=>{
  const pair=a.getAttribute('href').split('#')
  a.setAttribute('href',pair[0].split('?')[0]+'?lang='+lang+(pair[1]?'#'+pair[1]:''))
 })
 if(save){
   try{localStorage.setItem('iclr_recheck_language',lang)}catch(e){}
   try{const u=new URL(location.href);u.searchParams.set('lang',lang);history.replaceState(null,'',u.href)}catch(e){}
 }
 update()
}
function locate(){
 if(!/^#r\d+$/.test(location.hash)||!form)return
 const el=document.getElementById(location.hash.slice(1))
 if(!el)return
 if(el.hidden){choice=el.dataset.tier;form.value='';update()}
 requestAnimationFrame(()=>el.scrollIntoView({block:'start'}))
}
try{high=localStorage.getItem('iclr_recheck_language')||'zh'}catch(e){}
setLanguage(query.get('lang')||high,false)
all('[data-lang]').forEach(b=>b.addEventListener('click',()=>setLanguage(b.dataset.lang,true)))
if(form){
 filterButtons.forEach(b=>b.addEventListener('click',()=>{choice=b.dataset.filter;update()}))
 form.addEventListener('input',update)
 window.addEventListener('hashchange',locate)
 window.addEventListener('pageshow',()=>{update();locate()})
 locate()
}
