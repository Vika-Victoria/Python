# Моделі даних MVP

Нижче — запропоновані локальні JSON-контракти, не остаточний API Django. Усі id та slug — стабільні рядки; відсутні необов'язкові значення — null або порожній масив. Дати ISO 8601. Текст українською. Не вигадувати відсутній контент.

| Сутність | Поля |
|---|---|
| TarotCard | id, slug, name, originalName (nullable), number (nullable), arcana (major/minor), suit (wands/cups/swords/pentacles або null), imageUrl (nullable), description, uprightMeaning, reversedMeaning, symbolism (тексти nullable), keywords[], relatedCardIds[] |
| Spread | id, slug, name, description, positions[] (id, name, description) |
| Reading | spreadId, cards[] (positionId, cardId, orientation: upright/reversed), question (лише в пам'яті) |
| Mineral | id, slug, name, imageUrl, description, mineralGroup, colors[], hardness (min/max або null), origins[], symbolism, careInstructions, precautions[], relatedMineralIds[] |
| Article | id, slug, title, excerpt, contentBlocks[], category (tarot/stones), coverImageUrl, author (nullable), publishedAt (nullable), readingTime (nullable), relatedArticleIds[] |

Контент статті — масив структурованих блоків (paragraph, heading, quote); текст рендериться без довільного HTML. Заголовки блоків лише H2/H3. Перевіряти унікальність id/slug, посилання між сутностями, 22 старші та 56 молодших арканів (14 на масть), унікальність позицій. Неповну колоду явно позначити; розклад на неповній колоді не видавати за повноцінний. Джерела і права на контент фіксувати в окремому реєстрі.
