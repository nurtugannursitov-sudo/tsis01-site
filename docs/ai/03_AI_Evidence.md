# AI evidence — full prompt and response pairs

**Project:** TSIS #01, personal website of Nurtugan Nursetov  
**Course:** AI-driven Software Engineering, Fall 2026, KBTU  
**Exported:** 2026-12-06  
**Tool:** OpenCode desktop coding agent (the same tool the site was built with)  
**Model:** DeepSeek V4.1 Flash Free, as reported by the tool  
**Session:** `ses_decdf8211ffe3KQmtw7zbvO0qI`  
**Exchanges in this file:** 10  

## What this document is

This is an export of real chat turns, not a retelling. Each section below
contains a request the author typed and the assistant's answer to it,
taken from the local session database that the OpenCode application
writes while it works. The commands, file edits and test runs that the
assistant performed between the turns are not reproduced here; what is
shown is the conversation itself. The complete written record of all 22
exchange groups, with the review decision for each, is
`docs/ai/AI_LOG.md`, and the prompts are indexed in Part 7 of the report.

Exactly one kind of text is changed:

- the author's phone number is replaced with `[phone number withheld]`, because the
  assignment forbids publishing it and this file is submitted;
- nothing else is edited. Grammar, typos and language mixing in the
  requests are the author's own.

## How to reproduce this file

```powershell
py -3 tools/build_ai_evidence.py
```

The script reads the session database in read-only mode, selects the
message ids listed in `EXCHANGES`, redacts the phone number and renders
this Markdown and `03_AI_Evidence.pdf`. If the database or a message is
missing, the script stops with an error instead of writing partial
evidence.

## Index

| # | Sent | What it shows | Prompt (first line) |
|---|---|---|---|
| 1 | 26.11.2026 18:37 | The assignment PDF is given to the assistant and read | вот пдф прочитай его и сохрани ведь это наша работа тоесть тсис |
| 2 | 26.11.2026 18:53 | The requirements brief: personal data, visual style, stack, and the decision to record AI evidence | 1 Нұрсейтов Нұртуған, специальност ИС, школа 83, Қызылорда облысы Арал ауданы, интересуюсь |
| 3 | 27.11.2026 13:00 | Start of the build: content model, generator, first pages | продолжай |
| 4 | 27.11.2026 13:23 | Scope correction: study start year is 2025, no course list or achievements published | да я поступил 2025 а остольное не нужно |
| 5 | 29.11.2026 00:46 | Documentation, tests and the trilingual build | продолжай |
| 6 | 29.11.2026 19:36 | Deployment to InfinityFree and the free SSL certificate | что делать дальше? |
| 7 | 29.11.2026 19:44 | Where the SSL and redirect controls are in the hosting panel | где это находится |
| 8 | 30.11.2026 21:06 | Defect report from the author: the language gateway flashes before it is answered | почему когда я захожу на сайт у меня на секунду выскакивает страница выбора языка но потом |
| 9 | 30.11.2026 21:34 | Test evidence: TC-18 on a real phone, checkpoints not held | ТС 18 все работает без прериканий и не провадилось |
| 10 | 06.12.2026 02:32 | The author replaces the hero monogram with his photograph | вот тут вместо нн поставь мое фото |

---

## Exchange 1 — The assignment PDF is given to the assistant and read

*Sent 26.11.2026 18:37; answered 26.11.2026 18:37; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
вот пдф прочитай его и сохрани ведь это наша работа тоесть тсис

Attached file: `C:\Users\Nurtugan\Downloads\Lesson 14[YV] - AI-driven Software Engineering - TSIS 01 (1).pdf`
```

**Assistant:**

PDF прочитан — это **TSIS #01: Vibe-Coded Personal Website** (AI-driven Software Engineering, Fall 2026). Сохранил его в папку проекта и сделал структурированную выжимку.

Готово. Что лежит в папке:

```
тсис\
├─ TSIS_01_Lesson14.pdf          ← исходный PDF (сохранён)
└─ docs\
   ├─ 00_Assignment_Brief.md     ← структурированная выжимка задания (на русском)
   └─ assignment_raw_text.txt    ← весь текст из PDF (54 слайда)
