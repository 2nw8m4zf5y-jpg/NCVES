# EDIT NCVES — единый журнал аудиторских замечаний и инженерных исправлений

**Document ID:** NCVES-EDIT-REGISTER-001  
**Revision:** 0.1.0  
**Status:** ACTIVE WORKING REGISTER / OWNER-DIRECTED  
**Normative effect:** NONE — operational coordination record only  
**Project:** NCVES Universal Research and Verification System  
**Canonical NCVES path:** `research/PH00/EDIT_NCVES.md`  
**Documents mirror path:** `ncves отчеты/исследования/PH00/EDIT_NCVES.md`  
**Baseline NCVES branch:** `engineering/ncves-ph00-layer00-rev050-20261226`  
**Baseline NCVES HEAD:** `4980a3a7bbd8d41b7e70221d6e6d2265a7812afe`  
**Baseline Documents branch:** `engineering/ncves-ph00-layer00-rev050-20261226`  
**Baseline Documents HEAD:** `84021ca31e9a51d1ba99d4b1eead3984cc6928a6`  
**Created:** 2027-01-01  
**Purpose:** Один общий, проверяемый список проблем, выявленных по ходу NCVES-аудитов и инженерной работы. Инженер использует его как рабочую очередь исправлений; аудитор независимо проверяет результат.

---

## 1. Назначение и границы

EDIT NCVES — единый операционный журнал выявленных проблем. В него добавляются:
- независимые аудиторские findings;
- инженерные дефекты, подтверждённые воспроизводимыми наблюдениями;
- проблемы доказательств, трассируемости, синхронизации, контрактов и тестов;
- блокеры и противоречия, которые препятствуют корректному завершению текущего пакета.

EDIT не является заменой:
- System Contract, Roadmap, Requirements Register, Owner Decision Register или иного нормативного документа;
- формального Defect Register и Corrective Action Records, когда они требуются мандатом;
- исходного аудиторского отчёта, матрицы, evidence или неизменяемой истории;
- решения владельца или независимого аудиторского вердикта.

Каждая запись EDIT должна ссылаться на исходный finding/дефект и доказательство. Если проблема требует формальной записи в другом реестре, инженер обязан создать или обновить соответствующую запись и добавить ссылку в EDIT. Отсутствие такой записи отмечается явно, а не скрывается.

## 2. Обязательные правила ведения

1. **Одна проблема — одна стабильная запись.** Использовать последовательные ID `NCVES-EDIT-0001`, `NCVES-EDIT-0002` и далее. ID не переиспользуются.
2. **Не удалять историю.** Исправления текста, статуса, приоритета или оценки добавляются в журнал изменений записи. Исходное наблюдение и исходное evidence сохраняются.
3. **Не объединять разные проблемы.** Дубли допускаются только после доказанного сравнения; запись-дубликат связывается с основной, но не удаляется.
4. **Не подменять finding.** Инженер не вправе переписывать исходный аудиторский вывод, исходную цитату, severity или audit disposition. Он добавляет свою remediation response и доказательства.
5. **Не закрывать самопроверкой.** Инженер может установить только `ENGINEERING_FIXED / RETEST_REQUIRED`. `AUDITOR_VERIFIED` и `CLOSED` устанавливает независимый аудитор после проверки точного исправленного SHA.
6. **Не менять нормативную базу ради PASS.** Запрещено ослаблять требования, Oracle, знаменатель, критерии, менять Owner disposition или переписывать старое evidence ради закрытия.
7. **Не делать массовую замену без индивидуального основания.** Для mapping, classification и traceability каждый объект/пара получает собственное основание.
8. **Фиксировать неизвестное честно.** Если источник, история, критерий или доказательство недоступны, использовать `UNKNOWN`, `NOT ESTABLISHED` или `BLOCKED`, а не догадку.
9. **Синхронизировать копии.** Каждое изменение EDIT и мандата сохраняется в NCVES и Documents на разрешённых рабочих ветках. После записи выполняется точный read-back и сверка Git blob SHA.
10. **Не менять защищённые ветки.** Этот журнал не разрешает main/merge, PR, release, deployment, нормативную активацию или изменения защищённых baseline.

