---
paper_id: paper-2023-musecoco-generating-symbolic-music-from-text
section_id: experiments
section_order: 5
title: Experiments
status: draft
coverage_status: source_unverified
source_sentence_count: unknown
created: 2026-04-18
updated: 2026-04-18
---

# Experiments

## 精読

### Experiment Setup

#### 第1文
sentence_id: sec05-experiment-setup-01

> The training data combines several MIDI datasets and extracts 16-bar clips.

日本語訳:
実験では複数の MIDI データセットを統合し、重複や低品質サンプルを除去したうえで、各 MIDI から最大 16 小節のクリップをランダム抽出して学習に使っている。

解説:
要点:
MuseCoco は単一データセット依存ではなく、MMD、EMOPIA、MetaMidi、POP909、Symphony などを横断的に利用している。属性は各 16-bar clip から抽出される。

論文全体での役割:
多様な symbolic music を用いた学習であることを示し、実験の土台を説明している。

具体例・直感:
曲全体ではなく 16 小節単位で切り出すことで、扱いやすい長さに統一している。

^sec05-experiment-setup-01

#### 第2文
sentence_id: sec05-experiment-setup-02

> Stage 2 uses a 16-layer Linear Transformer and stage 1 uses BERT-large.

日本語訳:
attribute-to-music 段階では 16 層の Linear Transformer を使い、text-to-attribute 段階では BERT-large を backbone として用いている。

解説:
要点:
後段の生成モデルは約 `203M` パラメータ、前段の理解モデルは最大長 256 のテキストを扱う。1,125 千件の合成サンプルで fine-tune している点も重要である。

論文全体での役割:
二段階それぞれで異なるアーキテクチャを採用していることを明示している。

具体例・直感:
音楽生成には sequence modeling が強いモデル、文章理解には事前学習済み言語モデルを使い分けている。

^sec05-experiment-setup-02

#### 第3文
sentence_id: sec05-experiment-setup-03

> The test set contains 5,000 text-attribute pairs with realistic missing attributes.

日本語訳:
評価用には `5,000` 件の text-attribute pair を用意し、実際のユーザ入力に近づけるため、一部属性には `NA` をランダム付与して入力長や条件欠落を再現している。

解説:
要点:
全属性が毎回書かれるわけではないので、テスト時にもその状況を模擬している。この設計により、現実的な controllability を測りやすくしている。

論文全体での役割:
評価設定が artificial すぎないことを示している。

具体例・直感:
「genre と emotion だけ指定」のような中途半端な入力もテストに含めている。

^sec05-experiment-setup-03

#### 第4文
sentence_id: sec05-experiment-setup-04

> Evaluation uses ASA plus a listening test on musicality, controllability, and overall quality.

日本語訳:
評価指標としては、属性一致率を表す ASA に加え、音楽経験者による `musicality`、`controllability`、`overall` の主観評価を採用している。

解説:
要点:
ASA はサンプルごとに正しく当たった属性の割合を平均する指標で、controllability を客観的に測るための提案指標である。主観評価との併用で quality と control の両面を見ている。

論文全体での役割:
MuseCoco が単なる分類精度ではなく、聴感上の品質も重視していることを示している。

具体例・直感:
制御精度だけ高くても音楽が不自然なら不十分なので、聴取評価を必ず入れている。

^sec05-experiment-setup-04

### Comparison with Baselines

#### 第1文
sentence_id: sec05-comparison-with-baselines-01

> MuseCoco is compared against GPT-4 and BART-base for symbolic music generation.

日本語訳:
比較対象として、ABC 記法で音楽を出力する GPT-4 と BART-base 系モデルを採用し、公平比較のために両者の出力を MIDI へ変換している。

解説:
要点:
この比較は、既存の text-to-symbolic music 手法との直接対決である。ベースライン側の出力形式を MIDI に揃える配慮もしている。

論文全体での役割:
MuseCoco の優位性を示す中心実験の前提条件を説明している。

具体例・直感:
入力は同じ text description でも、内部表現や出力形式が違うので、比較条件を整えている。

^sec05-comparison-with-baselines-01

#### 第2文
sentence_id: sec05-comparison-with-baselines-02

> MuseCoco achieves the best subjective scores across all three metrics.

日本語訳:
主観評価では、MuseCoco が `musicality 4.06`、`controllability 4.15`、`overall 4.13` と、三つの指標すべてで最高値を記録している。

解説:
要点:
音楽らしさだけでなく、条件に沿っているか、総合的に好ましいかでも最良だったことが重要である。特に controllability の改善が大きい。

論文全体での役割:
MuseCoco の user-facing quality を端的に示す主要結果である。