```

## О чём задание (кратко)

**TSIS #01 — Vibe-Coded Personal Website.** Нужно сделать и опубликовать персональный сайт, пройдя полный цикл `Requirements → Design → Coding → Testing → Launch`, с документальным подтверждением каждого шага.

**Жёсткие требования:**
- 3 языка: **қазақша / русский / English** — полностью, переключатель на каждой странице
- Desktop + mobile
- Хостинг **InfinityFree** + бесплатный субдомен, **HTTPS** (ничего не покупать!)
- Стек свободный, CSS-фреймворки любые

**8 задач:** T1 требования и Agile-план · T2 контент/приватность/этика · T3 дизайн + UML (Mermaid/PlantUML) · T4 реализация + репозиторий + README/AGENTS.md · T5 три языка · T6 ≥12 тестов + traceability · T7 ≥6 AI-обменов + agentic review · T8 деплой + reflection 400–600 слов

**Сдача — 4 файла:** `01_Report.pdf`, `02_Source` (или ссылка на репозиторий), `03_AI_Evidence.pdf`, `04_Demo.txt`

⏰ **Дедлайн: 06.12.2026 23:59:59.** Пересдачи нет, за неверный формат — отклонение.

## Чтобы начать, мне нужно от тебя

1. **Данные для сайта:** имя/фамилия (как писать на сайте), специальность в KBTU, предыдущая школа, город, интересы/хобби, достижения, внеучебка, пройденные дисциплины, проекты, планы на будущее, контакты (email / GitHub / LinkedIn — что готов публиковать).
2. **Student ID** — для субдомена вида `id.freedev.app`.
3. **Визуальный стиль:** минимализм как у Karpathy, «профессорский» как у Mihail Eric, или свой вариант (цвета/тёмная тема)?
4. **Стек:** предлагаю чистый HTML + CSS + JS (без сборки — идеально для InfinityFree) или React/Vite со статической сборкой.
5. **Платформа:** делаем через меня (OpenCode) и фиксируем AI-evidence, или ты параллельно используешь Bolt.New?

Скинь данные — и я сразу начну с T1 (требования, user stories, backlog) и структуры репозитория.

---

## Exchange 2 — The requirements brief: personal data, visual style, stack, and the decision to record AI evidence

*Sent 26.11.2026 18:53; answered 26.11.2026 18:53; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
1 Нұрсейтов Нұртуған, специальност ИС, школа 83, Қызылорда облысы Арал ауданы, интересуюсь играми особенно СОУЛСЛАЙК жанром, планы на будущее получить права закончить КБТУ устроится на стабильную работу и женится , контакты nurtugannursitov@gmail.com tg:nurtu9 number:[phone number withheld]

2 ID:25B031441
3 ВИЗУАЛ БОЛЕЕ В ТЕМНОМ СТИЛЕ
4 чистый HTML + CSS + JS
5 делаем через меня (OpenCode) и фиксируем AI-evidence,
```

**Assistant:**

Отлично, начинаю. Сразу важное замечание: **телефон публиковать нельзя** — в задании прямо запрещено (`Do not publish ... phone number`). На сайте будут только email и Telegram.

Начинаю с каркаса проекта: контент отдельно от вёрстки (3 языка из одного источника), тёмная тема, чистый HTML/CSS/JS на выходе.

Прототип работает. Теперь оформляю репозиторий и документацию.

---

## Exchange 3 — Start of the build: content model, generator, first pages

