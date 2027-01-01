<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/hero-dark.svg">
  <img alt="Infinitezero: bring AI to the data, not the data to AI." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/hero-light.svg" width="100%">
</picture>
</p>

Infinitezero is an open-source network where people train AI together, each using their own data. You get a model you built together, and nobody has to hand their data&nbsp;over.

<sub><b>Live on testnet</b> · Model updates are public for&nbsp;now · <a href="#where-we-are">Where we&nbsp;are</a></sub>

**[Website](https://infinitezero.network)** &nbsp;·&nbsp; **[Get&nbsp;started](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md)** &nbsp;·&nbsp; **[Docs](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/README.md)** &nbsp;·&nbsp; **[White&nbsp;paper](https://github.com/InfiniteZeroFoundation/White-Paper)** &nbsp;·&nbsp; **[Good&nbsp;first&nbsp;issues](https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)**

<p>
<a href="https://www.edgecity.live"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-row-dark.png"><img alt="Edge City" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-row-light.png" height="44" align="absmiddle"></picture></a>&nbsp;Edge&nbsp;City&emsp;&emsp;
<a href="https://www.cosmos-institute.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-row-dark.png"><img alt="Cosmos Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-row-light.png" height="44" align="absmiddle"></picture></a>&emsp;&emsp;
<a href="https://foresight.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-row-dark.png"><img alt="Foresight Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-row-light.png" height="44" align="absmiddle"></picture></a>&emsp;&emsp;
<img alt="University of Oxford" src="https://logotyp.us/file/oxford.svg" height="44" align="absmiddle"><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-row-dark.png"><img alt="UC Berkeley Center for Responsible, Decentralized Intelligence" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-row-light.png" height="44" align="absmiddle"></picture>&emsp;&emsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-row-dark.png"><img alt="Decentralization Research Center" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-row-light.png" height="44" align="absmiddle"></picture>&emsp;&emsp;
<img alt="University of Cambridge" src="https://logotyp.us/file/university-of-cambridge.svg" height="44" align="absmiddle">
</p>

<sub><b><a href="https://github.com/InfiniteZeroFoundation/White-Paper">White&nbsp;paper</a></b> written during a PhD in the <a href="https://www.cs.ox.ac.uk/research/HCC/">Human Centred Computing</a> group, Department of Computer Science, University of&nbsp;Oxford · <b>Supported by</b> <a href="https://www.edgecity.live">Edge&nbsp;City</a> (SHIFT&nbsp;Grants) and Cosmos&nbsp;Institute · <b>Member of</b> Foresight AI&nbsp;Node · <b>Featured by</b> Berkeley RDI&nbsp;Summit and&nbsp;DRC</sub>

## How it works

Say a group of people want an AI that reads handwriting, but nobody wants to hand over their&nbsp;notes.

1. **Start.** A model owner publishes a starter model and opens a&nbsp;round.
2. **Train.** Each person’s computer improves it using their own notes. The notes stay there, and only the model update is&nbsp;sent.
3. **Check.** Auditors test each update and leave out the ones that don’t&nbsp;pass.
4. **Combine.** Aggregators merge the rest into a new shared model, ready for the next&nbsp;round.

The group ends up with a model they built together, and every note is still where it&nbsp;started.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/round-dark.svg">
  <img alt="One round, drawn as a circle with four numbered steps. 1, Start: a model owner opens a round. 2, Train: participants train on their own data. 3, Check: auditors score each update. 4, Combine: aggregators merge what passes. Each round is recorded in public." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/round-light.svg" width="430">
</picture>
</p>

The model owner opens and closes each step. Smart contracts enforce the rules and record each round on a public blockchain. Model updates are public for&nbsp;now.

**Now picture thousands of these circles, all over the world.** A laptop in Lagos, a tractor in Argentina, a classroom in Karachi, a robot vacuum in Toronto. Each would learn a little where it is and pass on what it&nbsp;learned.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/world-dark.svg">
  <img alt="A globe dotted with many small circles, each standing for one training round, joined by faint lines. No circle sits at the center. It shows where the network is headed, not who runs it today." src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/world-light.svg" width="480">
</picture>
</p>

You don’t think about the internet. It’s just there, in the background. We’re building toward learning like that, wherever people choose to join. Today it’s a small test network, with rounds opened by&nbsp;hand.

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
- **Chain:** Ethereum is where we’re starting, on its Optimism network. The aim is to work with any public chain that no single party&nbsp;controls.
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

Join an [open community](https://github.com/InfiniteZeroFoundation/DevNet/discussions/92) on four continents. Abraham Nash wrote the [white paper](https://github.com/InfiniteZeroFoundation/White-Paper) while doing his PhD in computer science at the University of&nbsp;Oxford.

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
<summary>Read in 25 other languages</summary>

&lrm;[العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [日本語](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ja.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Русский](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ru.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

<sub>Previously called DIN. In the code, participants are called clients. [hello@infinitezero.network](mailto:hello@infinitezero.network) · Apache-2.0</sub>
