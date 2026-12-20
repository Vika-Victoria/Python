import {loadData,card,element,showError} from './common.js';
const path = location.pathname;
const type = path.includes('/tarot/') ? 'tarot' : path.includes('/stones/') ? 'stones' : 'blog';
const config = {
  tarot: {file:'tarot-cards', filters:[['all','Усі аркани'],['major','Старші аркани'],['minor','Молодші аркани'],['wands','Жезли'],['cups','Кубки'],['swords','Мечі'],['pentacles','Пентаклі']]},
  stones: {file:'minerals', filters:[['all','Усі групи'],['quartz','Кварц'],['other','Інші']]},
  blog: {file:'articles', filters:[['all','Усі матеріали'],['tarot','Таро'],['stones','Камені']]}
}[type];
const target = document.getElementById('results');
const search = document.getElementById('search');
const filter = document.getElementById('filter');
const sort = document.getElementById('sort');
for (const [value,label] of config.filters) {
  const option = element('option',label); option.value = value; filter.append(option);
}
loadData(config.file).then(items => {
  const render = () => {
    const query = search.value.trim().toLocaleLowerCase('uk');
    const selected = filter.value;
    const result = items.filter(item => {
      const text = [item.name,item.title,item.description,item.excerpt].filter(Boolean).join(' ').toLocaleLowerCase('uk');
      return text.includes(query) && (selected === 'all' || [item.arcana,item.suit,item.group,item.category].includes(selected));
    });
    if (sort.value === 'name') result.sort((a,b) => (a.name || a.title).localeCompare(b.name || b.title,'uk'));
    target.replaceChildren(...(result.length ? result.map(item => card(type,item)) : [element('p','Нічого не знайдено. Спробуйте інший запит.','notice')]));
  };
  search.addEventListener('input',render); filter.addEventListener('change',render); sort.addEventListener('change',render); render();
  const featured = document.getElementById('featured');
  if (featured && items.length) {
    featured.append(element('h2','Рекомендований матеріал'),card(type,items[0]));
  }
}).catch(() => showError(target));