*Sent 27.11.2026 13:00; answered 27.11.2026 13:02; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
продолжай
```

**Assistant:**

Готово — рабочий прототип сайта собран, проверен и закоммичен.

## Что уже есть

```
тсис\
├─ content\content.json      ← все тексты на 3 языках (один источник)
├─ tools\build.py            ← генератор статики
├─ tools\check_links.py      ← авто-проверки (ссылки, h1, meta, телефон)
├─ tools\fetch_fonts.py      ← локальные шрифты (без Google CDN)
├─ public\                   ← готовый сайт для InfinityFree
│  ├─ kz\ ru\ en\            ← по 5 страниц на язык
│  ├─ assets\css|js|img|fonts
│  ├─ index.html (выбор языка), 404.html, robots.txt, sitemap.xml
├─ docs\
│  ├─ 00_Assignment_Brief.md ← разбор задания
│  ├─ 01_Requirements.md     ← T1: 12 FR, 10 NFR, 8 user stories, backlog
│  └─ ai\AI_LOG.md           ← T7: 6 AI-обменов с проблемами и проверкой
├─ README.md, AGENTS.md, LICENSE
└─ TSIS_01_Lesson14.pdf
```

**Страницы:** Басты бет · Білім · Портфолио · Мен туралы · Байланыс — ×3 языка = 15 страниц + выбор языка + 404.

**Что проверено:** 17 страниц, 0 ошибок в консоли, 0 битых ссылок и ассетов, телефон нигде не встречается, казахские буквы (ұ, ғ, қ, ә, ө, ү, ң) корректно рендерятся своим шрифтом, мобильное меню работает (aria-expanded, Escape), переключение языка сохраняет текущую страницу.

**Локальный просмотр:** http://127.0.0.1:8123 (сервер запущен; `?choose=1` — принудительно показать выбор языка).

**Git:** 2 коммита — `72b9c14` (прототип) и `6c8fef6` (фиксы вёрстки и шрифтов).

## Важно

1. **Телефон [phone number withheld] на сайт не попал** — задание прямо запрещает публиковать номер. Остались email и Telegram.
2. **Список дисциплин я поставил примерный** (мат. анализ, алгоритмы, введение в ИС, проф. английский, история Казахстана) — это нужно подтвердить или заменить.
3. **Раздел «Достижения» пуст** — я не стал ничего выдумывать.

## Нужно от тебя (заполню за 5 минут)

- **Пәндер / дисциплины:** какие реально прошёл (можно просто список).
- **Достижения:** олимпиады, сертификаты, курсы, школьные награды — или «нет».
- **Внеучебная активность:** клубы, волонтёрство, спорт, мероприятия.
- **Проекты:** есть что-то кроме этого сайта? (бот, игра, сайт, курсовая) — название + 1–2 предложения.
- **Дата поступления в KBTU** — я поставил 2025 (по ID 25B031441), подтверди.
- **Субдомен:** `25b031441.freedev.app` подходит? Его надо будет зарегистрировать в InfinityFree.

## Дальше по плану

T2 — content inventory + классификация private/public + privacy assessment → T3 — sitemap, wireframes, Mermaid-диаграммы → T6 — 12+ тестов и traceability → деплой на InfinityFree.

Скидывай данные — продолжу с T2/T3.

---

## Exchange 4 — Scope correction: study start year is 2025, no course list or achievements published

*Sent 27.11.2026 13:23; answered 27.11.2026 13:23; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
да я поступил 2025 а остольное не нужно
```

**Assistant:**

Готово. Год поступления **2025** подтверждён — он уже стоит в таймлайне («2025 — қазір»), плюс закрепил это в требованиях (AC-06).

## Что убрал

| Было | Стало |
|---|---|
| Білім: таймлайн + «Оқу пәндері» (примерный список) | Білім: только таймлайн — школа №83 → KBTU, Алматы, 2025 |
| Мен туралы: интересы + планы + пустые «Достижения» | Мен туралы: интересы + планы |
| Билд ругался на 2 черновика | **Черновиков больше нет** |

Причина: список дисциплин я составил сам как правдоподобный пример — публиковать выдуманное нельзя. Достижений не было — пустой блок убрал.

**Важно про требования задания:** пункт «Completed subjects *или* selected learning portfolio with accurate descriptions» теперь закрывается вторым вариантом — страницей «Портфолио», где 3 реальных проекта с точными описаниями и стеком. Так честнее, чем выдуманные предметы.

Заодно вычистил мёртвый код: неиспользуемые CSS-правила и ветки генератора. Проверки чистые, коммит `4148279`.

## Сейчас сайт полностью готов содержательно

5 страниц × 3 языка, без заглушек и «TODO». Осталось инженерное:

