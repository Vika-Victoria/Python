import {loadData,element,images,showError} from './common.js';
const type = location.pathname.includes('/tarot/') ? 'tarot' : location.pathname.includes('/stones/') ? 'stones' : 'blog';
const file = {tarot:'tarot-cards',stones:'minerals',blog:'articles'}[type];
const target = document.getElementById('detail');
const slug = new URLSearchParams(location.search).get('slug');
loadData(file).then(items => {
  const item = items.find(entry => entry.slug === slug);
  const back = element('a','Повернутися до каталогу','btn');
  back.href = {tarot:'/tarot/cards/',stones:'/stones/',blog:'/blog/'}[type];
  if (!item) { target.append(element('h1','Матеріал не знайдено'),back); return; }
  const title = item.name || item.title;
  document.title = title + ' | ARCANA';
  const image = element('img',null,'detail-art'); image.src = images[type]; image.alt = '';
  target.append(element('p','Демонстраційний матеріал','tag'),element('h1',title),image,element('p',item.description || item.excerpt));
  if (type === 'tarot') {
    for (const label of ['Пряме положення','Перевернуте положення','Символіка']) target.append(element('h2',label),element('p','Матеріал готується.'));
  } else if (type === 'stones') {
    for (const label of ['Мінеральна група','Твердість','Походження','Символіка','Догляд']) target.append(element('h2',label),element('p','Інформація уточнюється.'));
  } else {
    for (const block of item.blocks || []) target.append(element(block.type === 'heading' ? 'h2' : block.type === 'quote' ? 'blockquote' : 'p',block.text));
  }
  target.append(back);
}).catch(() => showError(target));
