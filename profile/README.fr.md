<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-dark.svg">
  <img alt="InfiniteZero : amener l'IA aux données, et non les données à l'IA. Un protocole ouvert d'apprentissage fédéré, coordonné par des contrats intelligents sur Ethereum." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-light.svg" width="100%">
</picture>
<sub>Cette page a été traduite de la <a href="https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md">version anglaise</a> avec l'aide de l'IA. Les corrections de locuteurs natifs sont les bienvenues.</sub>

<p align="center">
<b><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Essayer le DevNet</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Contribuer</a> · <a href="https://t.me/+h46VS3AnO384ZGI8">Rejoindre la discussion</a> · <a href="https://giveth.io/project/infinitezero-network">Soutenir</a></b>
</p>

<p align="center">
<img alt="Construit sur Ethereum" src="https://img.shields.io/badge/Built%20on-Ethereum-3C3C3D?style=flat&logo=ethereum&logoColor=white">
<img alt="Licence : Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-blue?style=flat">
<img alt="Fondé à l'University of Oxford" src="https://img.shields.io/badge/Founded%20at-University%20of%20Oxford-002147?style=flat">
<img alt="Développé par des contributeurs sur 4 continents" src="https://img.shields.io/badge/Built%20by-contributors%20on%204%20continents-2E7D32?style=flat">
</p>

> Internet a partagé l'information.\
> L'open source a partagé le code.\
> **InfiniteZero partage l'apprentissage, pas les données.**

<details>
<summary>Lire dans d'autres langues</summary>

[English](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md) · [العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Русский](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ru.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

## Comment ça marche

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-dark.svg">
  <img alt="Déroulement d'un cycle d'entraînement : un propriétaire de modèle ouvre un cycle, les clients entraînent le modèle sur leurs propres données et envoient des mises à jour, les auditeurs notent chaque mise à jour, les agrégateurs combinent celles qui sont approuvées dans le modèle partagé, qui retourne aux clients pour le cycle suivant. Des contrats intelligents sur Ethereum détiennent les mises en jeu et enregistrent chaque cycle." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-light.svg" width="100%">
</picture>
</p>

- **L'entraînement a lieu là où se trouvent les données.** Seules les mises à jour du modèle quittent l'appareil ; les données brutes, jamais.
- **Aucun gardien unique des résultats.** Des validateurs ayant mis des jetons en jeu vérifient et combinent chaque mise à jour, et les validateurs qui trichent peuvent perdre leur mise.
- **Registre public.** Le code et l'enregistrement on-chain de chaque cycle sont accessibles à tous.

## Où nous en sommes

> **Notre premier cycle DevNet 2.0 est en cours.** En décembre 2026, neuf agrégateurs, neuf auditeurs et neuf clients, fonctionnant sur les propres machines des contributeurs, dont un Raspberry Pi 5, ont commencé à entraîner ensemble un modèle partagé. Les premiers modèles locaux ont obtenu des scores de 92 à 95 %.

- **DevNet 1.0 est en ligne** sur le réseau de test Optimism Sepolia, uniquement avec des jetons de test. Attendez-vous à des bugs et à des réinitialisations.
- **La confidentialité est encore en chantier.** Les mises à jour du modèle sont publiques aujourd'hui ; le chiffrement et la confidentialité différentielle sont conçus de manière ouverte.
- **Prochaines étapes :** une cohorte sur invitation, puis un testnet public, puis le mainnet.

**Rejoignez la première cohorte.** Dès le lancement de DevNet 2.0, nous inviterons une dizaine de validateurs à faire fonctionner le réseau avec nous. Vous voulez une place ? [Dites-le-nous dans l'issue de la cohorte](https://github.com/InfiniteZeroFoundation/DevNet/issues/423).

## Pour commencer

<table>
<tr>
<td width="33%" valign="top"><b>L'utiliser</b><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Faire tourner un nœud</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md">Entraîner un modèle</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md">Connecter une application</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md">Amener une communauté</a></td>
<td width="33%" valign="top"><b>Le comprendre</b><br>
<a href="https://github.com/InfiniteZeroFoundation/White-Paper">Livre blanc</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation">Documentation</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md">Feuille de route</a></td>
<td width="33%" valign="top"><b>Y participer</b><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Premières issues accessibles</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md">Guide de contribution</a><br>
<a href="https://t.me/+h46VS3AnO384ZGI8">Telegram</a> · <a href="https://signal.group/#CjQKICVqJ0Ri3KGCZOsf8A3dhmg8GC_vc1MBmBrq0JV7lIr6EhBCOwElVHvE0swjO8kSk7ky">Signal</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/discussions">Discussions</a><br>
<a href="https://giveth.io/project/infinitezero-network">Soutenir sur Giveth</a></td>
</tr>
</table>

<p>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors"><img alt="Contributeurs" src="https://img.shields.io/github/contributors/InfiniteZeroFoundation/DevNet?style=flat&label=contributors"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22"><img alt="Premières issues accessibles" src="https://img.shields.io/github/issues/InfiniteZeroFoundation/DevNet/good%20first%20issue?style=flat&label=good%20first%20issues"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/commits/develop"><img alt="Dernier commit" src="https://img.shields.io/github/last-commit/InfiniteZeroFoundation/DevNet/develop?style=flat&label=last%20commit"></a>
</p>

## Qui le construit

Une communauté ouverte de chercheurs et de développeurs sur quatre continents. Abraham Nash a écrit le [livre blanc](https://github.com/InfiniteZeroFoundation/White-Paper) pendant son doctorat en informatique à l'Université d'Oxford.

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

<sub><b>Avec le soutien de :</b> <a href="https://www.edgecity.live">Edge&nbsp;City</a> (SHIFT&nbsp;Grants) et Cosmos&nbsp;Institute · <b>Membre de :</b> Foresight AI&nbsp;Node · <b>Présenté par :</b> Berkeley RDI&nbsp;Summit et DRC</sub>

Merci.

<sub>InfiniteZero s'appelait auparavant DIN ; ce nom apparaît encore dans le code. Contact : [abrahamnash@protonmail.com](mailto:abrahamnash@protonmail.com) · Apache-2.0</sub>