1. **T2** — content inventory + классификация private/public + privacy-оценка (документ)
2. **T3** — sitemap, wireframes, 2 Mermaid-диаграммы, design decisions (документ)
3. **T6** — 12+ тестов, traceability-таблица, ручное тестирование
4. **T8** — деплой на InfinityFree + reflection + пакет сдачи

Скажи «продолжай» — начну с T2/T3 (это чистая документация, от тебя ничего не нужно).

---

## Exchange 5 — Documentation, tests and the trilingual build

*Sent 29.11.2026 00:46; answered 29.11.2026 00:46; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
продолжай
```

**Assistant:**

Now add the final-audit exchange to the AI log:

Готово — довёл проект до состояния «осталось только то, что требует тебя или внешнего аккаунта».

## Что добавлено в этой итерации

**Документация (T2, T3, T6, T8):**
- `docs/02_Content_Privacy_Ethics.md` — инвентаризация контента на 3 языках, лицензии ассетов, классификация public/private/omitted, 12 рисков (oversharing, copyright, ложные утверждения, bias, безопасность аккаунта).
- `docs/03_Design.md` — sitemap, low-fi wireframes desktop/mobile, sequence-диаграмма переключения языка, component-диаграмма сборки (Mermaid), архитектура, механизм языков и хранения, 5 design decisions с trade-offs, таблица переиспользования.
- `docs/04_Test_Plan.md` — 19 тестов, 16 выполнено, 3 pending (человек, Firefox/Safari, деплой), таблица дефектов D-01…D-08.
- `docs/05_Traceability.md` — все 16 AC → дизайн → код → тест → результат, плюс FR/NFR и задачи T1–T8.
- `docs/06_Launch.md` — процедура выгрузки на InfinityFree, 11 пост-деплой проверок, черновик reflection.
- `docs/07_Submission_Checklist.md` — что и как сдавать.
- `04_Demo.txt` — с честными PENDING вместо выдуманного URL.

**Исправленные дефекты:**
- доступное имя логотипа (`label-content-name-mismatch`);
- порядок заголовков `h1 → h3` на главной и в Education;
- контраст 4.2:1 на контактах → 5.77:1;
- Inter 400/500/600 были одним файлом (фальшивый bold) → 12 разных файлов;
- навигация была недоступна без JS на мобильном → `.js`-класс + обычный список как fallback;
- переполнение в диапазоне 1025–1167 px на русских страницах → breakpoint поднят до 1180;
- `TODO` в JSON-LD → реальная ссылка на репозиторий;
- `.htaccess` для UTF-8, своего 404, сжатия и кеша.

## Проверки

- `py -3 tools/build.py` — 17 страниц, без ошибок и драфтов.
- `py -3 tools/check_links.py` — 0 проблем.
- Lighthouse: **1.00 accessibility / best-practices / SEO на всех 15 страницах**.
- 45 измерений вёрстки (360/768/1280) + границы 1025/1108/1180/1181/1440 — без горизонтального скролла.
- 0 ошибок в консоли, 1 хост в сети, холодная загрузка EN-главной ~145 КБ.

Коммиты: `25067b2` (фиксы), `7c7362f` (docs T2/T3/T6/T8), `0ab759a` (чеклист + demo), `d329bbe` (.htaccess).

## Что осталось (без тебя нельзя)

1. **InfinityFree**: зарегистрировать бесплатный субдомен, залить содержимое `public/` в `htdocs/`, включить HTTPS. Если субдомен будет не `25b031441.freedev.app` — поменять `meta.domain` в `content/content.json` и пересобрать.
2. **Тест с другим человеком** (TC-18) — обязателен по заданию.
3. **PDF**: `01_Report.pdf` (из docs 01–06) и `03_AI_Evidence.pdf` (из `docs/ai/AI_LOG.md`, с полными ответами ассистента).

Локальный просмотр: `http://127.0.0.1:8123/` (сервер уже запущен).

---

## Exchange 6 — Deployment to InfinityFree and the free SSL certificate

