---
paper_id: paper-2018-music-transformer
section_id: related-work
section_order: 2
title: Related Work
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 10
created: 2026-04-18
updated: 2026-04-18
---

# Related Work

## 精読

### 第1文
sentence_id: sec02-01

> Sequence models have been the canonical choice for modeling music, from Hidden Markov Models to RNNs and Long Short Term Memory networks (e.g., Eck & Schmidhuber, 2002; Liang, 2016; Oore et al., 2018), to bidirectional LSTMs (e.g., Hadjeres et al., 2017).

日本語訳:
音楽モデリングにおいては、隠れマルコフモデルからRNNやLong Short-Term Memoryネットワーク（例: Eck & Schmidhuber, 2002; Liang, 2016; Oore et al., 2018）、さらに双方向LSTM（例: Hadjeres et al., 2017）に至るまで、系列モデルが標準的な選択肢であった。

解説:
要点:
音楽生成・モデリングでは、従来は系列モデルが中心的に使われてきた。

論文全体での役割:
関連研究の導入として、既存研究の主流が系列モデルだったことを整理している。

具体例・直感:
音楽は時間に沿って進むので、単語列を扱う言語モデルのように、音の並びとして扱う発想が自然です。

^sec02-01

### 第2文
sentence_id: sec02-02

> Successful application of sequential models to polyphonic music often requires serializing the musical score or performance into a single sequence, for example by interleaving different instruments or voices.

日本語訳:
逐次モデルを多声音楽にうまく適用するには、しばしば楽譜や演奏を単一の系列に直列化する必要があり、たとえば異なる楽器や声部を交互に並べるといった方法がとられる。

解説:
要点:
多声音楽を系列モデルで扱うには、複数の声部を1本の列に変換する前処理が必要になりやすい。

論文全体での役割:
従来の系列モデルの実用上の制約を示し、本論文の問題設定を明確にしている。

具体例・直感:
本来は縦に同時に鳴る和音や複数パートを、無理に1列に並べ替えて読むイメージです。

^sec02-02

### 第3文
sentence_id: sec02-03

> Alternatively, a 2D pianoroll-like representation (see A.1 for more details) can be decomposed into a sequence of multi-hot pitch vectors, and their joint probability distributions can be captured using Restricted Boltzmann Machines (Smolensky, 1986; Hinton et al., 2006) or Neural Autoregressive Distribution Estimators (NADE; Larochelle & Murray, 2011).

日本語訳:
あるいは、2次元のピアノロール風表現（詳細はA.1参照）を、複数のピッチが同時に立つmulti-hotなピッチベクトルの系列へと分解し、その同時確率分布をRestricted Boltzmann Machine（Smolensky, 1986; Hinton et al., 2006）やNeural Autoregressive Distribution Estimator（NADE; Larochelle & Murray, 2011）で捉えることもできる。

解説:
要点:
別の表現法として、ピアノロールを時刻ごとのmulti-hotベクトル列に分解し、確率モデルで扱う方法がある。

論文全体での役割:
系列化以外の既存アプローチを紹介し、表現とモデル化の別系統を整理している。

具体例・直感:
各時刻で『どの鍵盤が同時に押されているか』を0/1ベクトルで表し、その出方の確率を学ぶ形です。

^sec02-03

### 第4文
sentence_id: sec02-04

> Pianorolls are also image-like and can be modeled by CNNs trained either as generative adversarial networks (e.g., Dong et al., 2018) or as orderless NADEs (Uria et al., 2014; 2016) (e.g., Huang et al., 2017).

日本語訳:
ピアノロールは画像のような性質も持つため、CNNによってモデル化することもでき、その学習は生成的敵対ネットワークとして行う場合（例: Dong et al., 2018）と、順序を持たないNADEとして行う場合（Uria et al., 2014; 2016）（例: Huang et al., 2017）がある。

解説:
要点:
ピアノロールは画像的にも扱えるため、CNNベースの生成モデルも用いられている。

論文全体での役割:
音楽表現を画像として扱う関連研究を挙げ、手法の幅広さを示している。

具体例・直感:
横軸が時間、縦軸が音高の白黒画像だと考えると、画像生成の技術を流用しやすくなります。

^sec02-04

### 第5文
sentence_id: sec02-05

