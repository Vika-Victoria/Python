export const paths = {
  tarot: '/tarot/cards/detail.html',
  stones: '/stones/detail.html',
  blog: '/blog/detail.html'
};
export const images = {
  tarot: '/assets/images/tarot-celestial.webp',
  stones: '/assets/images/stones-celestial.webp',
  blog: '/assets/images/moon-celestial.webp'
};
export const labels = {tarot:'Таро', stones:'Камені', blog:'Блог'};
export function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text != null) node.textContent = text;
  if (className) node.className = className;
  return node;
}
export function detailUrl(type, slug) {
  return paths[type] + '?slug=' + encodeURIComponent(slug);
}
export async function loadData(name) {
  const response = await fetch('/data/' + name + '.json');
  if (!response.ok) throw new Error('Матеріали тимчасово недоступні.');
  const data = await response.json();
  if (!Array.isArray(data)) throw new Error('Некоректний формат матеріалів.');
  return data;
}
export function showError(target) {
  target.replaceChildren(element('p','Не вдалося завантажити матеріали. Спробуйте оновити сторінку.','notice'));
}
export function card(type, item) {
  const article = element('article', null, 'card');
  const image = element('img');
  image.src = type === 'blog' && item.category === 'stones' ? '/assets/images/crystal-celestial.webp' : images[type];
  image.alt = ''; image.loading = 'lazy'; image.width = 248; image.height = 103;
  const body = element('div', null, 'card-body');
  body.append(element('span', item.categoryLabel || labels[type], 'tag'), element('h3',item.name || item.title), element('p',item.description || item.excerpt));
  const link = element('a', type === 'blog' ? 'Читати статтю' : 'Дізнатися більше', 'btn');
  link.href = detailUrl(type,item.slug);
  body.append(link); article.append(image,body);
  return article;
}
