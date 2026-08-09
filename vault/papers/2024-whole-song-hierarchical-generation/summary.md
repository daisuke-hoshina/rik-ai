---
paper_id: paper-2024-whole-song-hierarchical-generation
title: Whole-Song Hierarchical Generation
created: 2026-04-15
updated: 2026-04-18
---

# 論文要約

## 何の問題を扱っているか

- 高品質で、しかも verse-chorus 構造や cadence を備えた「曲全体」の symbolic music 生成は依然として難しい、という問題を扱っている。
- 既存法は短いフレーズや局所品質には強くても、全曲レベルの長期構造を安定して保つのが難しい。
- 著者たちは、このギャップの原因を「音楽が本来持つ compositional hierarchy を生成モデル側で十分に扱えていないこと」に見ている。

## 何が新規性か

- 音楽の生成過程を 4 層の hierarchical music language として明示的に定義した点が新しい。
- 4層は `Form -> Reduced Lead Sheet -> Lead Sheet -> Accompaniment` であり、上位ほど抽象的、下位ほど具体的な内容を持つ。
- 特に `Reduced Lead Sheet` は著者独自の中間表現で、Form と完成版 Lead Sheet のあいだを埋める骨格表現として機能する。
- モデル側もこの階層に合わせて cascaded diffusion として設計し、各レベルを上位レベル条件付きで段階的に生成する。
- さらに、事前学習済み external representation を通じて、和声、リズム、伴奏テクスチャなどを柔軟に制御できる点も貢献である。

## 方法の骨子

- まず音楽を 4 層の hierarchical language として表す。
  - `Form`: key と phrase
  - `Reduced Lead Sheet`: 縮約メロディと簡略化コード
  - `Lead Sheet`: 主旋律とコード
  - `Accompaniment`: ピアノ伴奏
- 各層は multi-channel image / piano-roll として表現される。Form は小節解像度の pitch-class ベース、下位 3 層は beat / step 解像度の MIDI pitch ベースで表される。
- 学習では、各レベル `k` の diffusion model が、同じ時間範囲の上位層 `X_{<k}`、過去の生成結果 `X_{\le k,<t}`、必要に応じた外部制御 `Z_k` を条件として現在の slice を生成する。
- 推論では、まず最上位の Form を生成して曲長を推定し、その後 Reduced Lead Sheet、Lead Sheet、Accompaniment を順に生成する。
- 下位層の全曲生成は、`h_k = b_k / 2` の half-overlap autoregressive inpainting により、前半既知・後半生成の window を順次ずらしながら行う。
- 直感的には、曲全体の設計図を先に作り、それを下書き、旋律・和声、伴奏へと top-down に具体化していく方式である。

## 実験・結果の要点

- データセットには POP909 を用い、評価は主に下位 2 層である Lead Sheet と Accompaniment を対象に行う。
- ベースラインは 2 系統で、diffusion 系 `Polyff.+ph.l.` と Transformer 系 `TFxl(REMI)+ph.l.` を、whole-song 生成向けに改造して比較する。
- 客観評価では、提案した Inter-Phrase Latent Similarity (ILS) により、lead melody、chord、accompaniment の構造的一貫性を測る。
- 主観評価では、8 小節の短期品質と 32 小節の whole-song 品質・構造性を二重盲検で評価する。
- 結果として、提案法は特に chord と accompaniment の phrase content similarity でベースラインを上回り、長期構造保持に強いことが示される。
- Figure 2 の生成例では、verse と chorus の対比、モチーフの反復と変形、phrase boundary の cadence、後半への盛り上がりなどが確認される。
- 著者は、全曲レベルでもフレーズレベルでも、提案法がより structured で natural かつ musical な出力を与えると結論づけている。

## 制約や限界

- 対象は主に pop symbolic music であり、現状の設定は他ジャンル、とくにより長い構成を要する音楽にはそのままは十分でない。
- 生成スコープは最大 256 小節で、classical music のようなさらに長い楽曲には不足しうる。
- 理論上 3/4 と 4/4 を扱えるが、meter change は未対応で、3/4 曲の学習能力もデータ比率の低さから限定的である。
- 生成される終止は必ずしも理想的ではなく、tonic harmony へ解決しない場合がある。著者はその一因として、POP909 の outro section における量子化の不正確さを挙げている。
- 全体的な音楽品質にも改善余地があり、blank measure のような明らかな失敗例がときどき見られる。
- 将来的には、より洗練されたアーキテクチャ、より大規模な学習、多トラック symbolic music や audio への拡張が課題になる。

## 自分なりの理解

- この論文の核は「4 層あること」自体よりも、その 4 層を transmission scaffold として使い、上位構造を下位生成へ段階的に伝える設計にある。
- つまり、長期構造を最初に 1 回だけ与えて祈るのではなく、生成過程の各段階で再アクセス可能な中間表現として保持することで、whole-song structure を実現している。
- `Reduced Lead Sheet` はとくに重要で、抽象的な Form と最終的なノート列のあいだを埋める実用的な橋渡しになっている。
- 自分の研究関心との関係で見ると、この論文は prefix-only conditioning の難しさに対する constructive な対案として読める。すなわち、「structure を一度だけ prefix に埋め込む」のではなく、「中間表現として生成の途中で何度も参照できるようにする」ことが長期構造保持の鍵だと理解した。
