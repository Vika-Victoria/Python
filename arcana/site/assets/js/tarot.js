import {loadData,card,showError} from './common.js';
const target = document.getElementById('results');
loadData('tarot-cards').then(items => target.replaceChildren(...items.slice(0,3).map(item => card('tarot',item)))).catch(() => showError(target));
const related = document.getElementById('related');
loadData('articles').then(items => related.replaceChildren(...items.filter(item => item.category === 'tarot').map(item => card('blog',item)))).catch(() => showError(related));
