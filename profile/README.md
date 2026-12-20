<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-dark.svg">
  <img alt="InfiniteZero: bring AI to the data, not the data to AI. An open protocol for federated learning, coordinated by smart contracts on Ethereum." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/banner-light.svg" width="100%">
</picture>

<p align="center">
<b><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Try the DevNet</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Contribute</a> · <a href="https://t.me/+h46VS3AnO384ZGI8">Join the chat</a> · <a href="https://giveth.io/project/infinitezero-network">Support</a></b>
</p>

<p align="center">
<img alt="Built on Ethereum" src="https://img.shields.io/badge/Built%20on-Ethereum-3C3C3D?style=flat&logo=ethereum&logoColor=white">
<img alt="License: Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-blue?style=flat">
<img alt="Founded at University of Oxford" src="https://img.shields.io/badge/Founded%20at-University%20of%20Oxford-002147?style=flat">
<img alt="Built by contributors on 4 continents" src="https://img.shields.io/badge/Built%20by-contributors%20on%204%20continents-2E7D32?style=flat">
</p>

> The internet shared information.\
> Open source shared code.\
> **InfiniteZero shares learning, not data.**

<details>
<summary>Read in 25 other languages</summary>

[العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Русский](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ru.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

## InfiniteZero at a glance

One network, one loop. A model owner opens a training round, clients train the shared model on their own data, staked validators check and combine the results, and smart contracts on Ethereum hold the stakes and record each round.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-dark.svg">
  <img alt="How a training round works: a model owner opens a round, clients train on their own data and send model updates, auditors score each update, aggregators combine the approved ones into the shared model, which goes back to clients for the next round. Smart contracts on Ethereum hold stakes and record each round." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/loop-light.svg" width="100%">
</picture>
</p>

- **Training happens where the data lives.** Only model updates leave the device; raw data never does.
- **No single gatekeeper for results.** Staked validators check and combine every update, and validators who cheat can lose their stake.
- **Public record.** The code and every round's on-chain record are open to anyone.

<sub>InfiniteZero was previously called DIN (Decentralized Intelligence Network), and that name still appears in the code. **DevNet** is the test network; **`dincli`** is the command-line tool.</sub>

## Why it matters

Most of the world's useful data sits at the edge: on phones, in clinics, on farms and in sensors. Today, using it means moving it to someone else's servers and trusting whoever runs them. Even federated learning usually relies on one central coordinator.

InfiniteZero puts that coordination in an open protocol, so a model can learn from data it never sees, and people can contribute without giving their data away.

| Where this could help | |
| :--- | :--- |
| **Health** | Models that learn from patients everywhere, not only those who can pay for premium care |
| **Agriculture** | AI that learns from farmers in every climate |
| **Education** | Tools that improve from students everywhere, not only in well-funded schools |
| **Energy** | Grids and devices that learn from every home and region |
| **Devices and robotics** | Machines that train together without handing control to a central operator |

We think AI that reflects all of humanity may need to be built with all of humanity. InfiniteZero is one open way to find out.

## Where we are today

- **DevNet 1.0 is live and experimental** on the Optimism Sepolia test network. It uses test tokens only, so nothing has real-money value. Expect bugs, changes and resets.
- **DevNet 2.0 is being tested live.** It adds the full economic layer (commit-reveal scoring, staking and slashing, fee routing). Our first candidate run began in December 2026, with nine aggregators, nine auditors and nine clients on participants' own machines, including a Raspberry Pi 5.
- **One tested example so far:** an MNIST image model runs end to end. Other model types are supported by design but not yet tested.
- **Privacy is still in progress.** Model updates are public today; encryption and differential privacy are being designed in the open.
- **Next:** an invite-only cohort, then a public testnet, then mainnet. No ICO and no VC allocation are planned; rewards are designed to go to the people who run the network.

[White paper](https://github.com/InfiniteZeroFoundation/White-Paper) · [Roadmap](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md) · [All documentation](https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation)

## Get involved

<table>
<tr>
<td width="33%" valign="top"><b>Run a node</b><br>Validate updates or join a training round on the test network.<br><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Getting started →</a></td>
<td width="33%" valign="top"><b>Train a model</b><br>Bring a model and a dataset, and train it across the network.<br><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md">What can I train? →</a></td>
<td width="33%" valign="top"><b>Connect an app</b><br>Let your users' devices take part as clients.<br><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md">Client onboarding →</a></td>
</tr>
<tr>
<td valign="top"><b>Bring a community</b><br>You have data and a problem worth solving together.<br><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md">Partner introduction →</a></td>
<td valign="top"><b>Contribute</b><br>Code, cryptography, research, docs, translation or community.<br><a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Good first issues →</a></td>
<td valign="top"><b>Talk to us</b><br><a href="https://t.me/+h46VS3AnO384ZGI8">Telegram</a> · <a href="https://signal.group/#CjQKICVqJ0Ri3KGCZOsf8A3dhmg8GC_vc1MBmBrq0JV7lIr6EhBCOwElVHvE0swjO8kSk7ky">Signal</a> · <a href="https://github.com/InfiniteZeroFoundation/DevNet/discussions">Discussions</a><br><a href="mailto:abrahamnash@protonmail.com">abrahamnash@protonmail.com</a></td>
</tr>
</table>

<p>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors"><img alt="Contributors" src="https://img.shields.io/github/contributors/InfiniteZeroFoundation/DevNet?style=flat&label=contributors"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22"><img alt="Good first issues" src="https://img.shields.io/github/issues/InfiniteZeroFoundation/DevNet/good%20first%20issue?style=flat&label=good%20first%20issues"></a>
<a href="https://github.com/InfiniteZeroFoundation/DevNet/commits/develop"><img alt="Last commit" src="https://img.shields.io/github/last-commit/InfiniteZeroFoundation/DevNet/develop?style=flat&label=last%20commit"></a>
</p>

New here? Read the [contributing guide](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md). **Support the work:** donations fund test infrastructure and contributor time. [Donate on Giveth](https://giveth.io/project/infinitezero-network), where donations are often matched.

## How we work

- **Open source.** Apache-2.0, built in public.
- **Decided in the open.** Proposals, decisions and call summaries live in [issues](https://github.com/InfiniteZeroFoundation/DevNet/issues) and [discussions](https://github.com/InfiniteZeroFoundation/DevNet/discussions).
- **Anyone can pick up an open issue.** You don't need permission to start.
- **Governance grows with the network.** The core team sets protocol parameters during testing; on-chain governance is planned after mainnet.

| The parts | | |
| :--- | :--- | :--- |
| **Protocol** | Smart contracts that run each round, hold stakes and record results | [DevNet](https://github.com/InfiniteZeroFoundation/DevNet) · [`foundry/`](https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/foundry) |
| **Tools** | `dincli` (command line) and `dind` (node daemon) | [Documentation](https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation) |
| **Research** | The white paper and open design notes | [White paper](https://github.com/InfiniteZeroFoundation/White-Paper) · [Design notes](https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Developer/design) |
| **Proposals** | How changes to the protocol are put forward | [Issues](https://github.com/InfiniteZeroFoundation/DevNet/issues) · [Discussions](https://github.com/InfiniteZeroFoundation/DevNet/discussions) · [DPP](https://github.com/InfiniteZeroFoundation/DIN-Protocol-Proposals-DPP) |

## Who builds it

An open community of researchers, developers and contributors on four continents. InfiniteZero began in the University of Oxford's Human-Centred Computing group and has grown well beyond it.

<a href="https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=InfiniteZeroFoundation/DevNet" alt="DevNet contributors" />
</a>

**Supported by** Edge City (SHIFT Grants), Cosmos Institute and Foresight Institute (AI Nodes). Thank you, and thanks also to the UC Berkeley RDI Summit and the Decentralized Research Center for featuring our work.

---

<p align="center"><sub>Apache-2.0 · Built in the open</sub></p>
