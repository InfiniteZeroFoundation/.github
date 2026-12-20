# InfiniteZero

<p align="center">
An open protocol for training shared AI models on data where it lives:<br>
federated learning coordinated by smart contracts on Ethereum.<br>
<b><i>Bring AI to the data, not the data to AI.</i></b>
</p>

<p align="center">
🧪 <a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md">Try the DevNet</a> · 🛠 <a href="https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22">Contribute</a> · 💬 <a href="https://t.me/+h46VS3AnO384ZGI8">Join the chat</a> · ❤️ <a href="https://giveth.io/project/infinitezero-network">Support</a>
</p>

<p align="center">
<img alt="Built on Ethereum" src="https://img.shields.io/badge/Built%20on-Ethereum-3C3C3D?style=flat&logo=ethereum&logoColor=white">
<img alt="License: Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-blue?style=flat">
<img alt="Founded at University of Oxford" src="https://img.shields.io/badge/Founded%20at-University%20of%20Oxford-002147?style=flat">
<img alt="Built by contributors on 4 continents" src="https://img.shields.io/badge/Built%20by-contributors%20on%204%20continents-2E7D32?style=flat">
</p>

> The internet connected everyone.\
> Open source let everyone build.\
> **InfiniteZero lets everyone teach.**

<details>
<summary>🌐 Read in 25 other languages</summary>

[العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Русский](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ru.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

## InfiniteZero at a glance

One network, one loop: people train a shared model on their own data, validators check and combine the results, and smart contracts on Ethereum keep everyone honest.

```mermaid
flowchart LR
    A["Data owners<br/>train on their own data"] -->|model updates| B["Auditors<br/>score each update"]
    B -->|approved updates| C["Aggregators<br/>combine them"]
    C --> D["Shared model"]
    D -->|next round| A
    E["Smart contracts on Ethereum<br/>run each round, hold stakes,<br/>record every step"] -.- A
    E -.- B
    E -.- C
```

- **Training happens where the data lives.** Only model updates leave the device; raw data never does.
- **No central coordinator.** Staked validators do the checking and combining, and validators who cheat can lose their stake.
- **Open by default.** The code, the models and the record of every round are public.

## Principles

- **Open source.** The code is Apache-2.0 and built in public.
- **Data stays where it lives.** We move models, not data.
- **Owned by the people who run it.** No ICO and no VC allocation. Tokens go to the people who run the network.
- **Decided in the open.** Proposals, decisions and call summaries live in public issues and discussions.
- **Runs on hardware people already have,** down to a Raspberry Pi.

## One project, many parts

| Part | What it is | Where |
| :--- | :--- | :--- |
| **Protocol** | The smart contracts that run each training round, hold stakes and record results | [DevNet](https://github.com/InfiniteZeroFoundation/DevNet) · [`foundry/`](https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/foundry) |
| **Network** | DevNet, the live test network on Optimism Sepolia | [Getting started](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md) |
| **Tools** | `dincli` (command line) and `dind` (node daemon) for running each role | [DevNet docs](https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation) |
| **Research** | The white paper and open design notes | [White paper](https://github.com/InfiniteZeroFoundation/White-Paper) · [Design notes](https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Developer/design) |
| **Proposals** | How changes to the protocol are put forward and agreed | [Issues](https://github.com/InfiniteZeroFoundation/DevNet/issues) and [discussions](https://github.com/InfiniteZeroFoundation/DevNet/discussions) · [Protocol proposals (DPP)](https://github.com/InfiniteZeroFoundation/DIN-Protocol-Proposals-DPP) |
| **People** | Everyone who builds, tests and runs it | [Contributors](https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors) · [Chat](https://t.me/+h46VS3AnO384ZGI8) |

## Where we are today

- **DevNet 1.0 is live and experimental** on the Optimism Sepolia test network. It uses test tokens only, so nothing has real-money value. Expect bugs, changes and resets.
- **DevNet 2.0 is being tested live.** It adds the full economic layer (commit-reveal scoring, staking and slashing, fee routing). Our first candidate run began in December 2026, with nine aggregators, nine auditors and nine clients on participants' own machines, including a Raspberry Pi 5.
- **One tested example so far:** an MNIST image model runs end to end. Other model types are supported by design but not yet tested.
- **Next:** an invite-only cohort, then a public testnet, then mainnet with a fair launch.
- **Still in progress:** privacy protections for model updates (encryption and differential privacy) are being designed in the open. Today, model updates are public.
- **The names:** InfiniteZero was previously called DIN (Decentralized Intelligence Network), and that name still appears in the code. **DevNet** is the test network; **`dincli`** is the command-line tool.

📄 [White paper](https://github.com/InfiniteZeroFoundation/White-Paper) · 🗺 [Roadmap](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md) · 📘 [All documentation](https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation)

## Pick your path

| You are… | Start here |
| :--- | :--- |
| **Node operator**: you want to run a validator or join a training round | [Getting started on DevNet 1.0](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md) |
| **Model trainer**: you have a model and a dataset | [What can I train?](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md) |
| **App developer**: you want to plug an app in | [Client onboarding](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md) · [Services](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/services.md) |
| **Partner or community**: you're weighing up a trial | [Partner introduction](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md) |
| **Contributor**: code, docs, research or translation | [Good first issues](https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) · [Contributing guide](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md) |

## Why it matters

Most of the world's useful data sits at the edge: on phones, in clinics, on farms and in sensors. Today, using it means moving it to someone else's servers and trusting whoever runs them. Even federated learning usually needs a central coordinator deciding who joins and how.

InfiniteZero replaces that coordinator with an open protocol, so anyone can train a model with data they never see, and anyone can contribute without giving their data away.

| Domain | What becomes possible |
| :--- | :--- |
| 🏥 **Health** | Models that learn from patients everywhere, not only those who can pay for premium care |
| 🌱 **Agriculture** | AI that learns from farmers in every climate |
| 📚 **Education** | Tools that improve from students everywhere, not only in well-funded schools |
| ⚡ **Energy** | Grids and devices that learn from every home and region |
| 🤖 **Devices and robotics** | Machines that train together without handing control to a central operator |

We also take one bigger question seriously: whether intelligence that reflects all of humanity needs to be built with all of humanity. InfiniteZero is a way to test that. Either way, it makes AI more open.

## How we work

- **Out in the open.** Plans, proposals and decisions are written up in [issues](https://github.com/InfiniteZeroFoundation/DevNet/issues) and [discussions](https://github.com/InfiniteZeroFoundation/DevNet/discussions), including summaries of our calls.
- **Contributors own their work.** Each issue has an owner, and anyone can pick up an open one.
- **Governance grows with the network.** During testing, the core team manages protocol settings. On-chain community governance is planned after mainnet.

## Who builds it

InfiniteZero is built by an open community of researchers, developers and contributors on four continents. It began in the University of Oxford's Human-Centred Computing group, and it has grown well beyond it.

<a href="https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=InfiniteZeroFoundation/DevNet" alt="DevNet contributors" />
</a>

**Supported by** Edge City (SHIFT Grants), Cosmos Institute and Foresight Institute (AI Nodes). Thank you, and thanks also to the UC Berkeley RDI Summit and the Decentralized Research Center for featuring our work.

## Get involved

There's a place for you whatever you're good at:

- 🔹 **Protocol and core:** consensus, coordination, smart contracts
- 🔹 **Cryptography and privacy:** encryption, differential privacy
- 🔹 **Developer experience:** SDKs, docs, integration paths
- 🔹 **Applied AI:** training pipelines, evaluation, federated optimisation
- 🔹 **Community and governance:** onboarding, translation, open deliberation

→ **Start:** [good first issues](https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) · [contributing guide](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md)\
→ **Talk to us:** [Telegram](https://t.me/+h46VS3AnO384ZGI8) · [Signal](https://signal.group/#CjQKICVqJ0Ri3KGCZOsf8A3dhmg8GC_vc1MBmBrq0JV7lIr6EhBCOwElVHvE0swjO8kSk7ky) · [GitHub discussions](https://github.com/InfiniteZeroFoundation/DevNet/discussions)\
→ **Partnerships:** [abrahamnash@protonmail.com](mailto:abrahamnash@protonmail.com)

**Support the work:** donations fund test infrastructure and contributor time. [Donate on Giveth](https://giveth.io/project/infinitezero-network), where donations are often matched.

*You don't need permission to start. Pick the part that's already yours, and build.*

---

<div align="center">

*InfiniteZero: open AI infrastructure, built by everyone, for everyone.*<br>
*Open protocol · Built in the open · Apache-2.0*

</div>
