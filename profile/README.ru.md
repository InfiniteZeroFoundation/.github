<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/hero-dark.svg">
  <img alt="Infinitezero: ИИ к данным, а не данные к ИИ." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/hero-light.svg" width="100%">
</picture>
</p>

<sub>Эта страница переведена с <a href="https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md">английской версии</a> с помощью ИИ. Будем рады исправлениям от носителей языка.</sub>

Infinitezero — это сеть с открытым исходным кодом, где люди вместе обучают ИИ, каждый на своих данных. В итоге получается модель, созданная вместе, и никому не нужно отдавать свои данные.

<sub><b>Работает в тестовой сети</b> · Обновления модели пока публичны · <a href="#где-мы-сейчас">Где мы сейчас</a></sub>

**[Сайт](https://infinitezero.network)** &nbsp;·&nbsp; **[С&nbsp;чего&nbsp;начать](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md)** &nbsp;·&nbsp; **[Документация](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/README.md)** &nbsp;·&nbsp; **[Белая&nbsp;книга](https://github.com/InfiniteZeroFoundation/White-Paper)** &nbsp;·&nbsp; **[Задачи&nbsp;для&nbsp;новичков](https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)**

<p>
<a href="https://www.edgecity.live"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-row-dark.png"><img alt="Edge City" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-row-light.png" height="44" align="absmiddle"></picture></a>&nbsp;Edge&nbsp;City&emsp;&emsp;
<a href="https://www.cosmos-institute.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-row-dark.png"><img alt="Cosmos Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-row-light.png" height="44" align="absmiddle"></picture></a>&emsp;&emsp;
<a href="https://foresight.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-row-dark.png"><img alt="Foresight Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-row-light.png" height="44" align="absmiddle"></picture></a><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-row-dark.png"><img alt="UC Berkeley Center for Responsible, Decentralized Intelligence" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-row-light.png" height="44" align="absmiddle"></picture>&emsp;&emsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-row-dark.png"><img alt="Decentralization Research Center" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-row-light.png" height="44" align="absmiddle"></picture>
</p>

<sub><b><a href="https://github.com/InfiniteZeroFoundation/White-Paper">Белая книга</a></b> написана во время обучения на PhD в Оксфордском университете · <b>При поддержке:</b> <a href="https://www.edgecity.live">Edge&nbsp;City</a> (SHIFT&nbsp;Grants) и Cosmos&nbsp;Institute · <b>Участник:</b> Foresight AI&nbsp;Node · <b>Проект представляли:</b> Berkeley RDI&nbsp;Summit и DRC</sub>

## Как это работает

Допустим, группа людей хочет получить ИИ, который читает рукописный текст, но никто не хочет отдавать свои записи.

1. **Старт.** Владелец модели публикует начальную модель и открывает раунд.
2. **Обучение.** Компьютер каждого участника улучшает её на его собственных записях. Записи остаются на месте, отправляется только обновление модели.
3. **Проверка.** Аудиторы тестируют каждое обновление и отсеивают те, что не прошли проверку.
4. **Объединение.** Агрегаторы объединяют остальные в новую общую модель, готовую к следующему раунду.

В итоге у группы есть модель, которую она создала вместе, а каждая запись по-прежнему там, где была.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/round-dark.svg">
  <img alt="Один раунд, изображённый в виде круга с четырьмя пронумерованными шагами. 1, Старт: владелец модели открывает раунд. 2, Обучение: участники обучают модель на своих данных. 3, Проверка: аудиторы оценивают каждое обновление. 4, Объединение: агрегаторы объединяют прошедшие проверку. Каждый раунд записывается публично." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/round-light.svg" width="430">
</picture>
</p>

Владелец модели открывает и закрывает каждый шаг. Смарт-контракты следят за соблюдением правил и записывают каждый раунд в публичный блокчейн. Пока обновления модели публичны.

**А теперь представьте тысячи таких кругов по всему миру.** Ноутбук в Лагосе, трактор в Аргентине, школьный класс в Карачи, робот-пылесос в Торонто. Каждый понемногу учился бы там, где находится, и передавал бы усвоенное дальше.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/world-dark.svg">
  <img alt="Глобус, усыпанный множеством маленьких кругов, каждый из которых обозначает один раунд обучения; круги соединены тонкими линиями. В центре нет ни одного круга. Изображение показывает, к чему движется сеть, а не то, кто управляет ею сегодня." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/world-light.svg" width="480">
</picture>
</p>

Об интернете не задумываешься. Он просто есть, где-то на фоне. Мы стремимся к тому, чтобы таким же стало обучение, везде, где люди захотят присоединиться. Сегодня это небольшая тестовая сеть, раунды в которой открывают вручную.

**Для разработчиков:** тот же раунд в версии `dincli` для разработки. Рукописные цифры (MNIST) — пример, проверенный от начала до конца.

| Шаг | Кто | Команда | Что отправляется |
|:--|:--|:--|:--|
| **Обучение** | Участник | `dincli client train-lms` | Пока ничего |
| **Отправка** | Участник | `dincli client submit-lm` | Обновление в IPFS, его идентификатор контента в блокчейн |
| **Проверка** | Аудитор | `dincli auditor lms-evaluation evaluate` | Запечатанная оценка, которую раскрывают позже |
| **Объединение** | Агрегатор | `dincli aggregator aggregate-t1`, затем `aggregate-t2` | Объединённая модель в IPFS, запечатанный идентификатор контента в блокчейн |

Каждой команде также нужен ID модели. «Проверка» и «Объединение» записывают результаты в блокчейн, только если добавить `--submit`. См. [пошаговое руководство](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/getting-started.md).

## Из чего это сделано

| Часть | Что она делает |
|:--|:--|
| **Контракты** | Solidity, протестированы с помощью Foundry. Стейкинг, аудит, агрегация и комиссии. |
| **`dincli`** | Инструмент командной строки на Python для каждой роли в сети. |
| **Сервисы модели** | Используйте свой код на Python для обучения, оценки и агрегации. |
| **IPFS** | Хранит модели и обновления. В блокчейн записываются их идентификаторы контента. |

## Быстрый старт

Нужен Python 3.12 или новее.

```bash
git clone https://github.com/InfiniteZeroFoundation/DevNet
cd DevNet
pip install -e .
dincli --help
```

Так устанавливается версия для разработки. Чтобы присоединиться к действующей тестовой сети, следуйте руководству [«С чего начать»](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md). Чтобы работать над контрактами, см. [настройку среды разработки](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/DEVELOPMENT_SETUP.md).

## Где мы сейчас

- **Работает:** тестовая сеть на Optimism Sepolia, только с тестовыми токенами. Возможны ошибки и сбросы.
- **Блокчейн:** мы начинаем с Ethereum, в его сети Optimism. Цель — работать с любым публичным блокчейном, который не контролирует какая-либо одна сторона.
- **Идёт сейчас:** первый раунд следующей версии, на собственных компьютерах участников с декабря 2026 года.
- **Пока не приватно:** сегодня обновления модели публичны. Шифрование и дифференциальная приватность ещё проектируются.
- **Далее:** когорта примерно из десяти валидаторов по приглашениям, затем публичная тестовая сеть, затем основная сеть (mainnet). [Дорожная карта](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md)

## Примите участие

<table>
<tbody><tr>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md"><b>Обучайте на своём компьютере</b></a><br>Залог не нужен.</td>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation"><b>Запустите валидатор</b></a><br>Аудиторы и агрегаторы вносят залог и могут потерять его, если жульничают.</td>
</tr></tbody>
<tbody><tr>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/issues/423"><b>Запустите модель</b></a><br>Попроситесь в первую когорту.</td>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md"><b>Внесите вклад в код</b></a><br>Прочитайте руководство для контрибьюторов.</td>
</tr></tbody>
</table>

[Что&nbsp;можно&nbsp;обучать](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md) · [Подключить&nbsp;приложение](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md) · [Привести&nbsp;сообщество](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md) · [Обсуждения](https://github.com/InfiniteZeroFoundation/DevNet/discussions) · [Giveth](https://giveth.io/project/infinitezero-network)

## Кто его создаёт

Присоединяйтесь к [открытому сообществу](https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors) на четырёх континентах. Abraham Nash написал [белую книгу (white paper)](https://github.com/InfiniteZeroFoundation/White-Paper) во время обучения на PhD по информатике в Оксфордском университете.

<p>
  <a href="https://github.com/umeradl"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/umeradl.png" width="64" height="64" alt="umeradl" /></a>
  <a href="https://github.com/robertocarlous"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/robertocarlous.png" width="64" height="64" alt="robertocarlous" /></a>
  <a href="https://github.com/Santiagocetran"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/Santiagocetran.png" width="64" height="64" alt="Santiagocetran" /></a>
  <a href="https://github.com/Abidoyesimze"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/Abidoyesimze.png" width="64" height="64" alt="Abidoyesimze" /></a>
  <a href="https://github.com/abrahamnash"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/abrahamnash.png" width="64" height="64" alt="abrahamnash" /></a>
  <a href="https://github.com/cargopete"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/cargopete.png" width="64" height="64" alt="cargopete" /></a>
  <a href="https://github.com/walkonwayvs"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/walkonwayvs.png" width="64" height="64" alt="walkonwayvs" /></a>
  <a href="https://github.com/sharmis-tp"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/sharmis-tp.png" width="64" height="64" alt="sharmis-tp" /></a>
  <a href="https://github.com/0xzoz"><img src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/avatars/0xzoz.png" width="64" height="64" alt="0xzoz" /></a>
</p>

<details>
<summary>Читать на других языках</summary>

[English](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md) · [العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

<sub>Раньше проект назывался DIN. В коде участники называются clients. [hello@infinitezero.network](mailto:hello@infinitezero.network) · Apache-2.0</sub>
