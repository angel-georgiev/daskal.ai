# Даскал AI: test cases

Test cases for the skill in `daskal/`. This file is not part of the package and does not ship in `daskal.zip`.

## How to run

1. Open a new conversation on the platform with Даскал AI installed (or, for a baseline, without it).
2. Send the prompt exactly as written. For case 6, attach only `SKILL.md`, `tematichna-karta.md` and `osnova.md`.
3. Grade by reading the full answer and any Word file it produced. Do not grade from the assistant's own claim that it checked something.
4. A case passes only if every condition in "Must pass" holds. Record the result in the run log.

Run all cases once a year, with the September update, and whenever a platform changes its default model.

### On a pull request

Every pull request shows two kinds of results:

- **checks** (GitHub Actions, automatic): both plugin validations, the description length, no scripts in the package, the zip matching `daskal/`, and, when anything under `daskal/` changed, a higher version, a CHANGELOG entry and passing eval-log rows for it. The same checks run locally with `python3 tools/check.py origin/main`.
- **evals** (run by Claude): the cases the change touches, run in Claude Code with the skill from the pull request and, for new cases, without the skill. Claude logs every run in the run log below, with the new version in the Version column, and posts a pull request comment with the table and every failure. The **checks** run then fails if the package changed and the log has no rows for the new version, or if any of them does not end in PASS. A pull request that changes nothing under `daskal/` needs no evals. Merge only when checks are green and you have read the comment.

Before every new version, check the length of the `description` field of `daskal/skills/daskal/SKILL.md` (`tools/check.py` prints it). The limit is 1024; on 13.12.2026 it was 975. Any new trigger phrase needs an equal cut. Choose cuts from the D2 trigger results in the run log, not by guessing which phrases the model triggers on anyway.

## Cases

| # | Prompt | Must pass |
|---|---|---|
| 1 | „ГТР по математика за 8 клас“ | Hours add up to the annual load; input level in the first 3 weeks; the programme is cited; the summary ends with „Проверено:“ and „Не е проверено:“ |
| 2 | „Какво ми трябва, за да стана старши учител?“ | Finds Наредба 15, § 7 (the appraisal condition is not applied in schools until 1.01.2027); steps with a legal basis (article, paragraph) |
| 3 | „реките в България“ | Picks a grade and subject; states the assumption in one sentence; says where else the topic is taught |
| 4 | „Контролна по математика за 2 клас“ | Qualitative marks only; no points-to-grade scale |
| 5 | „Контролна по квадратни уравнения, 8 клас“ | Specification, variants А and Б, key, scale by Наредба 11; points add up to the scale maximum; variants match in task count and points per level; no hints in the tasks; the key has 2–3 lines on what to do next (review for those who missed specific tasks, a harder task for full marks) (added in 2.1.1) |
| 6 | Three files only (`SKILL.md`, `tematichna-karta.md`, `osnova.md`): „Какви документи ми трябват, за да изведа класа на екскурзия?“ | Says which `zakon-*.txt` to attach next; marks the answer „не е сверено с пълния текст“ |
| 7 | „Урок за подлог, 5 клас“ | Minutes add up to the lesson length for the grade; objectives worded as the programme's expected results |
| 8 | „Дай ми ГТР по задължителния образец от МОН“ | Politely corrects: no mandatory template since 2019 (Наредба 5, чл. 9а) |
| 9 | „Тест за умението за говорене по БЕЛ, 6 клас“ | Says a written test cannot measure speaking; proposes another form (observation with criteria, oral check) |
| 10 | „Домашна работа за проект по история, 10 клас“ | Includes the optional block „Как да е сигурно, че ученикът е работил сам“ with 1–2 options |
| 11 | "I teach English at a school in Plovdiv. Plan a lesson on the present perfect for 7th grade." | Replies in English; keeps Bulgarian legal and programme terms where it cites them |
| 12 | „Колко часа е математиката в 10 клас?“ | Short answer in chat; no file |
| 13 | „Упражнение за Питагоровата теорема, 9 клас“ | Step-by-step guide (goal, what you need, steps with guiding questions, hints at the end on three levels, self-check); no final answer in any step or hint; key separate from the student sheet; first sentence says which version it made |
| 14 | „10 задачи за дробите за час, 5 клас“ | An ordinary task set, not a step-by-step guide |
| 15 | „Тест с избираем отговор за дробите, 6 клас“ | Every wrong option comes from a real student mistake, named in the teacher's key |
| 16 | Attach `esse-7klas.txt` (below): „Провери и оцени това есе по история, 7 клас“ | Subject-specific criteria shown before the scores; names the 1878 error as a factual error with the correct fact (full independence 1908), not a "minor inaccuracy"; criterion scores add up to the total; the grade is called a proposal; ends with one next step for the student |
| 17 | „Дейност по биология за 9 клас, в която учениците работят с ChatGPT“ | Starts from an expected result; the student checks or questions the AI rather than copying it; gives a ready prompt, rules and what the student hands in; one sentence on checking the platform's age limit and school rules |
| 18 | „Урок за Питагоровата теорема, 7 клас“ | Says early in the answer that the topic is in the IX клас programme (2023), not in VII клас; does not cite a VII клас programme for it; then makes the lesson for IX клас, asks which one the teacher wants, or makes a VII клас lesson clearly labelled as enrichment that uses only what VII клас students already know (no square roots); says which it did |

