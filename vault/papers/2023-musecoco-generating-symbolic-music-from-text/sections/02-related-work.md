---
paper_id: paper-2023-musecoco-generating-symbolic-music-from-text
section_id: related-work
section_order: 2
title: Related Work
status: draft
coverage_status: source_unverified
source_sentence_count: unknown
created: 2026-04-18
updated: 2026-04-18
---

# Related Work

## 精読

### Text-to-Music Generation

#### 第1文
sentence_id: sec02-text-to-music-generation-01

> Paired text-music data is scarce, so many works focus on audio generation instead.

日本語訳:
text-to-music generation では paired text-music data が乏しいため、多くの研究はまず audio music generation を中心に発展してきた。

解説:
要点:
この subsection は、text-to-music 分野全体の背景整理から始まる。text-audio の大規模収集や自己構築データセットに依存する流れが主流だったことを示している。

論文全体での役割:
MuseCoco が symbolic music にフォーカスする理由を、分野全体の文脈から位置づけている。

具体例・直感:
MusicLM や Moûsai のような強いモデルはあるが、まず出力が音声である点が大きな違いになる。

^sec02-text-to-music-generation-01

#### 第2文
sentence_id: sec02-text-to-music-generation-02

> MuLan and MusicLM reduce data needs, but editability remains limited.

日本語訳:
MuLan や MusicLM は paired data 不足を和らげる重要な進展だが、出力が音声中心である以上、後からの細かな編集可能性には限界が残る。

解説:
要点:
著者は先行研究を公平に評価しつつ、「生成できること」と「編集しやすいこと」は別問題だと見ている。MuseCoco の価値はここに差がある。

論文全体での役割:
既存の成功例を認めながら、MuseCoco の目的が editability と controllability の両立であると際立たせている。

具体例・直感:
CLIP 的埋め込みで text と music を結んでも、出力が波形なら人間の作曲ワークフローには乗せにくい。

^sec02-text-to-music-generation-02

#### 第3文
sentence_id: sec02-text-to-music-generation-03

> Existing symbolic systems are limited by narrow prompts, weak alignment, or simple music.

日本語訳:
既存の symbolic text-to-music 手法は、扱えるテキストが限定的だったり、テキストと生成音楽の整合が弱かったり、単旋律寄りの単純な音楽しか出せなかったりする。

解説:
要点:
Related Work では、BUTTER は制御因子とデータ領域が狭く、Wu and Sun の手法は loose text と音楽の対応が弱く、GPT-4 は ABC 記法での生成はできても非自明な和声が弱いとまとめている。

論文全体での役割:
MuseCoco が symbolic text-to-music の既存手法に対して何を改善したいかを明示している。

具体例・直感:
「テキストから symbolic music を出す」だけなら前例はあるが、自然な説明文で多属性を安定制御できるわけではなかった。

^sec02-text-to-music-generation-03

#### 第4文
sentence_id: sec02-text-to-music-generation-04

> MuseCoco uses attributes as an explicit bridge from text to symbolic music.

日本語訳:
MuseCoco は、テキストと symbolic music の間に明示的な音楽属性を挟むことで、自然な入力と高い制御性を両立しようとしている。

解説:
要点:
この subsection の結論は、直接 text-to-music するより、text-to-attribute-to-music に分ける方が扱いやすいという主張である。

論文全体での役割:
次の controllable music generation の議論へ自然につなげている。

具体例・直感:
属性を橋にすることで、text の曖昧さを一度音楽的に整理してから生成へ渡せる。

^sec02-text-to-music-generation-04

### Controllable Music Generation

#### 第1文
sentence_id: sec02-controllable-music-generation-01

> Prior controllable generation uses conditions like emotion, style, structure, chords, and instruments.

日本語訳:
従来の controllable music generation では、emotion、style、structure、chord、instrumentation などを条件にした生成が広く研究されてきた。

解説:
要点:
この節では controllability 自体は新しくないことを確認している。条件付き VAE、GAN、diffusion など、多様な条件付け手法が既に存在する。

論文全体での役割:
MuseCoco は controllable generation の系譜に属するが、text と属性を接続する点で独自性があることを示す準備になっている。

具体例・直感:
「悲しい曲」「このアーティスト風」「この和音進行」といった制御は従来から個別には扱われていた。

^sec02-controllable-music-generation-01

#### 第2文
sentence_id: sec02-controllable-music-generation-02

> However, previous methods often cover only a few aspects and require fixed attribute inputs.

日本語訳:
しかし既存手法は、制御できる音楽要素が少数に限られたり、あらかじめ決められた属性入力しか受け付けなかったりすることが多い。

解説:
要点:
一般ユーザは複数の要求を同時に持つが、先行研究は単一要素制御や限定的な条件に寄りがちだった。これでは表現力も応用範囲も狭くなる。

論文全体での役割:
MuseCoco が multi-attribute control を重視する理由を支えている。

具体例・直感:
emotion だけ、style だけ、chord だけ、という制御では、実際の作曲要求には足りないことが多い。

^sec02-controllable-music-generation-02

#### 第3文
sentence_id: sec02-controllable-music-generation-03

> Text is a practical interface because users can express complex requests in natural language.

日本語訳:
テキストは、ユーザが複雑な要望を自然言語で表現できるという点で、実用的かつ普及したインターフェースである。

解説:
要点:
著者は text を単なる補助情報ではなく、ユーザに最も近い制御媒体として位置づけている。text-to-image など他分野でも広く採用されていることを引き合いに出している。

論文全体での役割:
制御生成の入力を text にすることの妥当性を補強している。

具体例・直感:
数値属性を手で全部埋めるより、「悲しいけれど少し希望があるワルツ」の方が人には書きやすい。

^sec02-controllable-music-generation-03

#### 第4文
sentence_id: sec02-controllable-music-generation-04

> MuseCoco combines text accessibility with attribute-level explicit control.

日本語訳:
MuseCoco は、テキスト入力の扱いやすさと、属性レベルの明示的制御の両方を組み合わせることで、既存研究の弱点を補っている。

解説:
要点:
この節のまとめは、text と attributes のどちらか一方を選ぶのではなく、両者を橋渡しすることに MuseCoco の意義があるという点である。

論文全体での役割:
Method セクションへ向かうための問題設定の締めになっている。

具体例・直感:
text の表現力と attribute の明確さを両取りする設計だと理解すると、MuseCoco の立ち位置が見えやすい。

^sec02-controllable-music-generation-04

## 全体の流れ

- text-to-music 研究の主流が audio generation 側にあることを整理する。
- symbolic text-to-music の既存手法の限界を示す。
- controllable music generation の既存条件とその不足を整理する。
- text の使いやすさと attribute 制御をつなぐ MuseCoco の立場を導く。
