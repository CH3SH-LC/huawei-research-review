'use strict';
const $ = s => document.querySelector(s);
const query = $('#query');
const rows = [...document.querySelectorAll('li[data-key]')];
const filters = [...document.querySelectorAll('.filters button')];
const browse = $('#browse');
const mobile = window.matchMedia('(max-width: 830px)');
const visible = () => rows.filter(el => !el.hidden);
let tier = '0', current = '', language = 'zh';

function panel(show) {
  document.body.classList.toggle('open', show);
  browse.setAttribute('aria-expanded', String(show));
}
function controls() {
  const selected = visible();
  const pos = selected.findIndex(r => r.dataset.key === current);
  $('#prev').disabled = pos <= 0;
  $('#next').disabled = pos < 0 || pos === selected.length - 1;
  $('#count').textContent = language === 'zh'
    ? selected.length ? '共 ' + selected.length + ' 篇' : '没有匹配项，试试其他关键词'
    : selected.length ? selected.length + ' results' : 'No matches. Try another query.';
}
function search() {
  const words = query.value.trim().toLowerCase().split(/\s+/);
  for (const el of rows) {
    const text = (el.dataset.text + ' ' + el.dataset.key + ' ' + el.textContent).toLowerCase();
    el.hidden = (tier !== '0' && el.dataset.tier !== tier) || !words.every(w => text.includes(w));
  }
  filters.forEach(f => f.setAttribute('aria-pressed', String(f.dataset.tier === tier)));
  controls();
}
function select(key, lang, write = true) {
  if (!rows.some(el => el.dataset.key === key)) key = rows[0].dataset.key;
  language = lang === 'en' ? 'en' : 'zh';
  document.documentElement.dataset.language = language;
  document.documentElement.lang = language === 'en' ? 'en' : 'zh-CN';
  query.placeholder = language === 'en' ? 'Paper, finding or DOI' : '检索论文、问题、DOI';
  $('#home').href = language === 'en' ? 'index.en.md' : 'README.md';
  $('#method').href = language === 'en' ? 'VERIFY.md#english' : 'VERIFY.md';
  if (current) document.getElementById(current).hidden = true;
  current = key;
  const article = document.getElementById(key);
  article.hidden = false;
  article.querySelectorAll('img').forEach(img => img.loading = 'eager');
  rows.forEach(r => {
    const a = r.querySelector('a');
    a.href = '#' + language + '/' + r.dataset.key;
    if (r.dataset.key === key) a.setAttribute('aria-current', 'page');
    else a.removeAttribute('aria-current');
  });
  panel(false);
  controls();
  $('main').scrollTop = 0;
  const selected = $('li a[aria-current]');
  if (!mobile.matches && selected) selected.scrollIntoView({block:'nearest'});
  if (write) {
    try { history.pushState(null, '', '#' + language + '/' + current); }
    catch { location.hash = language + '/' + current; }
    article.focus({preventScroll:true});
  }
}
function restore() {
  const parts = location.hash.slice(1).split('/');
  if (parts[0].startsWith('C')) select(parts[0], 'zh', false);
  else select(parts[1], parts[0], false);
}
function move(offset) {
  const items = visible();
  const pos = items.findIndex(r => r.dataset.key === current);
  if (pos >= 0 && items[pos+offset]) select(items[pos+offset].dataset.key, language);
}
filters.forEach(f => f.onclick = () => { tier = f.dataset.tier; search(); });
rows.forEach(r => {
  r.querySelector('a').onclick = e => {
    if (e.ctrlKey || e.shiftKey || e.metaKey || e.altKey) return;
    e.preventDefault();
    select(r.dataset.key, language);
  };
});
query.oninput = search;
query.onkeydown = e => {
  const first = visible()[0];
  if (e.key === 'Enter' && first) select(first.dataset.key, language);
};
$('#next').onclick = () => move(1);
$('#prev').onclick = () => move(-1);
$('#lang').onclick = () => select(current, language === 'en' ? 'zh' : 'en');
browse.onclick = () => panel(!document.body.classList.contains('open'));
document.addEventListener('keydown', e => { if (e.key === 'Escape') panel(false); });
document.querySelectorAll('.print').forEach(b => b.onclick = () => window.print());
window.addEventListener('hashchange', restore);
restore();
