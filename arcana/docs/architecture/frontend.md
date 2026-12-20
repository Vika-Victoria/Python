# Frontend-архітектура

HTML5, CSS3, Vanilla JS ES modules; MPA, без збирача та npm-залежностей за замовчуванням. Кожна сторінка має власний HTML-документ. Використовуй семантичну розмітку, `script type="module"`, CSS custom properties. Не використовуй inline handlers. JS відповідає за поведінку, а не за статичний основний контент.

```text
site/
├── index.html
├── 404.html
├── login/index.html
├── register/index.html
├── blog/{index,detail}.html
├── tarot/index.html
├── tarot/cards/{index,detail}.html
├── tarot/reading/index.html
├── stones/{index,detail}.html
├── profile/index.html
├── assets/
│   ├── css/{tokens,base,layout,components}.css
│   ├── images/
│   └── js/
│       ├── shared/{navigation,feedback,urls}.js
│       ├── services/{http,repository}.js
│       └── features/
│           ├── auth.js
│           ├── blog.js
│           ├── tarot-catalog.js
│           ├── tarot-engine.js
│           ├── tarot-reading.js
│           └── stones.js
├── data/{articles,tarot-cards,spreads,minerals}.json
└── tests/
```

Фігурні дужки в дереві — скорочений запис кількох файлів. Створюй файли лише за потреби. Header/Footer мають однакову семантичну розмітку на сторінках; не приховуй навігацію за JS. До Django синхронізуй спільну розмітку під час змін, після інтеграції винеси її в `base.html` та includes. Не завантажуй основну навігацію через fetch. Для локального запуску з каталогу site: `python3 -m http.server 8000`, відкрити `http://localhost:8000/`. Не використовуй file:// для JSON/ES modules. Початкове припущення — розгортання в корені домену; для підкаталогу налаштувати базовий шлях.

## Дані

Repository повертає Promise; UI не знає, чи дані з JSON або HTTP. Використовуй JSDoc для контрактів, перевіряй структуру даних на межі. Fetch має перевіряти `response.ok`, обробляти мережеві помилки та некоректний JSON. Для тексту використовуй `textContent`, не вставляй неперевірений HTML. Не додавай секрети до JS. Не створюй десятки порожніх файлів.

## Якість

Малі функції, одна відповідальність, DRY/KISS, відсутність глобального змінного стану без потреби. Стан розкладу належить модулю розкладу. Не дублюй бізнес-логіку в DOM-обробниках. Для пошуку та фільтрів використовуй чисті функції. Немає `href="#"`, помилок консолі або приховування проблем через порожні catch.