具体例・直感:
「条件に合うけれど不自然」でもなく、「自然だけれど条件無視」でもなく、その両方を比較的うまく達成している。

^sec05-comparison-with-baselines-02

#### 第3文
sentence_id: sec05-comparison-with-baselines-03

> The objective ASA also improves sharply over the baselines.

日本語訳:
客観指標の ASA でも、MuseCoco は `77.59%` を達成し、GPT-4 の `57.64%`、BART-base の `31.98%` を大きく上回っている。

解説:
要点:
Abstract にある「約 20% の objective control accuracy 改善」は、主に GPT-4 比での差を指していると読める。二段階設計が attribute alignment を強くしている。

論文全体での役割:
controllability の主張を客観評価でも支えている。

具体例・直感:
文章に書かれた条件が、出力された曲の属性としてどれだけ再現されたかを数値化した結果である。

^sec05-comparison-with-baselines-03

#### 第4文
sentence_id: sec05-comparison-with-baselines-04

> The results support the claim that attributes are an effective control interface.

日本語訳:
これらの結果は、自然言語をいったん属性へ写像し、その属性で生成を制御するという方針が、品質と制御性の両面で有効であることを支持している。

解説:
要点:
MuseCoco の勝因は、強い backbone だけではなく、中間表現として attributes を置いた設計にある。実験結果はその設計仮説を裏づけている。

論文全体での役割:
Method と Results を結びつける総括的な一文として読める。

具体例・直感:
text をそのまま直接使うより、意味の明確な制御変数に分けてから生成する方が安定する。

^sec05-comparison-with-baselines-04

### Interpreting the GPT-4 Baseline

#### 第1文
sentence_id: sec05-interpreting-the-gpt-4-baseline-01

> GPT-4 is used because the task is text-to-symbolic-music, not because it can read MIDI.

日本語訳:
GPT-4 が比較対象になっているのは MIDI を入力できるからではなく、この論文の評価タスク自体が `text prompt -> symbolic music` だからである。

解説:
要点:
ここでの論点は「MIDI を扱えるか」ではなく、「自然言語テキストから記号的な音楽表現を出せるか」である。MuseCoco もユーザ入力としては text を受け取り、そこから symbolic music を生成するので、GPT-4 はその意味で比較対象になる。

論文全体での役割:
ベースライン選定の意図を読み違えないための重要な補足である。

具体例・直感:
MuseCoco は内部で属性を介し、GPT-4 は ABC notation のようなテキスト形式で出すが、どちらも入口は text である。

^sec05-interpreting-the-gpt-4-baseline-01

#### 第2文
sentence_id: sec05-interpreting-the-gpt-4-baseline-02

> GPT-4 outputs ABC notation and is converted to MIDI for fair comparison.

日本語訳:
論文では GPT-4 に task-specific prompt を与えて `ABC notation music` を生成させ、その出力を `music21` で MIDI へ変換して比較している。

解説:
要点:
つまり GPT-4 は MIDI を入力していないし、その能力も前提にされていない。著者は Appendix で、GPT-4 は ABC notation で symbolic music を出力できる汎用 LLM ベースラインとして扱っている。

論文全体での役割:
MuseCoco と GPT-4 の出力形式の違いを埋めて比較していることを明示している。

具体例・直感:
比較の軸は `text -> symbolic representation` であり、その最終評価のために両者を MIDI に揃えている。

^sec05-interpreting-the-gpt-4-baseline-02

#### 第3文
sentence_id: sec05-interpreting-the-gpt-4-baseline-03

> This is a practical strong baseline, but not a perfectly symmetric comparison.

日本語訳:
ただしこの GPT-4 比較は、厳密に同型のモデル比較というより、強い汎用 LLM ベースラインとの実用比較として読むのが自然である。

解説:
要点:
論文では GPT-4 側の実行が手動寄りで、評価も `21 prompts` に対して各 `5` サンプルに限られている。一方、MuseCoco はより体系的に訓練・評価されているため、完全に対称な実験設定ではない。

論文全体での役割:
実験結果を過剰に一般化せず、比較の妥当性と限界を同時に理解するための注意書きになる。

具体例・直感:
「GPT-4 に勝った」というより、「text-to-symbolic music の強い汎用ベースラインと比べても有望」という読み方が適切である。

^sec05-interpreting-the-gpt-4-baseline-03

## 全体の流れ

- データセット、モデル構成、テストセット、評価指標を定義する。
- GPT-4 と BART-base をベースラインに据えて比較条件を整える。
- 主観評価と ASA の両方で MuseCoco の優位を示す。
- 属性を中間表現にする設計が結果に結びついていると解釈する。
- GPT-4 比較は `text -> symbolic music` の観点では妥当だが、完全対称な比較ではないことも押さえる。
