<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/hero-dark.svg">
  <img alt="Infinitezero：データをAIに渡すのではなく、AIをデータのもとへ。" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/hero-light.svg" width="100%">
</picture>
</p>

<sub>このページは<a href="https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md">英語版</a>からAIの支援を受けて翻訳されました。ネイティブスピーカーによる修正を歓迎します。</sub>

Infinitezeroは、それぞれが自分のデータを使い、みんなで一緒にAIを学習させるオープンソースのネットワークです。みんなで作り上げたモデルが手に入り、誰もデータを手放す必要はありません。

<sub><b>テストネットワークで稼働中</b> · モデル更新は当面公開されます · <a href="#現在の状況">現在の状況</a></sub>

**[ウェブサイト](https://infinitezero.network)** &nbsp;·&nbsp; **[はじめに](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md)** &nbsp;·&nbsp; **[ドキュメント](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/README.md)** &nbsp;·&nbsp; **[ホワイトペーパー](https://github.com/InfiniteZeroFoundation/White-Paper)** &nbsp;·&nbsp; **[最初に取り組みやすいIssue](https://github.com/InfiniteZeroFoundation/DevNet/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)**

<p>
<a href="https://www.edgecity.live"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-row-dark.png"><img alt="Edge City" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/edge-city-row-light.png" height="44" align="absmiddle"></picture></a>&nbsp;Edge&nbsp;City&emsp;&emsp;
<a href="https://www.cosmos-institute.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-row-dark.png"><img alt="Cosmos Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/cosmos-institute-row-light.png" height="44" align="absmiddle"></picture></a>&emsp;&emsp;
<a href="https://foresight.org"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-row-dark.png"><img alt="Foresight Institute" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/foresight-institute-row-light.png" height="44" align="absmiddle"></picture></a><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-row-dark.png"><img alt="UC Berkeley Center for Responsible, Decentralized Intelligence" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/berkeley-rdi-row-light.png" height="44" align="absmiddle"></picture>&emsp;&emsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-row-dark.png"><img alt="Decentralization Research Center" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/supporters/drc-row-light.png" height="44" align="absmiddle"></picture>
</p>

<sub><b><a href="https://github.com/InfiniteZeroFoundation/White-Paper">ホワイトペーパー</a></b>はオックスフォード大学の博士課程在籍中に執筆 · <b>支援：</b><a href="https://www.edgecity.live">Edge&nbsp;City</a> (SHIFT&nbsp;Grants)、Cosmos&nbsp;Institute · <b>メンバー：</b>Foresight AI&nbsp;Node · <b>紹介：</b>Berkeley RDI&nbsp;Summit、DRC</sub>

## 仕組み

手書き文字を読めるAIが欲しいグループがあるとします。ただし、自分のノートを渡したい人は誰もいません。

1. **開始。** モデルオーナーが最初のモデルを公開し、ラウンドを開きます。
2. **学習。** 各自のコンピューターが、自分のノートを使ってモデルを改善します。ノートはそこに残り、送られるのはモデル更新だけです。
3. **検証。** 監査者が各更新をテストし、合格しなかったものを除きます。
4. **統合。** 集約者が残りを新しい共有モデルにまとめ、次のラウンドに備えます。

こうしてグループは一緒につくったモデルを手にし、どのノートも元の場所に残ったままです。

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/round-dark.svg">
  <img alt="1つのラウンドを、番号付きの4つのステップからなる円で示した図。1、開始：モデルオーナーがラウンドを開く。2、学習：参加者が自分のデータで学習させる。3、検証：監査者が各更新を採点する。4、統合：集約者が合格したものをまとめる。各ラウンドは公開の場に記録される。" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/round-light.svg" width="430">
</picture>
</p>

各ステップの開始と終了はモデルオーナーが行います。スマートコントラクトがルールを守らせ、各ラウンドをパブリックブロックチェーンに記録します。モデル更新は、今のところ公開されています。

**では、こうした円が世界中に何千もある様子を思い浮かべてください。** ラゴスのノートパソコン、アルゼンチンのトラクター、カラチの教室、トロントのロボット掃除機。それぞれがその場で少しずつ学び、学んだことを伝えていきます。

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/world-dark.svg">
  <img alt="たくさんの小さな円が散らばり、細い線で結ばれた地球儀。それぞれの円は1つの学習ラウンドを表す。中心に円はない。現在誰が運営しているかではなく、ネットワークが目指す姿を示している。" src="https://raw.githubusercontent.com/InfiniteZeroFoundation/.github/main/profile/assets/world-light.svg" width="480">
</picture>
</p>

インターネットのことを、普段は意識しません。ただ背後にあるだけです。私たちは、参加したい人がいる場所ならどこでも、学習がそのようなものになることを目指しています。今はまだ小さなテストネットワークで、ラウンドは手動で開いています。

**開発者向け：** 同じラウンドを開発版の`dincli`で行う場合です。手書き数字（MNIST）が、最初から最後まで通してテスト済みの例です。

| ステップ | 担当 | コマンド | 送られるもの |
|:--|:--|:--|:--|
| **学習** | 参加者 | `dincli client train-lms` | まだ何も送られません |
| **送信** | 参加者 | `dincli client submit-lm` | 更新をIPFSへ、そのコンテンツIDをブロックチェーンへ |
| **検証** | 監査者 | `dincli auditor lms-evaluation evaluate` | 封印されたスコア（後で公開） |
| **統合** | 集約者 | `dincli aggregator aggregate-t1`、続いて `aggregate-t2` | 統合したモデルをIPFSへ、封印されたコンテンツIDをブロックチェーンへ |

どのコマンドにもモデルのIDが必要です。「検証」と「統合」の結果は、`--submit`を付けたときだけブロックチェーンに記録されます。[ステップごとのガイド](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/getting-started.md)をご覧ください。

## 使用している技術

| 構成要素 | 役割 |
|:--|:--|
| **コントラクト** | Solidity製、Foundryでテスト。ステーキング、監査、集約、手数料を扱います。 |
| **`dincli`** | ネットワーク内のすべての役割に対応するPython製コマンドラインツール。 |
| **モデルサービス** | 学習、採点、集約に自分のPythonコードを使えます。 |
| **IPFS** | モデルと更新を保存します。ブロックチェーンにはそのコンテンツIDが記録されます。 |

## クイックスタート

Python 3.12以降が必要です。

```bash
git clone https://github.com/InfiniteZeroFoundation/DevNet
cd DevNet
pip install -e .
dincli --help
```

これで開発版がインストールされます。稼働中のテストネットワークに参加するには[はじめに](https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md)に従ってください。コントラクトの開発については[開発環境のセットアップ](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/DEVELOPMENT_SETUP.md)をご覧ください。

## 現在の状況

- **稼働中：** Optimism Sepolia上のテストネットワーク。テストトークンのみ。バグやリセットが起こり得ます。
- **ブロックチェーン：** まずはEthereumのOptimismネットワークから始めています。特定の一者に支配されない公開チェーンなら、どれでも使えるようにすることを目指しています。
- **進行中：** 次期バージョンの最初のラウンド。2026年12月から、コントリビューター自身のマシンで動いています。
- **まだ非公開ではありません：** 現在、モデル更新は公開されています。暗号化と差分プライバシーは設計中です。
- **次のステップ：** 約10のバリデーターによる招待制のコホート、続いて公開テストネット、そしてメインネット。[ロードマップ](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/ROADMAP.md)

## 参加する

<table>
<tbody><tr>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/main/Documentation/GettingStarted.md"><b>自分のマシンで学習させる</b></a><br>預け入れは不要です。</td>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/tree/develop/Documentation"><b>バリデーターを運用する</b></a><br>監査者と集約者は資金を預け入れ、不正をすると失うことがあります。</td>
</tr></tbody>
<tbody><tr>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/issues/423"><b>モデルを始める</b></a><br>最初のコホートへの参加を申し込めます。</td>
<td width="50%" valign="top"><a href="https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Developer/CONTRIBUTING.md"><b>コードで貢献する</b></a><br>コントリビューションガイドをお読みください。</td>
</tr></tbody>
</table>

[学習できるもの](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/what-can-be-trained.md) · [アプリを接続する](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/guides/client-onboarding.md) · [コミュニティを連れてくる](https://github.com/InfiniteZeroFoundation/DevNet/blob/develop/Documentation/public/partner-introduction.md) · [ディスカッション](https://github.com/InfiniteZeroFoundation/DevNet/discussions) · [Giveth](https://giveth.io/project/infinitezero-network)

## つくっている人たち

4つの大陸にまたがる[オープンなコミュニティ](https://github.com/InfiniteZeroFoundation/DevNet/graphs/contributors)に参加しませんか。[ホワイトペーパー](https://github.com/InfiniteZeroFoundation/White-Paper)は、Abraham Nashがオックスフォード大学でコンピューターサイエンスの博士課程に在籍中に執筆しました。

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
<summary>他の言語で読む</summary>

[English](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.md) · [العربية](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ar.md) · [Deutsch](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.de.md) · [Español](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.es.md) · [Eesti](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.et.md) · [فارسی](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fa.md) · [Suomi](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fi.md) · [Français](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.fr.md) · [हिन्दी](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.hi.md) · [Íslenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.is.md) · [Italiano](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.it.md) · [ქართული](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ka.md) · [Lietuvių](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lt.md) · [Latviešu](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.lv.md) · [Norsk](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.no.md) · [Polski](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pl.md) · [Português](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.pt.md) · [Русский](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ru.md) · [Српски](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.rs.md) · [संस्कृतम्](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sa.md) · [Svenska](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sv.md) · [Kiswahili](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.sw.md) · [اردو](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.ur.md) · [Tiếng Việt](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.vi.md) · [中文](https://github.com/InfiniteZeroFoundation/.github/blob/main/profile/README.zh.md)

</details>

<sub>以前の名称はDINです。コード内では、参加者は「clients」と呼ばれています。 [hello@infinitezero.network](mailto:hello@infinitezero.network) · Apache-2.0</sub>