> Lattner et al. (2018) use self-similarity in style-transfer fashion, where the self-similarity structure of a piece serves as a template objective for gradient descent to impose similar repetition structure on an input score.

日本語訳:
Lattnerら（2018）は、スタイル変換に似た形で自己類似性を用いており、ある楽曲の自己類似構造をテンプレート目的関数として、勾配降下法により入力楽譜へ類似した反復構造を課している。

解説:
要点:
自己類似性をテンプレートとして利用し、楽曲に似た反復パターンを与える手法がある。

論文全体での役割:
長距離の反復構造を扱う先行研究として位置づけ、本論文の着眼点につなげている。

具体例・直感:
『Aメロが後で少し変えて繰り返される』といった繰り返し地図を、別の曲にも写し取るイメージです。

^sec02-05

### 第6文
sentence_id: sec02-06

> Self-attention can be seen as a generalization of self-similarity; the former maps the input through different projections to queries and keys, and the latter uses the same projection for both.

日本語訳:
自己注意は自己類似性の一般化とみなすことができる。前者は入力を異なる射影によってクエリとキーへ写像するのに対し、後者はその両方に同じ射影を用いる。

解説:
要点:
自己注意は、自己類似性より柔軟で学習可能な比較機構として理解できる。

論文全体での役割:
自己類似性の議論から自己注意へ橋渡しし、Transformer導入の理論的つながりを示している。

具体例・直感:
自己類似性は『同じ物差しで比べる』方法で、自己注意は『何を探すか』と『何を持っているか』を別々に学べる方法です。

^sec02-06

### 第7文
sentence_id: sec02-07

> Dot-product self-attention is the mechanism at the core of the Transformer, and several recent works have focused on applying and improving it for image generation, speech, and summarization (Parmar et al., 2018; Povey et al., 2018; Liu et al., 2018).

日本語訳:
内積型の自己注意はTransformerの中核にある機構であり、近年のいくつかの研究では、画像生成、音声、要約に対してそれを適用し改良することに焦点が当てられている（Parmar et al., 2018; Povey et al., 2018; Liu et al., 2018）。

解説:
要点:
Transformerの自己注意は他分野でも有効で、応用と改良が進んでいる。

論文全体での役割:
本研究が音楽に限られない大きな流れの中にあることを示している。

具体例・直感:
もともと文章で有名になった仕組みが、画像や音声にも広がっているという話です。

^sec02-07

### 第8文
sentence_id: sec02-08

> A key challenge encountered by each of these efforts is scaling attention computationally to long sequences.

日本語訳:
これらの試みのいずれでも直面する主要な課題は、長い系列に対して注意機構を計算量の面でスケールさせることである。

解説:
要点:
既存の注意モデルに共通する大きな問題は、長系列での計算負荷である。

論文全体での役割:
関連研究の共通ボトルネックを示し、本論文の技術的課題を明確化している。

具体例・直感:
曲が長くなるほど、どの時点がどの時点を参照するかの計算が急増します。

^sec02-08

### 第9文
sentence_id: sec02-09

> This is because the time and space complexity of self-attention grows quadratically in the sequence length.

日本語訳:
これは、自己注意の時間計算量と空間計算量が、系列長に対して二次的に増大するためである。

解説:
要点:
長系列で重くなる直接の理由は、自己注意の計算量とメモリ量がO(n^2)で増えることにある。

論文全体での役割:
前文の課題の原因を数理的に説明している。

具体例・直感:
系列長が2倍になると、比較すべき組み合わせはおおむね4倍になります。

^sec02-09

### 第10文
sentence_id: sec02-10

> For relative self-attention (Shaw et al., 2018) this is particularly problematic as the space complexity also grows linearly in the dimension, or depth, of the per-position representations.

日本語訳:
相対的自己注意（Shaw et al., 2018）では、これはとりわけ問題である。というのも、空間計算量が系列長だけでなく、各位置の表現の次元、すなわち深さに対しても線形に増大するからである。

解説:
要点:
相対位置を扱う自己注意は、系列長に加えて表現次元にも依存してメモリ消費が増えるため、さらに厳しい。

論文全体での役割:
相対的自己注意の実用上の難しさを強調し、本論文の改良対象を絞り込んでいる。

具体例・直感:
長い曲に加えて埋め込みベクトルも太くすると、そのぶん保持すべき情報がさらに増えてしまうということです。

^sec02-10

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
