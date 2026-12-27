<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-dark.svg">
  <img alt="InfiniteZero：让 AI 走向数据，而不是让数据走向 AI。一个开放的联邦学习协议，由 Ethereum 上的智能合约协调。" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-light.svg" width="100%">
</picture>
<sub>本页面在 AI 辅助下由<a href="https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md">英文版</a>翻译而来。欢迎母语人士指正。</sub>

<p align="center">
<b><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">试用 DevNet</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">参与贡献</a> · <a href="https://t.me/+h46VS3AnO384ZGI8">加入聊天</a> · <a href="https://giveth.io/project/infinitezero-network">支持我们</a></b>
</p>

<p align="center">
<img alt="构建于 Ethereum" src="https://img.shields.io/badge/Built%20on-Ethereum-3C3C3D?style=flat&logo=ethereum&logoColor=white">
<img alt="许可证：Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-blue?style=flat">
<img alt="创立于牛津大学" src="https://img.shields.io/badge/Founded%20at-University%20of%20Oxford-002147?style=flat">
<img alt="由 4 大洲的贡献者共同构建" src="https://img.shields.io/badge/Built%20by-contributors%20on%204%20continents-2E7D32?style=flat">
</p>

> 互联网共享了信息。\
> 开源共享了代码。\
> **InfiniteZero 共享学习，而非数据。**

<details>
<summary>阅读其他语言版本</summary>

[English](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md) · [العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Русский](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ru.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md)

</details>

## 工作原理

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-dark.svg">
  <img alt="一轮训练的流程：模型所有者开启一轮，客户端在自己的数据上训练并发送模型更新，审计者为每个更新打分，聚合者将通过审核的更新合并到共享模型中，共享模型再返回给客户端进行下一轮。Ethereum 上的智能合约持有质押并记录每一轮。" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-light.svg" width="100%">
</picture>
</p>

- **训练在数据所在之处进行。** 只有模型更新会离开设备；原始数据从不离开。
- **结果没有单一的把关者。** 质押的验证者检查并合并每一个更新，作弊的验证者可能会失去质押。
- **公开记录。** 代码和每一轮的链上记录对所有人开放。

## 当前进展

> **我们的第一轮 DevNet 2.0 训练正在进行中。** 2026 年 12 月，九个聚合者、九个审计者和九个客户端在贡献者自己的机器（包括一台 Raspberry Pi 5）上运行，开始共同训练一个共享模型。早期本地模型的得分为 92% 至 95%。

- **DevNet 1.0 已上线**，运行在 Optimism Sepolia 测试网络上，仅使用测试代币。可能会出现 bug 和重置。
- **隐私保护仍在开发中。** 目前模型更新是公开的；加密和差分隐私正在公开设计中。
- **下一步：** 仅限受邀的首批成员，然后是公开测试网，最后是主网。

**加入首批成员。** DevNet 2.0 上线后，我们将邀请约十名验证者与我们一起运行网络。想获得其中一个名额？[请在首批成员的 issue 中告诉我们](https://github.com/InfiniteZeroFoundation/DevNet/issues/423)。

## 开始使用

<table>
<tr>
<td width="33%" valign="top"><b>使用</b><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">运行节点</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md">训练模型</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md">接入应用</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md">带来社区</a></td>
<td width="33%" valign="top"><b>了解</b><br>
<a href="https://github.com/InfiniteZeroFoundation/White-Paper">白皮书</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation">文档</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md">路线图</a></td>
<td width="33%" valign="top"><b>加入</b><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">适合新手的 issue</a><br>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md">贡献指南</a><br>
<a href="https://t.me/+h46VS3AnO384ZGI8">Telegram</a> · <a href="https://signal.group/#CjQKICVqJ0Ri3KGCZOsf8A3dhmg8GC_vc1MBmBrq0JV7lIr6EhBCOwElVHvE0swjO8kSk7ky">Signal</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/discussions">讨论区</a><br>
<a href="https://giveth.io/project/infinitezero-network">在 Giveth 上支持我们</a></td>
</tr>
</table>

<p>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors"><img alt="贡献者" src="https://img.shields.io/github/contributors/InfiniteZeroFoundation/DevNet?style=flat&label=contributors"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22"><img alt="适合新手的 issue" src="https://img.shields.io/github/issues/InfiniteZeroFoundation/DevNet/good%20first%20issue?style=flat&label=good%20first%20issues"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/commits/develop"><img alt="最近一次提交" src="https://img.shields.io/github/last-commit/InfiniteZeroFoundation/DevNet/develop?style=flat&label=last%20commit"></a>
</p>

## 谁在构建

一个由四大洲的研究人员和开发者组成的开放社区。Abraham Nash 在牛津大学攻读计算机科学博士学位期间撰写了[白皮书](https://github.com/InfiniteZeroFoundation/White-Paper)。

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

<sub><b>支持方：</b><a href="https://www.edgecity.live">Edge&nbsp;City</a> (SHIFT&nbsp;Grants)、Cosmos&nbsp;Institute · <b>成员：</b>Foresight AI&nbsp;Node · <b>介绍方：</b>Berkeley RDI&nbsp;Summit、DRC</sub>

谢谢。

<sub>InfiniteZero 曾名为 DIN，代码中仍可见到这个名字。联系方式：[abrahamnash@protonmail.com](mailto:abrahamnash@protonmail.com) · Apache-2.0</sub>