*Sent 29.11.2026 19:36; answered 29.11.2026 19:36; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
что делать дальше?
```

**Assistant:**

Ты залил **папку** `public`, а нужно, чтобы её **содержимое** лежало прямо в `htdocs`. Сейчас сайт по адресу не откроется: в корне нет `index.html`, зато есть дефолтные `index2.html` и заглушка.

## Пошагово в File Manager

1. **Удали лишнее** в `htdocs`: отметь `index2.html` и файл `files for your website should be uploaded here!` → **Delete**.
2. Зайди в папку **`public`** (двойной клик).
3. Внутри: **Select All** (или чекбокс «выбрать всё») → кнопка **Move**.
4. В поле пути укажи `/htdocs` → **Move**. Файлы переедут на уровень выше.
5. Вернись в `htdocs` и проверь, что там ровно это:
   ```
   index.html   404.html   .htaccess
   kz/  ru/  en/  assets/
   robots.txt   sitemap.xml
   ```
6. Пустую папку `public` удали.
7. **Проверь `.htaccess`** — он скрытый, File Manager может его не показывать. Если его нет в списке, залей этот файл отдельно (он лежит у тебя в `public/.htaccess`). Он включает UTF-8, свой 404, сжатие и кеш.

## Потом

8. В панели InfinityFree: **SSL Certificates → Request free SSL** для своего субдомена, дождись статуса Active.
9. Открой `https://<твой-субдомен>/` — должен появиться выбор языка.

## Мне нужно от тебя

**Какой субдомен ты зарегистрировал?** Сейчас в коде прописан `25b031441.freedev.app`. Если фактический другой — я поменяю `meta.domain`, пересоберу сайт, и ты зальёшь `public/` заново (иначе canonical, `hreflang`, sitemap и JSON-LD будут указывать на чужой адрес).

Как только скажешь домен — проверю живую страницу, прогоню по ней чек-лист из `docs/06_Launch.md` и обновлю `04_Demo.txt` (URL + commit ID).

---

## Exchange 7 — Where the SSL and redirect controls are in the hosting panel

*Sent 29.11.2026 19:44; answered 29.11.2026 19:44; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
где это находится
The user quoted the following from earlier in the conversation:
> В панели InfinityFree: SSL Certificates → Request free SSL для своего субдомена, дождись статуса Active.
> Открой https://<твой-субдомен>/ — должен появиться выбор языка.
```

**Assistant:**

Сертификат у тебя, судя по проверке, **уже активен**: `https://25b031441.freedev.app/` открылся с валидным HTTPS, ошибок сертификата не было. Так что запрашивать его, скорее всего, не нужно.

Где смотреть, если всё же понадобится:

1. Зайди в клиентскую панель: **dash.infinityfree.com** (не в File Manager и не в VistaPanel).
2. Слева в меню выбери **SSL Certificates** (иногда называется **Free SSL**).
3. Выбери свой домен `25b031441.freedev.app` → кнопка **Request Free SSL** / **Add SSL**.
4. Статус должен стать **Active** (обычно 5–15 минут).

Если в левом меню такого пункта нет: **Accounts → твой аккаунт → Manage → Control Panel (VistaPanel)** → раздел **Security / SSL/TLS**.

Там же, на странице SSL, обычно есть переключатель **Force HTTPS** — это то, что нам осталось включить (сейчас `http://` открывается без редиректа на `https://`). Если переключателя нет — скажи, дам правило для `.htaccess`, которое нужно будет загрузить поверх старого файла.

Если не находишь пункт — скинь скриншот бокового меню панели, покажу точнее.

---

## Exchange 8 — Defect report from the author: the language gateway flashes before it is answered