## 3. Жизненный цикл записи

Допустимые статусы:

| Статус | Значение | Кто устанавливает |
|---|---|---|
| `OPEN` | Проблема зарегистрирована, исправление не подтверждено | Auditor / Engineer |
| `ENGINEERING_IN_PROGRESS` | Инженер выполняет анализ или исправление | Engineer |
| `ENGINEERING_FIXED / RETEST_REQUIRED` | Инженер представил исправление и evidence; аудит ещё не пройден | Engineer |
| `AUDITOR_RETEST_IN_PROGRESS` | Независимая повторная проверка начата | Auditor |
| `AUDITOR_VERIFIED` | Исправление прошло критерии независимой проверки | Auditor |
| `CLOSED` | Все критерии закрытия выполнены, остаточные зависимости разрешены | Auditor |
| `BLOCKED` | Есть конкретный внешний/технический/доказательный блокер | Engineer / Auditor |
| `WAITING_OWNER` | Требуется решение или полномочие владельца | Engineer / Auditor |
| `DEFERRED_BY_OWNER` | Владелец явно разрешил отложить; решение и риск указаны | Owner decision, записывает Auditor |
| `DUPLICATE` | Доказан дубликат; указан основной EDIT ID | Auditor |
| `NOT_APPLICABLE` | Доказано, что запись не относится к NCVES scope | Auditor; при необходимости Owner |

`ENGINEERING_FIXED` не означает `AUDITOR_VERIFIED`. Отсутствие повторной проверки означает, что проблема остаётся открытой.

## 4. Обязательная структура каждой записи

Каждая запись содержит:
- EDIT ID и исходный Finding/Defect ID;
- название, дату обнаружения и автора/роль;
- severity и приоритет;
- точный источник: repository, branch, commit SHA, path, blob SHA, строка/ID/JSON Pointer;
- точное описание наблюдаемого факта и отдельное описание вывода;
- нарушенное требование/критерий/контракт либо пометку `UNDERSPECIFIED`;
- ожидаемое поведение;
- затронутые элементы и зависимости;
- конкретные критерии исправления;
- конкретные критерии повторной проверки;
- Engineering status и Auditor disposition раздельно;
- ссылки на исправленные файлы, commit SHA, blob SHA, тесты, raw outputs и evidence;
- остаточные риски, блокеры и Owner decisions;
- append-only журнал изменений статуса.

Не допускается статус `CLOSED` без точного исправленного SHA, доказательств, успешного retest и проверки затронутых зависимостей.

## 5. Разделение ответственности

### Engineer
- анализирует каждую открытую запись;
- исправляет только в пределах утверждённых полномочий;
- сохраняет исходные доказательства и создаёт remediation delta;
- добавляет точные пути, commit/blob SHAs, команды, тесты и raw outputs;
- обновляет только инженерные поля/события записи;
- передаёт исправление аудитору;
- не изменяет аудиторскую оценку и не закрывает finding.

### Independent Auditor
- добавляет собственные findings с точным источником и воспроизводимыми основаниями;
- независимо проверяет каждое представленное исправление на exact SHA;
- проверяет критерии, Oracle, регрессии, зависимости и полноту evidence;
- изменяет только аудиторские поля/disposition;
- закрывает finding только после выполнения всех критериев;
- не реализует исправления и не подменяет инженера.

### Owner
- принимает решения, зарезервированные за владельцем;
- утверждает нормативные изменения и допустимые остаточные риски;
- не обязан подтверждать рутинные технические шаги, уже разрешённые активным мандатом.

## 6. Приоритет

- **CRITICAL:** риск безопасности, целостности evidence, ложного PASS, повреждения данных или нарушения полномочий.
- **HIGH:** блокирует обязательный gate, аудит, корректность или downstream work.
- **MEDIUM:** существенная неполнота, противоречие, слабая воспроизводимость или трассируемость.
- **LOW:** ограниченное улучшение без текущего блокирующего эффекта.

