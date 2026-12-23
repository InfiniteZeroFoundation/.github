<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/hero-dark.svg">
  <img alt="Infinitezero: bring AI to the data, not the data to AI." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/hero-light.svg" width="100%">
</picture>
</p>

Infinitezero Network is an open-source network for training AI, built so models can learn across everyday computers and apps, right where the data already is.

**[Website](https://infinitezero.network)** &nbsp;·&nbsp; **[Get&nbsp;started](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md)** &nbsp;·&nbsp; **[Docs](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/README.md)** &nbsp;·&nbsp; **[White&nbsp;paper](https://github.com/InfiniteZeroFoundation/White-Paper)** &nbsp;·&nbsp; **[Good&nbsp;first&nbsp;issues](https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)**

## How it works

Say a group of people want an AI that reads handwriting, but nobody wants to hand over their&nbsp;notes.

1. **Share.** Someone publishes a starter model.
2. **Train.** Each person’s computer improves it using their own notes. The notes stay there, and only the model update is&nbsp;sent.
3. **Check.** Auditors test each update and leave out the ones that don’t&nbsp;pass.
4. **Combine.** Aggregators merge the good updates into a better model, and the next round can&nbsp;begin.

Smart contracts run each round and record it on a public&nbsp;blockchain.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/round-dark.svg">
  <img alt="One round, drawn as a circle with four numbered steps. 1, Share: a model owner opens a round. 2, Train: participants train on their own data. 3, Check: auditors score each update. 4, Combine: aggregators merge what passes. Each round is recorded in public." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/round-light.svg" width="430">
</picture>
</p>

**For developers:** the same round in the development version of `dincli`. Handwritten digits (MNIST) is the example tested end to&nbsp;end.

| Step | Who | Command | What is sent |
|:--|:--|:--|:--|
| **Train** | Participant | `dincli client train-lms` | Nothing yet |
| **Send** | Participant | `dincli client submit-lm` | The update to IPFS, its content&nbsp;ID to the blockchain |
| **Check** | Auditor | `dincli auditor lms-evaluation evaluate` | A sealed score, revealed&nbsp;later |
| **Combine** | Aggregator | `dincli aggregator aggregate-t1`, then `aggregate-t2` | The combined model to IPFS, a sealed content&nbsp;ID to the&nbsp;blockchain |

Each command also needs the model’s ID. Check and Combine only record their results on the blockchain when you add&nbsp;`--submit`. See the [step-by-step&nbsp;guide](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/getting-started.md).

## What it’s built with

| Part | What it does |
|:--|:--|
| **Contracts** | Solidity, tested with Foundry. Staking, auditing, aggregation and fees. |
| **`dincli`** | A Python command-line tool for every role in the network. |
| **Model services** | Bring your own Python code for training, scoring and aggregation. |
| **IPFS** | Stores models and updates. The chain records their content&nbsp;IDs. |

## Quick start

You need Python 3.12 or newer.

```bash
git clone https://github.com/InfiniteZeroFoundation/DevNet
cd DevNet
pip install -e .
dincli --help
```

This installs the development version. To join the live test network, follow [Get&nbsp;started](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md). To work on the contracts, see [development&nbsp;setup](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/DEVELOPMENT_SETUP.md).

## Where we are

- **Live:** the test network, on Optimism Sepolia, with test tokens only. Expect bugs and resets.
- **Under way:** the first round of the next version, on contributors’ own machines since December 2026.
- **Not yet private:** model updates are public today. Encryption and differential privacy are being designed.
- **Next:** an invite-only cohort of about ten validators, then a public testnet, then mainnet. [Roadmap](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md)

## Take part

<table>
<tbody><tr>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md"><b>Train on your own machine</b></a><br>No deposit needed.</td>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation"><b>Run a validator</b></a><br>Auditors and aggregators stake a deposit, and can lose it if they cheat.</td>
</tr></tbody>
<tbody><tr>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/issues/423"><b>Start a model</b></a><br>Ask to join the first cohort.</td>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md"><b>Contribute code</b></a><br>Read the contributing guide.</td>
</tr></tbody>
</table>

[What&nbsp;can&nbsp;be&nbsp;trained](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md) · [Connect&nbsp;an&nbsp;app](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md) · [Bring&nbsp;a&nbsp;community](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md) · [Discussions](https://github.com/InfiniteZeroFoundation/DevNet/discussions) · [Giveth](https://giveth.io/project/infinitezero-network)

## Who builds it

An [open community](https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors) on four continents, founded at the University of&nbsp;Oxford.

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

<p>
<b>Supported by</b><br>
<a href="https://www.edgecity.live"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-dark.png"><img alt="" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-light.png" height="36" align="absmiddle" vspace="10"></picture></a>&nbsp;&nbsp;<a href="https://www.edgecity.live"><b>Edge&nbsp;City</b></a>&nbsp;(SHIFT&nbsp;Grants)&emsp;&emsp;
<a href="https://www.cosmos-institute.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-dark.png"><img alt="Cosmos Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-light.png" height="36" align="absmiddle" vspace="10"></picture></a>
</p>

<p>
<b>Member of</b> the Foresight Institute AI&nbsp;Node<br>
<a href="https://foresight.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-dark.png"><img alt="Foresight Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-light.png" height="44" align="absmiddle" vspace="10"></picture></a>
</p>

<p>
<b>Featured by</b> the UC&nbsp;Berkeley RDI&nbsp;Summit and the Decentralization Research&nbsp;Center<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-dark.png"><img alt="UC Berkeley Center for Responsible, Decentralized Intelligence" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-light.png" height="30" align="absmiddle" vspace="10"></picture>&emsp;&emsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-dark.png"><img alt="Decentralization Research Center" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-light.png" height="28" align="absmiddle" vspace="10"></picture>
</p>

<details>
<summary>Read in 25 other languages</summary>

[العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Русский](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ru.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

<sub>Previously called DIN. In the code, participants are called clients. [abrahamnash@protonmail.com](mailto:abrahamnash@protonmail.com) · Apache-2.0</sub>
