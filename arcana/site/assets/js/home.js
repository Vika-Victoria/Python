import {loadData,card,showError} from './common.js';
for (const [id,limit] of [['latest',4],['recommended',3]]) {
  const target = document.getElementById(id);
  loadData('articles').then(items => target.replaceChildren(...items.slice(0,limit).map(item => card('blog',item)))).catch(() => showError(target));
}
