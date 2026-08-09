---
paper_id: paper-2021-musemorphose
title: MuseMorphose: Full-Song and Fine-Grained Piano Music Style Transfer with One Transformer VAE
created: 2026-04-18
updated: 2026-04-18
---

# 論文要約

## 何の問題を扱っているか

- 長い symbolic music を破綻しにくく生成できる `Transformer` の強みと、潜在変数や属性操作によって部分ごとの制御をしやすい `VAE` の強みを、1つのモデルで両立したいという問題を扱っている。
- 既存の RNN ベース VAE は style transfer や controllable generation に向く一方で長い系列に弱く、既存の Transformer 系は長距離依存に強い一方で、bar ごとの細かな制御を自然に入れる手段が弱かった。
- そこで本論文は、32-bar の pop piano performance を対象に、元曲らしさを保ちながら、各 bar ごとに `rhythmic intensity` と `polyphony` を指定して style transfer できる生成モデルを目指している。

## 何が新規性か

- 生成 Transformer に対して、segment-level かつ time-varying な条件ベクトルをどう注入するか、という問題設定自体を前面に出している。
- 条件を `pre-attention`、`in-attention`、`post-attention` の 3 通りで注入する方法を提案し、どれが時間変化する条件の制御に向くかを比較している。
- 最終モデル `MuseMorphose` では、bar-wise Transformer encoder と in-attention 付き Transformer decoder を VAE として結合し、長い系列を扱いながら bar 単位の属性制御を可能にしている。
- controllable な属性を latent に埋め込ませすぎないよう、bar-level の attribute embedding と調整済み VAE objective を組み合わせている点も実務上の肝になっている。

## 方法の骨子

- 音楽は REMI 系の event representation で表し、`bar` を条件付けの基本単位として扱う。これにより、各 bar に対して別々の制御信号を与えられる。
- まず、Transformer decoder が bar ごとの条件ベクトル列を使って生成できるようにし、`pre-attention`、`in-attention`、`post-attention` の 3 方式を objective に比較する。この段階で `in-attention` が最も強く制御を効かせられると確認する。
- 次に、各 bar の高レベルな設計図を抽出する Transformer encoder と、生成を担う in-attention Transformer decoder を結合して `MuseMorphose` を構成する。decoder は latent condition に加えて、ユーザー指定の bar-wise attribute embedding も受け取る。
- 制御対象は `rhythmic intensity` と `polyphony` の 2 属性で、どちらも各 bar について離散クラス化して扱う。学習では cyclical KL annealing や free bits を使って、再現性と controllability のバランスを取っている。

## 実験・結果の要点

- pop piano style transfer タスクで、RNN ベースの `MIDI-VAE` と `Attr-Aware VAE` を主な比較対象として評価している。
- 著者らの objective evaluation では、`MuseMorphose` の preferred settings が fidelity、attribute control、fluency、diversity のバランスが最もよく、既存法を多くの style transfer 指標で上回ったと報告している。
- とくに `in-attention` は、time-varying conditioning vectors に対して最も安定して強い制御を実現し、`pre-attention` だけでは fidelity が大きく落ちることも示されている。
- 一方で、AE objective は入力をほぼそのまま保つが属性制御に失敗しやすく、逆に強い VAE 制約は制御性能を上げるが fidelity を削りやすい。MuseMorphose の貢献は、このトレードオフを比較的うまく捌いた点にある。

## 制約や限界

- `in-attention` が今回扱った 2 属性以外、たとえば tonality や instrumentation のようにもっとゆっくり変化する条件でも最良かどうかは、論文中では未解明のままである。
- 性能向上のどの部分が `Transformer` 化そのものの恩恵で、どの部分が提案した conditioning 機構や学習設計によるものかを厳密には切り分けられていない。
- 実験設定は長めの pop piano performance と 2 属性の制御に集中しており、より短い断片や別ドメインへそのまま一般化できるかは今後の検証が必要である。

## 自分なりの理解

- この論文の本質は、単に `RNN-VAE` を `Transformer-VAE` に置き換えたことではなく、「bar ごとに変わる制御信号を decoder のどこに入れると効くか」を明示的に設計した点にある。
- `in-attention` が強いのは、入力の最初に条件を足すだけではなく、各 attention block の中で何度も条件を参照できるため、長い系列でも bar-level の制御が薄れにくいからだと読むと分かりやすい。
- したがって MuseMorphose は、「元曲の内容をある程度保ったまま、各 bar のノリや和音の厚みをユーザーが触れる full-song style transfer モデル」と捉えると理解しやすい。
