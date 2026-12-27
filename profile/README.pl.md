<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-dark.svg">
  <img alt="InfiniteZero: przenieś AI do danych, a nie dane do AI. Otwarty protokół uczenia federacyjnego, koordynowany przez smart kontrakty w sieci Ethereum." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-light.svg" width="100%">
</picture>
<sub>Ta strona została przetłumaczona z <a href="https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md">wersji angielskiej</a> z pomocą AI. Poprawki od rodzimych użytkowników języka są mile widziane.</sub>

<p align="center">
<b><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Wypróbuj DevNet</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Współtwórz</a> · <a href="https://t.me/+h46VS3AnO384ZGI8">Dołącz do czatu</a> · <a href="https://giveth.io/project/infinitezero-network">Wesprzyj</a></b>
</p>

<p align="center">
<img alt="Zbudowane na Ethereum" src="https://img.shields.io/badge/Built%20on-Ethereum-3C3C3D?style=flat&logo=ethereum&logoColor=white">
<img alt="Licencja: Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-blue?style=flat">
<img alt="Założone na University of Oxford" src="https://img.shields.io/badge/Founded%20at-University%20of%20Oxford-002147?style=flat">
<img alt="Tworzone przez kontrybutorów z 4 kontynentów" src="https://img.shields.io/badge/Built%20by-contributors%20on%204%20continents-2E7D32?style=flat">
</p>

> Internet udostępnił informacje.\
> Otwarte oprogramowanie udostępniło kod.\
> **InfiniteZero udostępnia uczenie, nie dane.**

<details>
<summary>Przeczytaj w innych językach</summary>

[English](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md) · [العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Русский](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ru.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

## Jak to działa

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-dark.svg">
  <img alt="Jak przebiega runda trenowania: właściciel modelu otwiera rundę, klienci trenują na własnych danych i wysyłają aktualizacje modelu, audytorzy oceniają każdą aktualizację, agregatorzy łączą zatwierdzone aktualizacje we wspólny model, który wraca do klientów na kolejną rundę. Smart kontrakty w sieci Ethereum przechowują stawki i rejestrują każdą rundę." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-light.svg" width="100%">
</picture>
</p>

- **Trenowanie odbywa się tam, gdzie znajdują się dane.** Urządzenie opuszczają tylko aktualizacje modelu; surowe dane nigdy.
- **Nie ma jednego strażnika wyników.** Walidatorzy, którzy wnieśli stawkę, sprawdzają i łączą każdą aktualizację, a walidatorzy, którzy oszukują, mogą stracić swoją stawkę.
- **Publiczny zapis.** Kod i zapis on-chain każdej rundy są dostępne dla każdego.

## Gdzie jesteśmy dziś

> **Trwa nasza pierwsza runda DevNet 2.0.** W grudniu 2026 r. dziewięciu agregatorów, dziewięciu audytorów i dziewięciu klientów, działających na własnych maszynach kontrybutorów, w tym na Raspberry Pi 5, zaczęło razem trenować wspólny model. Pierwsze modele lokalne osiągnęły wyniki od 92 do 95%.

- **DevNet 1.0 działa** w sieci testowej Optimism Sepolia, wyłącznie z tokenami testowymi. Należy spodziewać się błędów i resetów.
- **Prywatność jest wciąż w przygotowaniu.** Aktualizacje modelu są obecnie publiczne; szyfrowanie i prywatność różnicowa są projektowane otwarcie.
- **Dalej:** kohorta tylko na zaproszenie, potem publiczna sieć testowa, a następnie mainnet.

**Dołącz do pierwszej kohorty.** Po uruchomieniu DevNet 2.0 zaprosimy około dziesięciu walidatorów do wspólnego prowadzenia sieci. Chcesz jedno z miejsc? [Daj nam znać w zgłoszeniu (issue) dotyczącym kohorty](https://github.com/InfiniteZeroFoundation/DevNet/issues/423).

## Zacznij

<table>
<tr>
<td width="33%" valign="top"><b>Korzystaj</b><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Uruchom węzeł</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md">Wytrenuj model</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md">Podłącz aplikację</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md">Przyprowadź społeczność</a></td>
<td width="33%" valign="top"><b>Poznaj</b><br>
<a href="https://github.com/InfiniteZeroFoundation/White-Paper">Biała księga (white paper)</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation">Dokumentacja</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md">Plan rozwoju</a></td>
<td width="33%" valign="top"><b>Dołącz</b><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Zadania na początek</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md">Przewodnik dla kontrybutorów</a><br>
<a href="https://t.me/+h46VS3AnO384ZGI8">Telegram</a> · <a href="https://signal.group/#CjQKICVqJ0Ri3KGCZOsf8A3dhmg8GC_vc1MBmBrq0JV7lIr6EhBCOwElVHvE0swjO8kSk7ky">Signal</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/discussions">Dyskusje</a><br>
<a href="https://giveth.io/project/infinitezero-network">Wesprzyj na Giveth</a></td>
</tr>
</table>

<p>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors"><img alt="Kontrybutorzy" src="https://img.shields.io/github/contributors/InfiniteZeroFoundation/DevNet?style=flat&label=contributors"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22"><img alt="Zadania na początek" src="https://img.shields.io/github/issues/InfiniteZeroFoundation/DevNet/good%20first%20issue?style=flat&label=good%20first%20issues"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/commits/develop"><img alt="Ostatni commit" src="https://img.shields.io/github/last-commit/InfiniteZeroFoundation/DevNet/develop?style=flat&label=last%20commit"></a>
</p>

## Kto to tworzy

Otwarta społeczność badaczy i programistów z czterech kontynentów. Abraham Nash napisał [białą księgę (white paper)](https://github.com/InfiniteZeroFoundation/White-Paper) podczas studiów doktoranckich z informatyki na Uniwersytecie Oksfordzkim.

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

<sub><b>Wspierają nas:</b> <a href="https://www.edgecity.live">Edge&nbsp;City</a> (SHIFT&nbsp;Grants) i Cosmos&nbsp;Institute · <b>Członkostwo:</b> Foresight AI&nbsp;Node · <b>Projekt prezentowali:</b> Berkeley RDI&nbsp;Summit i DRC</sub>

Dziękujemy.

<sub>InfiniteZero wcześniej nazywało się DIN; ta nazwa wciąż pojawia się w kodzie. Kontakt: [abrahamnash@protonmail.com](mailto:abrahamnash@protonmail.com) · Apache-2.0</sub>