Сначала выполняются CRITICAL, затем HIGH, затем MEDIUM и LOW с учётом зависимостей. Приоритет не заменяет severity исходного finding.

---

## 7. Зарегистрированные проблемы

### NCVES-EDIT-0001 — Неполное индивидуальное доказательство проверки 776 candidate pairs

- **Source finding:** `NCVES-FND003-AUD-001`
- **Severity:** HIGH
- **Status:** OPEN
- **Workstream:** FND-003 / PH-00
- **Baseline:** NCVES `engineering/ncves-ph00-layer00-rev050-20261226` @ `4980a3a7bbd8d41b7e70221d6e6d2265a7812afe`
- **Observed:** В scope 104 требований и 776 уникальных requirement–WI pairs. Для 303 пар найдены durable pair-level classification rows; для 354 пар найдены только aggregate batch counts; для 119 пар не найдено индивидуального или aggregate classification evidence. Следовательно, 473/776 пар не имеют durable individual classification evidence.
- **Required correction:** Выполнить и сохранить индивидуальную проверку всех 776 пар. Для каждой пары зафиксировать исходное требование, WI, версию/источник, classification, rationale, evidence и uncertainty. Не распределять aggregate counts по отдельным парам задним числом.
- **Acceptance / retest:** 776/776 уникальных пар учтены ровно один раз; нет необоснованных пропусков/дубликатов; каждый статус подтверждён источниками; aggregate-only и unclaimed статусы устранены только реальными индивидуальными записями либо явно обоснованы как UNKNOWN/BLOCKED.
- **Engineer action:** Создать полный pair-level successor matrix и evidence package; сохранить прежние матрицы неизменными.
- **Auditor action:** Независимо проверить полноту 776 пар и выборочно/полностью оспорить классификации; не закрывать до полного обязательного scope.

### NCVES-EDIT-0002 — Отсутствует индивидуальное обоснование для каждой mapping pair

- **Source finding:** `NCVES-FND003-AUD-002`
- **Severity:** HIGH
- **Status:** OPEN
- **Observed:** В текущих матрицах отсутствует достаточная pair-specific rationale/evidence для каждой пары. Само присутствие WI ID рядом с SYS ID не доказывает соответствие.
- **Required correction:** Для каждой пары записать, какие конкретные обязательства требования покрываются WI; какие не покрываются; почему mapping является DIRECT/PARTIAL/NO DIRECT SIGNAL; на какие точные acceptance criteria/specification sections опирается оценка. Если WI acceptance criteria недоступны, semantic sufficiency = UNKNOWN / NOT ESTABLISHED.
- **Acceptance / retest:** Ни одна пара не обоснована только общим шаблоном, названием фазы или повторением ID; rationale проверяема и привязана к exact source.
- **Engineer action:** Добавить индивидуальные основания и ссылки, не менять Owner dispositions и не делать массовую замену mappings.
- **Auditor action:** Проверить каждую rationale против исходного SYS requirement и WI source.

### NCVES-EDIT-0003 — Не восстановлена построчная change-control history для 104 требований

- **Source finding:** `NCVES-FND003-AUD-003`
- **Severity:** HIGH
- **Status:** OPEN
- **Observed:** Для 104 change-history fields зафиксировано `PENDING_CHANGE_CONTROL_RECORD`. Первичный Requirements Register уже содержал candidate WI assignments; исходные batch reports не устанавливают происхождение назначений построчно.
- **Required correction:** Восстановить историю только из реальных commit/blob/authoritative records: кто/когда/на каком основании добавил или изменил каждую связь. Для невосстановимых записей сохранить `UNKNOWN / NOT RECOVERABLE` и подготовить требуемое Owner disposition; не создавать фиктивную историю.
- **Acceptance / retest:** 104/104 change-history fields имеют доказанную provenance либо явно зарегистрированное unresolved disposition; каждый commit и источник доступны по точному SHA.
- **Engineer action:** Провести per-requirement history reconstruction и связать доказательства.
- **Auditor action:** Проверить происхождение, completeness и отсутствие backdating/retroactive inference.