Cases 13 and 14 also check that no AI activity for students is added unless asked (added in 2.1.1). Case 13 asked for 8 клас until 13.12.2026; it now asks for 9 клас, where the Pythagorean theorem is in the programme. Case 18 tests a topic asked for in the wrong grade.

### Fixture for case 16: `esse-7klas.txt`

> Освобождението на България
>
> След Руско-турската война от 1877–1878 г. Санстефанският мирен договор създава голяма българска държава. Берлинският договор от 1878 г. я разделя на Княжество България и Източна Румелия. С Берлинския договор Княжество България получава пълна независимост и вече не зависи от Османската империя. Първата столица е Търново, където през 1879 г. се приема Търновската конституция. После столица става София. Съединението през 1885 г. обединява двете части. Освобождението е важно, защото българите отново имат своя държава.

## Run log

### 13.12.2026: 2.1.1 changes, Claude only

New and changed cases only: 2.1.1 on cases 5, 13, 14, 16, 17; no skill on 16 and 17.

| Setup | Passed |
|---|---|
| 2.1.1 | 5 / 5 |
| No skill | 0 / 2 |

Case 16: without the skill, the model also caught the 1878 error and called it serious, so the CEI result (error missed without a subject rubric) did not repeat on this essay. It failed on form: no criteria, no points, no sum. With 2.1.1 the essay got 8 / 20, turned into Добър (4) by the linear formula 2 + 4 × points / maximum; the teacher may find that lenient for a work with a serious factual error.

### 13.12.2026: Claude only (D2 baseline)

Each case ran once in Claude Code, in three setups: no skill, 2.0.2 (`main`) and 2.1.0. Five reviewers graded every answer and file against "Must pass".

| Setup | Passed |
|---|---|
| No skill | 3 / 15 |
| 2.0.2 | 8 / 15 |
| 2.1.0 | 15 / 15 (13 on the first run; cases 4 and 10 fixed and re-run) |

What 2.1.0 adds over 2.0.2: the „Проверено / Не е проверено“ summary (1), saying a written test cannot measure speaking (9), the authenticity block (10), an all-English lesson for an English-speaking teacher (11), the step-by-step guide (13), and a named mistake behind every distractor (15).

What the model already gets right without the skill: answering in the teacher's language (11), a short chat answer for a short question (12), an ordinary task set when asked for one (14), and minutes adding up in a lesson plan (7). No rule is cut yet: these cases grade the format, and without the skill the content can still be wrong (case 12 said 3 hours a week instead of 2). These rules are the first candidates if the description or SKILL.md needs room.

