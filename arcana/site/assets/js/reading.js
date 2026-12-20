import {Reading} from './tarot-engine.mjs';
import {loadData,element,showError,detailUrl} from './common.js';
const target = document.getElementById('reading');
const reading = new Reading();
let spreads, cards, chosen = 0, question = '';
function button(text, action, primary = false) {
  const node = element('button',text,'btn' + (primary ? ' primary' : ''));
  node.type = 'button'; node.addEventListener('click',action); return node;
}
function render() {
  target.replaceChildren();
  if (reading.phase === 'idle') {
    target.append(element('h2','Оберіть розклад'));
    const options = element('div',null,'reading-options');
    spreads.forEach((spread,index) => {
      const node = button(spread.name + ' · ' + spread.positions.length,() => { chosen = index; render(); });
      node.setAttribute('aria-pressed',String(index === chosen)); options.append(node);
    });
    target.append(options,element('p',spreads[chosen].description),element('p','Позиції: ' + spreads[chosen].positions.join(', ')));
    const label = element('label','Запитання для роздумів (необов’язково)');
    const input = element('textarea'); input.rows = 2; input.value = question;
    input.addEventListener('input',() => { question = input.value; });
    label.append(input); target.append(label);
    target.append(button('Перемішати карти',() => {
      reading.configure(spreads[chosen].positions);
      reading.prepare(cards); render();
    },true));
  } else if (reading.phase === 'ready') {
    target.append(element('p','Колоду перемішано.'),button('Почати розклад',() => { reading.start(); render(); },true));
    target.append(button('Перемішати ще раз',() => { reading.prepare(cards); render(); }));
  } else if (reading.phase === 'selecting') {
    target.append(element('h2','Оберіть карту для позиції «' + reading.positions[reading.selected.length] + '»'));
    const deck = element('div',null,'deck');
    reading.deck.forEach((card,index) => {
      const node = button('✧',() => { if (reading.select(index)) render(); });
      node.setAttribute('aria-label','Відкрити карту ' + (index + 1));
      node.disabled = reading.selected.some(entry => entry.card.id === card.id);
      deck.append(node);
    });
    target.append(deck);
    for (const entry of reading.selected) target.append(element('p',entry.position + ' — ' + entry.card.name,'notice'));
  } else if (reading.phase === 'completed') {
    target.append(element('h2','Ваш розклад'));
    for (const entry of reading.selected) {
      const panel = element('div',null,'panel');
      const image = element('img',null,'reading-art');
      image.src = '/assets/images/tarot-celestial.webp'; image.alt = 'Декоративна ілюстрація карт Таро';
      const link = element('a','Повний опис','link'); link.href = detailUrl('tarot',entry.card.slug);
      panel.append(image,element('h3',entry.position + ' — ' + entry.card.name),element('p',entry.orientation === 'upright' ? 'Пряме положення' : 'Перевернуте положення'),element('p','Матеріал трактування готується.'),link);
      target.append(panel);
    }
    target.append(element('p','Загальна інтерпретація готується.','notice'),button('Новий розклад',() => { question = ''; reading.reset(); render(); },true));
    const link = element('a','Повернутися до Таро','btn'); link.href = '/tarot/'; target.append(link);
  }
}
target.append(element('p','Завантаження…'));
Promise.all([loadData('spreads'),loadData('tarot-cards')]).then(([s,c]) => {
  spreads = s; cards = c; render();
}).catch(() => showError(target));
