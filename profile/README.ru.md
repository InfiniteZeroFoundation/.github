<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-dark.svg">
  <img alt="InfiniteZero: несите ИИ к данным, а не данные к ИИ. Открытый протокол федеративного обучения, координируемый смарт-контрактами в Ethereum." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-light.svg" width="100%">
</picture>
<sub>Эта страница переведена с <a href="https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md">английской версии</a> с помощью ИИ. Будем рады исправлениям от носителей языка.</sub>

<p align="center">
<b><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Попробовать DevNet</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Внести вклад</a> · <a href="https://t.me/+h46VS3AnO384ZGI8">Присоединиться к чату</a> · <a href="https://giveth.io/project/infinitezero-network">Поддержать</a></b>
</p>

<p align="center">
<img alt="Построено на Ethereum" src="https://img.shields.io/badge/Built%20on-Ethereum-3C3C3D?style=flat&logo=ethereum&logoColor=white">
<img alt="Лицензия: Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-blue?style=flat">
<img alt="Основано в University of Oxford" src="https://img.shields.io/badge/Founded%20at-University%20of%20Oxford-002147?style=flat">
<img alt="Создано участниками на 4 континентах" src="https://img.shields.io/badge/Built%20by-contributors%20on%204%20continents-2E7D32?style=flat">
</p>

> Интернет сделал общей информацию.\
> Открытый исходный код сделал общим код.\
> **InfiniteZero делает общим обучение, а не данные.**

<details>
<summary>Читать на других языках</summary>

[English](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md) · [العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

## Как это работает

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-dark.svg">
  <img alt="Как проходит раунд обучения: владелец модели открывает раунд, клиенты обучают модель на собственных данных и отправляют обновления модели, аудиторы оценивают каждое обновление, агрегаторы объединяют одобренные обновления в общую модель, которая возвращается к клиентам для следующего раунда. Смарт-контракты в Ethereum хранят залоги и фиксируют каждый раунд." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-light.svg" width="100%">
</picture>
</p>

- **Обучение происходит там, где находятся данные.** Устройство покидают только обновления модели; исходные данные — никогда.
- **Нет единого привратника, решающего судьбу результатов.** Валидаторы, внёсшие залог, проверяют и объединяют каждое обновление, а валидаторы, которые жульничают, могут лишиться своего залога.
- **Публичная запись.** Код и ончейн-запись каждого раунда открыты для всех.

## Где мы сейчас

> **Идёт наш первый раунд DevNet 2.0.** В декабре 2026 года девять агрегаторов, девять аудиторов и девять клиентов, работающих на собственных машинах участников, включая Raspberry Pi 5, начали вместе обучать общую модель. Первые локальные модели показали результат от 92 до 95%.

- **DevNet 1.0 работает** в тестовой сети Optimism Sepolia, только с тестовыми токенами. Возможны ошибки и сбросы.
- **Работа над приватностью продолжается.** Сейчас обновления модели публичны; шифрование и дифференциальная приватность разрабатываются открыто.
- **Далее:** когорта по приглашениям, затем публичная тестовая сеть, затем основная сеть (mainnet).

**Присоединяйтесь к первой когорте.** После запуска DevNet 2.0 мы пригласим около десяти валидаторов, чтобы вместе с нами поддерживать работу сети. Хотите получить одно из мест? [Сообщите нам в issue о когорте](https://github.com/InfiniteZeroFoundation/DevNet/issues/423).

## С чего начать

<table>
<tr>
<td width="33%" valign="top"><b>Используйте</b><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Запустить узел</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md">Обучить модель</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md">Подключить приложение</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md">Привести сообщество</a></td>
<td width="33%" valign="top"><b>Изучайте</b><br>
<a href="https://github.com/InfiniteZeroFoundation/White-Paper">Белая книга (White paper)</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation">Документация</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md">Дорожная карта</a></td>
<td width="33%" valign="top"><b>Присоединяйтесь</b><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Задачи для новичков</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md">Руководство для участников</a><br>
<a href="https://t.me/+h46VS3AnO384ZGI8">Telegram</a> · <a href="https://signal.group/#CjQKICVqJ0Ri3KGCZOsf8A3dhmg8GC_vc1MBmBrq0JV7lIr6EhBCOwElVHvE0swjO8kSk7ky">Signal</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/discussions">Обсуждения</a><br>
<a href="https://giveth.io/project/infinitezero-network">Поддержать на Giveth</a></td>
</tr>
</table>

<p>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors"><img alt="Участники" src="https://img.shields.io/github/contributors/InfiniteZeroFoundation/DevNet?style=flat&label=contributors"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22"><img alt="Задачи для новичков" src="https://img.shields.io/github/issues/InfiniteZeroFoundation/DevNet/good%20first%20issue?style=flat&label=good%20first%20issues"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/commits/develop"><img alt="Последний коммит" src="https://img.shields.io/github/last-commit/InfiniteZeroFoundation/DevNet/develop?style=flat&label=last%20commit"></a>
</p>

## Кто его создаёт

Открытое сообщество исследователей и разработчиков на четырёх континентах. Abraham Nash написал [белую книгу (white paper)](https://github.com/InfiniteZeroFoundation/White-Paper) во время обучения на PhD по информатике в Оксфордском университете.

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

<sub><a href="https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors">All contributors →</a></sub>

<p>
<a href="https://www.edgecity.live"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-row-dark.png"><img alt="Edge City" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-row-light.png" height="52" align="absmiddle"></picture></a>&nbsp;&nbsp;&emsp;&emsp;
<a href="https://www.cosmos-institute.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-row-dark.png"><img alt="Cosmos Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-row-light.png" height="52" align="absmiddle"></picture></a>&nbsp;&nbsp;&emsp;&emsp;
<a href="https://foresight.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-row-dark.png"><img alt="Foresight Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-row-light.png" height="52" align="absmiddle"></picture></a>&nbsp;&nbsp;&emsp;&emsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-row-dark.png"><img alt="UC Berkeley Center for Responsible, Decentralized Intelligence" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-row-light.png" height="52" align="absmiddle"></picture>&nbsp;&nbsp;&emsp;&emsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-row-dark.png"><img alt="Decentralization Research Center" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-row-light.png" height="52" align="absmiddle"></picture>
</p>

<sub><b>При поддержке:</b> <a href="https://www.edgecity.live">Edge&nbsp;City</a> (SHIFT&nbsp;Grants) и Cosmos&nbsp;Institute · <b>Участник:</b> Foresight AI&nbsp;Node · <b>Проект представляли:</b> Berkeley RDI&nbsp;Summit и DRC</sub>

Спасибо.

<sub>Ранее InfiniteZero назывался DIN; это название до сих пор встречается в коде. Контакт: [abrahamnash@protonmail.com](mailto:abrahamnash@protonmail.com) · Apache-2.0</sub>