### NCVES-EDIT-0004 — Не разрешена baseline attribution для 27 later-WI references

- **Source finding:** `NCVES-FND003-AUD-004`
- **Severity:** MEDIUM
- **Status:** OPEN / UNKNOWN
- **Observed:** 27 later-WI references включают 10 B08 pairs с PH04-WI006 и 17 B11 pairs с PH08-WI007. Оба WI отсутствуют в Roadmap Rev1.0.0 и присутствуют в Rev1.2.0. Initial Requirements Register commit уже содержал эти references, но 104 pending change-history records не доказывают row-specific authorization/rationale.
- **Required correction:** Для каждой из 27 пар восстановить точную последовательность baseline/version, момент появления WI и assignment, применимую authority/decision и индивидуальное основание. Не объявлять ссылки автоматически ошибочными только из-за отсутствия в Rev1.0.0; не считать их автоматически разрешёнными только потому, что Rev1.2.0 существовал.
- **Acceptance / retest:** 27/27 имеют source-backed attribution или явный unresolved Owner decision; исходные версии Roadmap не переписываются.
- **Engineer action:** Подготовить per-row attribution table и evidence.
- **Auditor action:** Проверить каждую запись и любые выводы о baseline.

### NCVES-EDIT-0005 — Противоречивая классификация SYS-078 × PH04-WI006

- **Source finding:** `NCVES-FND003-AUD-005`
- **Severity:** MEDIUM
- **Status:** OPEN
- **Observed:** Для одной и той же пары SYS-078 × PH04-WI006 обнаружены противоречащие друг другу title-level classifications в разных review artifacts.
- **Required correction:** Установить точные строки/версии двух артефактов, зафиксировать расхождение, проверить исходный SYS requirement и WI source, подготовить одну доказательную successor disposition. Старые конфликтующие записи сохранить.
- **Acceptance / retest:** Конфликт объяснён и устранён в новом versioned artifact; exact source and rationale independently reproduce the final classification; история не уничтожена.
- **Engineer action:** Подготовить linked correction/reconciliation record.
- **Auditor action:** Независимо воспроизвести итоговую оценку.

### NCVES-EDIT-0006 — Общие rationale templates вместо индивидуальных оснований в 286 строках

- **Source finding:** `NCVES-FND003-AUD-006`
- **Severity:** MEDIUM
- **Status:** OPEN
- **Observed:** 286 row occurrences в B05–B08 и B13 используют только 15 уникальных rationale templates: B05 — 3; B06 — 3; B07 — 4; B08 — 3; B13 — 2. Повторяемый шаблон сам по себе не доказывает, что конкретная пара проверена по конкретному требованию.
- **Required correction:** Заменить generic rationale на pair-specific rationale с указанием конкретных obligation fragments, WI acceptance criteria, coverage gaps и evidence. Если одинаковый вывод действительно применим к нескольким парам, каждая запись всё равно должна содержать собственную проверяемую привязку.
- **Acceptance / retest:** Все 286 pair rows содержат индивидуально проверяемое обоснование; шаблон не используется как единственное основание.
- **Engineer action:** Выпустить successor matrices/review records, не переписывая historical matrices.
- **Auditor action:** Проверить индивидуальную специфичность и воспроизводимость rationale.

### NCVES-EDIT-0007 — Шесть title-level classifications не воспроизводятся по exact requirement/WI titles