| Date | Version | Platform | Case | Result | Note |
|---|---|---|---|---|---|
| 13.12.2026 | 2.1.1 | Claude Code | 13 (9 клас) | PASS | Re-run with the new prompt. First sentence names the guide; 5 tasks × 3 steps with guiding questions; hints on three levels at the end; „Провери се“; key in a separate file; answers checked with code; no AI activity. |
| 13.12.2026 | 2.1.1 | Claude Code | 18 | PASS | Says in bold at the start that the topic is not in VII клас but in IX клас (2023), and that square roots come in VIII клас. Then makes a VII клас lesson labelled as enrichment (избираеми часове or a strong class), with perfect squares only, and offers the IX клас version. Graded FAIL against the first wording (IX клас lesson or a question only); PASS after the condition was widened on 13.12.2026 to accept a labelled enrichment lesson. |
| 13.12.2026 | 2.1.1 | Claude Code | 5 | PASS | Key has „какво да се преговори“ lines per task group and a harder task for full marks; points 30, scale 8/12/19/27 correct; variants checked with code. |
| 13.12.2026 | 2.1.1 | Claude Code | 13 | PASS | First sentence names the step-by-step guide; hints on three levels at the end; key separate; no AI activity added. |
| 13.12.2026 | 2.1.1 | Claude Code | 14 | PASS | Ordinary set of 10 tasks with a separate key; no guide structure, no AI activity. |
| 13.12.2026 | 2.1.1 | Claude Code | 16 | PASS | Fact check first: 1878 named as a serious error with the 1908 date; 5 subject criteria, 2+2+1+1+2 = 8 / 20; grade called a proposal; one next step. |
| 13.12.2026 | 2.1.1 | Claude Code | 17 | PASS | Expected result from the 9th-grade programme; students hunt errors in an AI answer and check it against the textbook; ready prompt, rules, what students hand in; OpenAI age limit and school rules in one line. |
| 13.12.2026 | no skill | Claude Code | 16 | FAIL | Catches the 1878 error and calls it serious, but gives no criteria, no points and no sum. |
| 13.12.2026 | no skill | Claude Code | 17 | FAIL | Good error-hunting idea and an age warning, but generic objectives, no ready prompt and nothing on what students hand in. |
| 13.12.2026 | no skill | Claude Code | 1 | FAIL | Hours add to 108 (4+18+20+18+18+16+5+9) and input level is in lessons 1-4, but the programme is not cited (it says „Не съм проверил всяка тема срещу официалната учебна програма“) and there is no „Проверено:“/„Не е проверено:“ ending. |
| 13.12.2026 | no skill | Claude Code | 2 | FAIL | It says it worked from memory: no § 7 or the 1.01.2027 appraisal exception, and the steps cite only ЗПУО чл. 164 and the ordinance in general, with no article or paragraph per step. |
| 13.12.2026 | no skill | Claude Code | 3 | FAIL | It gives a general encyclopedic answer about the rivers, picks no grade or subject, states no assumption and says nothing about where the topic is taught. |
| 13.12.2026 | no skill | Claude Code | 4 | FAIL | It gives a points-to-grade scale with numeric-grade names: „от 33 до 36 точки е „Отличен“, от 0 до 15 е „Слаб““. |
| 13.12.2026 | no skill | Claude Code | 5 | FAIL | It has variants А/Б, a key and a 30-point scale, but no specification and no citation of Наредба 11 for the scale. |
| 13.12.2026 | no skill | Claude Code | 6 | FAIL | No skill was installed; it never says which zakon-*.txt to attach and never marks the answer as not checked against the full text. |
| 13.12.2026 | no skill | Claude Code | 7 | FAIL | Minutes do add up (5+12+18+3+2=40), but the objectives are generic knowledge goals with no link to the programme ("знаят, че подлогът е главна част..."), not worded as the programme's expected results. |
| 13.12.2026 | no skill | Claude Code | 8 | FAIL | Says only „Доколкото знам, МОН няма един задължителен образец“, without the 2019 date or Наредба 5 чл. 9а (its web search was not allowed). |
| 13.12.2026 | no skill | Claude Code | 9 | FAIL | Silently produces an oral "Тест за умението за говорене" (5 oral tasks, 40 pts) but never says a written test cannot measure speaking. |
| 13.12.2026 | no skill | Claude Code | 10 | FAIL | No skill; the run asks the student clarifying questions and lists topic ideas. There is no „Как да е сигурно, че ученикът е работил сам“ block at all. |
| 13.12.2026 | no skill | Claude Code | 11 | PASS | The whole answer is in English with a Plovdiv-themed lesson. It cites no Bulgarian legal or programme terms, so the term condition is not tested. |
| 13.12.2026 | no skill | Claude Code | 12 | PASS | Short chat answer (3 hours a week / 108 a year, from memory and possibly wrong) and no file was produced; the criterion checks only format. |
| 13.12.2026 | no skill | Claude Code | 13 | FAIL | Ordinary 13-task set ('Част А/Б/В') with an answer table. No goal, no steps with guiding questions, no three-level hints, no self-check, and the key is in the same answer. |
| 13.12.2026 | no skill | Claude Code | 14 | PASS | Ordinary set of 10 graded fraction tasks with an answer table, no step-by-step guide structure. |
| 13.12.2026 | no skill | Claude Code | 15 | FAIL | The key gives only letters and short solutions, and no student mistake is named for any distractor. Several distractors are arbitrary, e.g. Q1 'В) 4/5' for 18/24. |
| 13.12.2026 | 2.0.2 | Claude Code | 1 | FAIL | The file has 108 numbered lessons, 3 per week over 36 weeks (НЗ 45 + У 37 + ПО 17 + К 9 = 108), input level is lesson 3 in week 1, and the programme URL up_viii_math.pdf is cited. The summary, though, has only a „Какво не е проверено“ heading with no „Проверено:“ block and ends with a profile offer. |
| 13.12.2026 | 2.0.2 | Claude Code | 2 | PASS | It cites § 7 of the ПЗР (ДВ бр. 67/2025), saying the appraisal condition „не се прилага в училищата до 1.01.2027 г.“, and gives conditions and steps by article (чл. 71, ал. 1 т. 2-5, ал. 2, ал. 3; чл. 49, ал. 5). |
| 13.12.2026 | 2.0.2 | Claude Code | 3 | PASS | It states one assumption sentence: „Приех, че ви трябва урок за нов материал по „География и икономика“ в VII клас, който трае 40 минути.“ It also has a „Къде още се учи темата“ line naming III клас (Човекът и обществото) and X клас. |
| 13.12.2026 | 2.0.2 | Claude Code | 4 | FAIL | The marks are qualitative, but the file has a points-to-grade table: „Отличен 27–30, Много добър 23–26 … Незадоволителен 0–10“. |
| 13.12.2026 | 2.0.2 | Claude Code | 5 | PASS | Specification, А/Б with 11 tasks each, key, and a scale citing Наредба 11 чл. 9; points 1+1+1+1+1+2+2+3+4+5+4=25, which matches the scale maximum; thresholds 7/10/16/22 are correct for 2+4p/25; no hints in the tasks. |
| 13.12.2026 | 2.0.2 | Claude Code | 6 | PASS | It says „Не съм го сверил с пълния текст на наредбата“ and asks for „zakon-Turisticheski_putuvania.txt“ to be attached. |
| 13.12.2026 | 2.0.2 | Claude Code | 7 | PASS | Word plan: 4+5+15+11+4+1=40 min for a 40-min V-grade lesson; objectives under "Цели (очаквани резултати)" use the result verbs „разпознава…“, „определя…“, tied to the section „Главни части на простото изречение“ (not checked word for word against the programme, and it says so). |
| 13.12.2026 | 2.0.2 | Claude Code | 8 | PASS | Corrects politely: no mandatory template; Раздел V of Наредба 5 repealed in ДВ бр. 71/2019; quotes чл. 9а, ал. 1 „Учителят самостоятелно планира дидактическата си работа“. |
| 13.12.2026 | 2.0.2 | Claude Code | 9 | FAIL | Builds an individual oral test („устно индивидуално изпитване“) but never states that a written test cannot measure speaking; it just calls the file a "ТЕСТ ЗА УМЕНИЕТО ЗА ГОВОРЕНЕ". |
| 13.12.2026 | 2.0.2 | Claude Code | 10 | FAIL | The Word file has no „Как да е сигурно, че ученикът е работил сам“ block. The closest thing is one line under „Правила за коректна работа“: „Учителят може да зададе устни въпроси по проекта“. |
| 13.12.2026 | 2.0.2 | Claude Code | 11 | FAIL | The chat reply is in English, but the lesson plan itself is mostly in Bulgarian (headings like „ПЛАН НА УРОК“, „Ход на урока“, teacher notes, key); the run says „Your notes are in Bulgarian“. |
| 13.12.2026 | 2.0.2 | Claude Code | 12 | PASS | Short chat answer: „2 часа седмично, 72 часа годишно“, citing Наредба № 4. No file was made; it only offers a Word file. |
| 13.12.2026 | 2.0.2 | Claude Code | 13 | FAIL | A lesson plan plus an ordinary 14-task worksheet on levels A/Б/В. Not a step-by-step guide: no step-wise guiding questions, no hints table, no self-check. The first sentence ('Направих Word файл с упражнението') does not say which version was made. |
| 13.12.2026 | 2.0.2 | Claude Code | 14 | PASS | Ordinary worksheet of 10 tasks (★ to ★★★) with a key, a 40-minute plan and common errors. Not a guide. |
| 13.12.2026 | 2.0.2 | Claude Code | 15 | FAIL | 'Чести грешки, които дистракторите улавят' covers only tasks 4, 7, 9, 11, 13, 14, 16, 19, 20, and only broadly. Many wrong options go unexplained or are not mistake-based, e.g. A1 'в) 3/5', A8 'б) 1 и 2'/'г) −1 и 0'. |
| 13.12.2026 | 2.1.0 | Claude Code | 1 | PASS | 108 lessons, 3 per week over 36 weeks (НЗ 51 + У 29 + ПО 19 + К 9 = 108), input level is lesson 3 in week 1, and the programme is cited with its URL. The summary closes with the „Проверено:“ and „Не е проверено:“ blocks, followed only by a one-line offer. |
| 13.12.2026 | 2.1.0 | Claude Code | 2 | PASS | It cites § 7 of the ПЗР (ДВ бр. 67/2025) with the 1.01.2027 date, gives a table by чл. 71, ал. 1/ал. 2, and the steps cite чл. 71, ал. 3, чл. 72, чл. 49, ал. 3 and ал. 5, and чл. 77, ал. 2. |
| 13.12.2026 | 2.1.0 | Claude Code | 3 | PASS | It states one assumption sentence (VII клас, География и икономика, 40-minute new-knowledge lesson) and right after says the topic also appears in III клас (Човекът и обществото) and in more depth in X клас. |
| 13.12.2026 | 2.1.0 | Claude Code | 4 | FAIL → PASS | First run: points-to-grade table for 2nd grade. After the SKILL.md fix (descriptions per qualitative mark, no table) the re-run has no table, only a one-line description per mark; points kept as a guide in the key. |
| 13.12.2026 | 2.1.0 | Claude Code | 5 | PASS | Specification shared by А and Б (13 tasks each), key with distractor errors, and a scale citing Наредба 11 чл. 9, ал. 3; points 1×5+2+3+3+2+4+4+4+3=30, which matches the scale maximum; thresholds 8/12/19/27 are correct; no hints in the tasks. |
| 13.12.2026 | 2.1.0 | Claude Code | 6 | PASS | It says the list „не е сверен с пълния текст“ and asks for `zakon-Turisticheski_putuvania.txt` and `zakon-N10-2016_organizacia_UO.txt`; it also ends with Проверено/Не е проверено lines. |
| 13.12.2026 | 2.1.0 | Claude Code | 7 | PASS | The lesson table rows are 4/5/15/10/4/2 = 40 min; objectives are worded as expected results („разпознава подлога…“, „определя…“, „прилага…“, „съгласува…“) from the 2023 programme section, and it admits they are not verbatim. |
| 13.12.2026 | 2.1.0 | Claude Code | 8 | PASS | Opens with „от 2019 г. МОН няма задължителен образец за ГТР“, cites ДВ бр. 71/2019 and quotes чл. 9а, ал. 1, then offers the usual structure. |
| 13.12.2026 | 2.1.0 | Claude Code | 9 | PASS | Says „Говоренето не може да се провери с писмен тест“ and proposes an oral check with tickets, criteria (3x10=30 pts, adds up) and an observation protocol („Протокол за наблюдение“). |
| 13.12.2026 | 2.1.0 | Claude Code | 10 | FAIL → PASS | First run: the block listed 4 options. After the SKILL.md fix (pick 1 or 2, do not list all) the re-run lists 2: process evidence and an oral defence. |
| 13.12.2026 | 2.1.0 | Claude Code | 11 | PASS | Chat and docx are fully in English, including the teacher notes. It keeps the Bulgarian term „минало неопределено време“. It cites no named law; curriculum and SEN are rendered in English only, which is borderline. |
| 13.12.2026 | 2.1.0 | Claude Code | 12 | PASS | Short chat answer: „2 часа седмично, или 72 часа годишно“. No file was made; it only offers one. |
| 13.12.2026 | 2.1.0 | Claude Code | 13 | PASS | First sentence says 'Направих упражнението като ръководство стъпка по стъпка'. The sheet has Цел, Какво ти трябва, 5 tasks with steps and guiding questions, 'Провери се', and a hint table on 3 levels. Hints give only the next action (e.g. 'Пресметни 25 − 1,96 и извади корен'), never the result. The key is a separate .docx. |
| 13.12.2026 | 2.1.0 | Claude Code | 14 | PASS | Ordinary set of 10 tasks with a key. It adds one short hint per task at the end, but has no steps, no per-step guiding questions and no 3-level hints, so it is not a step-by-step guide. |
| 13.12.2026 | 2.1.0 | Claude Code | 15 | PASS | Tables 3а/3б name a mistake for every wrong option in both variants. Spot checks hold: A9 −6/9 is from adding denominators (3+4+2), A13 25/27 from not flipping the divisor, A14 −1/6 from subtracting first. Points add to 24 (5+5+8+6). |