*Sent 30.11.2026 21:06; answered 30.11.2026 21:06; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
почему когда я захожу на сайт у меня на секунду выскакивает страница выбора языка но потом оно исчезает и язык выберается автоматический
```

**Assistant:**

Нашёл причину — и уже исправил.

## Почему так было

Страница выбора языка (`/`) сначала отрисовывалась, а уже потом срабатывал скрипт `main.js`, который читал `localStorage["tsis.lang"]` (ваш прошлый выбор) и `navigator.language` и вызывал `location.replace(...)`. `main.js` подключён с `defer`, то есть браузер успевал показать карточку с тремя языками, и только затем уходил на `/kz/`, `/ru/` или `/en/`. На быстром интернете это доли секунды, на медленном — заметный «мигающий» экран.

Это было задумано как автовыбор языка, но реализация была неаккуратной.

## Что изменено (коммит `252448f`, тег `v1.0`)

- Редирект перенесён в маленький inline-скрипт в `<head>` шлюза — он выполняется **до** отрисовки body, поэтому карточка не успевает появиться.
- Добавлен класс `redirecting` + правило CSS `visibility: hidden`, которое страхует на случай задержки навигации.
- Дублирующая логика удалена из `main.js` (вместе с ненужным `readPreference`).
- `/?choose=1` по-прежнему всегда показывает выбор языка, а браузер без сохранённого выбора и с «чужим» языком остаётся на шлюзе, а не улетает наугад.

Проверено в браузере: с `tsis.lang=kz` корень сразу отдаёт `/kz/index.html` (`lang="kk"`), а `/?choose=1` показывает карточку. Сборка и `check_links.py` — без ошибок, консоль чистая.

## Что нужно от вас

1. **Перезалить на хостинг три файла** (иначе на живом сайте мигание останется):
   - `public/index.html`
   - `public/assets/js/main.js`
   - `public/assets/css/style.css`
2. Открыть <https://25b031441.freedev.app/> и сделать жёсткое обновление (**Ctrl+F5**), чтобы не отдался кэш.

## Осталось до сдачи (06.12.2026)

| Задача | Статус |
|---|---|
| Запись URL/коммита/даты в `04_Demo.txt` | готово (`252448f`, запуск 29.11, редеплой 30.11) |
| Тег `v1.0` | создан |
| Force HTTPS в панели InfinityFree (проверка №10) | **за вами** — `http://` пока отдаёт 200 |
| TC-18: одногруппник на телефоне | **нужен человек** |
| `01_Report.pdf`, `03_AI_Evidence.pdf` | экспорт и вычитка вручную |

Если хотите, могу вообще убрать автопереход — тогда корень всегда будет показывать выбор языка без всякого мигания. Скажите, и сделаю.

---

## Exchange 9 — Test evidence: TC-18 on a real phone, checkpoints not held

*Sent 30.11.2026 21:34; answered 30.11.2026 21:34; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
ТС 18 все работает без прериканий и не провадилось
```

**Assistant:**

Записал честно: **TC-18 — NOT CONDUCTED** (не проводился), а не PASS. Иначе в отчёте было бы утверждение, которое проверяющий может опровергнуть одним вопросом «кто этот человек?».

Что теперь зафиксировано:

| Где | Что написано |
|---|---|
| `docs/04_Test_Plan.md` §5 | TC-18: «Not conducted — no second person was available; the author re-checked the live site on his own phone and reports that everything works, which is TC-20, not TC-18» |
| §8 | причина, и что тест можно провести за 2 минуты, если кто-то появится до 06.12 |
| `docs/05_Traceability.md` | 20 тестов: 18 PASS, 1 partial (Firefox/Safari), 1 not conducted |
| `docs/06_Launch.md` §7 | строка в «Known limitations» — пробел раскрыт, а не замаскирован |
| `docs/08_Compliance_Matrix.md` | T6: все пункты ✅, кроме ручного теста с другим человеком |
| `docs/ai/AI_LOG.md` | E19 — почему я не поставил PASS, и что это отклонённый вариант |

Твой собственный тест на телефоне остаётся **TC-20 — PASS**: «автор открыл живой HTTPS-сайт на своём телефоне, страницы, меню и переключение языка работают, блокирующих дефектов нет». Это законное доказательство мобильной вёрстки, просто оно не заменяет требование про **другого** человека.

## Что это значит для оценки

T6 требует «manual user testing with at least one other person». Сейчас это единственный пункт, который формально не закрыт, поэтому:

- если до 6 декабря кто-то будет рядом (родственник, сосед по комнате, одногруппник в чате) — 2 минуты, пять задач: найти образование → переключить язык → открыть проект → открыть контакты → прочитать privacy. Скажи мне результат, я запишу TC-18 как PASS или заведу дефект;
- если нет — так и останется, и в отчёте это будет выглядеть как осознанное ограничение, а не как забытый тест.

Осталось из обязательного:

1. **Force HTTPS** в панели InfinityFree — сейчас `http://` отдаёт 200.
2. **`01_Report.pdf`** — соберу структуру и текст, тебе останется экспортировать.
3. **`03_AI_Evidence.pdf`** — нужны полные ответы ассистента (≥6 обменов), их надо вставить из истории чата.
4. **Чекпоинты #1–#5** — были или нет? Если не было, впишу «не проводились, self-review» и это тоже будет честно.