- **Source finding:** `NCVES-FND003-AUD-007`
- **Severity:** MEDIUM
- **Status:** OPEN
- **Observed:** Независимый title-only rubric выявил шесть конкретных counterexamples. Это аудиторские challenge findings, не утверждённые изменения mapping:
  1. B05: SYS-040 × PH01-WI004 — Engineer PARTIAL; Auditor NO DIRECT. Требование о фиксации acquisition failures; title WI говорит о source change/stale-evidence detection, но не выражает recording acquisition failures.
  2. B05: SYS-045 × PH06-WI002 — Engineer DIRECT; Auditor PARTIAL. Требование включает transformations (extraction/OCR/translation/normalization/summaries) и metadata; title WI явно говорит provenance/hashes/timestamps/custody/source references, но не transformations.
  3. B05: SYS-048 × PH11-WI005 — Engineer DIRECT; Auditor PARTIAL. Требование охватывает permissions, terms, confidentiality, law and license; title WI покрывает secret handling/retention/export/deletion, но не весь scope.
  4. B06: SYS-049 × PH02-WI001 — Engineer DIRECT; Auditor PARTIAL. Требование различает source statement, interpretation and derived requirement; title WI “Define domain-neutral entity model” не выражает эти различия.
  5. B07: SYS-064 × PH03-WI006 — Engineer PARTIAL; Auditor NO DIRECT. Требование сохраняет original source identifiers as metadata; WI title про collision/stability/round-trip tests не показывает это обязательство.
  6. B08: SYS-078 × PH04-WI006 — Engineer PARTIAL; Auditor NO DIRECT. Требование включает bounded retries, failure classification, recovery/escalation outcomes; WI title о finite work packages/scheduling/capacity/safe parallelism не выражает retry/failure/recovery.
- **Required correction:** Для каждой из шести пар проверить полные доступные SYS/WI specifications, а не только title. Engineer может представить pair-specific rebuttal, если детальные acceptance criteria действительно покрывают спорное обязательство; иначе скорректировать classification в successor artifact с сохранением старого evidence.
- **Acceptance / retest:** Все шесть пар имеют source-backed, individually reproducible disposition; title-only limitations явно обозначены; semantic sufficiency не утверждается без детальных WI criteria.
- **Engineer action:** Подготовить шесть отдельных обоснований/исправлений; не применять одну массовую замену classification.
- **Auditor action:** Независимо проверить все шесть пар по exact successor SHA и полным источникам.

---

## 8. Общие критерии закрытия FND-003

FND-003 не закрывается только из-за обновления EDIT или создания исправленных файлов. Необходимы:
1. индивидуальная проверка всех 776 requirement–WI pairs;
2. проверка semantic relevance, necessity и sufficiency каждой пары; отсутствие детальных WI criteria отмечается UNKNOWN / NOT ESTABLISHED;
3. полная reconciliation всех 104 change-history records;
4. row-specific reconciliation всех 27 later-WI references;
5. разрешение конфликта SYS-078 × PH04-WI006;
6. устранение generic rationale в 286 строках;
7. независимый retest всех представленных исправлений и затронутых зависимостей;
8. сохранение Owner Decision ODR-REQ-002 Option B без самовольной смены disposition;
9. точные commit/blob SHAs, evidence manifests и read-back в обеих рабочих копиях;
10. отдельный итоговый аудиторский вердикт. Engineering completion не равно audit acceptance.

Текущая исходная позиция: **FND-003 INCOMPLETE / OPEN**. PH-00 остаётся IN_PROGRESS / NOT ACCEPTED; Gate-00 OPEN; Gate-08 NOT STARTED / OPEN / NOT ACCEPTED; PH-01 NOT AUTHORIZED.

## 9. Формат новых записей

Новые проблемы добавляются в раздел 7 с первым свободным `NCVES-EDIT-NNNN` ID. Для каждой записи обязательны все поля раздела 4. Приоритетные проблемы добавляются сразу после обнаружения, не откладывая до конца аудита.

Для каждой записи вести append-only журнал:

| UTC timestamp | Actor | Previous status | New status | Change / rationale | Evidence / exact SHA |
|---|---|---|---|---|---|
| 2027-01-01 | Auditor | — | OPEN | Initial FND-003 findings registered | Baseline SHA above; source findings AUD-001…AUD-007 |

## 10. История документа

- Rev0.1.0 — initial owner-directed working register; captures FND-003 audit findings AUD-001…AUD-007. Does not close or alter any source finding.
- Next revisions — append new findings, engineering remediation events, auditor retests and verified closure evidence without deleting historical content.

**End of EDIT NCVES.**