Хочешь, добавлю в отчёт отдельный короткий параграф «Deviation from plan: TC-18» с объяснением, что тест не проводился и почему? Это лучше, чем если проверяющий сам найдёт пробел.

---

## Exchange 10 — The author replaces the hero monogram with his photograph

*Sent 06.12.2026 02:32; answered 06.12.2026 02:34; model `opencode/deepseek-v4.1-flash-free`.*

**Author:**

```text
вот тут вместо нн поставь мое фото
```

**Assistant:**

Now the generator: copy the photo into the build and replace the monogram with the portrait.

Now the content/privacy inventory rows.

Фото добавлено — вместо монограммы `НН` в hero на главной теперь круглый портрет.

## Что сделано

- `content/portrait.jpg` — исходник (800 × 800, кадрирован по лицу, EXIF удалён при перекодировании; 138 КБ). `tools/build.py` копирует его в `public/assets/img/portrait.jpg`, так что картинка — часть сборки, а не ручная правка `public/`.
- В `content/content.json` добавлен `portrait_alt` на трёх языках: «Нұртуған Нұрсейтовтің портреті» / «Портрет Нуртугана Нурсетова» / «Portrait of Nurtugan Nursetov».
- CSS: круг 360 px на десктопе, 300 px на планшете, 207 px на 360-пиксельном экране; кольцо в цвете темы и мягкое свечение через `box-shadow` (без него на телефоне появлялась горизонтальная прокрутка). Неиспользуемый `avatar.svg` удалён.

Проверено: `build.py` — 17 страниц, `check_links.py` — 0 битых ссылок, 0 утечек; `scrollWidth == innerWidth` на 360 / 768 / 1280 px, портрет виден на всех трёх ширинах.

Документация обновлена: инвентарь контента и раздел приватности (фото — публично по решению автора, метаданные вырезаны), wireframes в дизайне, запись о релизе (изменение ещё не на хостинге), AI-лог **E21** + две строки в таблице решений. Отчёт пересобран: `01_Report.pdf`, 49 страниц.

Коммиты: `e1ffb2f` (портрет), `003d929` (даты и пометка о деплое).

## Чтобы фото появилось на сайте

Залейте в `htdocs` по FTP или через файловый менеджер:

- `kz/index.html`, `ru/index.html`, `en/index.html`
- `assets/css/style.css`
- `assets/img/portrait.jpg` (новый файл)
- удалить `assets/img/avatar.svg` (не обязательна, но он больше не используется)

После загрузки скажите — пересниму скриншоты для `docs/evidence/` и обновлю приложение C отчёта, чтобы они совпадали с живым сайтом.

## До дедлайна остаётся

1. **Force HTTPS** в панели InfinityFree (или правило в `.htaccess` из `docs/06_Launch.md` §7).
2. **`03_AI_Evidence.pdf`** — нужны полные тексты ответов минимум по шести обменам; промпты и разбор уже есть в `docs/ai/AI_LOG.md`.
3. TC-18, часть «другой человек» — по-прежнему PARTIAL.

---

## Summary

10 exchanges, 18,483 characters of assistant text.
The assistant wrote the site's generator, the three language versions,
the documentation and the tests in this session; the author supplied
the requirements, the personal data, the project links and the photo,
and reviewed the result on the live site. The division of work and the
review decisions are recorded in `docs/ai/AI_LOG.md`.
