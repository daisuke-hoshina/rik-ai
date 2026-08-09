---
paper_id: paper-2026-sketchsong
section_id: related-work
section_order: 2
title: Related Work
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 22
created: 2026-08-08
updated: 2026-08-08
---

# Related Work

## 精読

### 第1文
sentence_id: sec02-01

> Song Generation. Early song generation systems either modeled songs directly in raw or mixed audio, or relied on relatively coarse vocal–accompaniment decomposition.

日本語訳:
初期の歌生成システムは、歌を生の音声または混合音声のまま直接モデル化するか、あるいは比較的粗いボーカルと伴奏の分解に依存していた。

解説:
要点:
初期の手法は、波形を直接扱うか、せいぜい大まかな歌声・伴奏分離に頼っていた。

論文全体での役割:
関連研究の冒頭として、歌生成研究の初期段階を概観する。

具体例・直感:
曲全体をそのまま扱うか、ざっくり分けるだけで、細かな構造設計まではしていないイメージ。

^sec02-01

### 第2文
sentence_id: sec02-02

> Jukebox (Dhariwal et al., 2020 ) demonstrated hierarchical raw-audio song generation with VQ-VAE compression and autoregressive Transformers.

日本語訳:
Jukebox [6] は、VQ-VAEによる圧縮と自己回帰Transformerを用いて、階層的な生音声ベースの歌生成を実現した。

解説:
要点:
Jukebox は、音声を離散圧縮しながら階層的に歌を生成した代表例である。

論文全体での役割:
初期の大規模な高品質生成手法の代表例として挙げる。

具体例・直感:
まず粗い表現で全体像を作り、その後に細部を埋めるように音を組み立てる。

^sec02-02

### 第3文
sentence_id: sec02-03

> More recent systems, including SongCreator (Lei et al., 2024 ), LeVo (Lei et al., 2025 ), DiffRhythm (Ning et al., 2025 ), DiffRhythm 2 (Jiang et al., 2025 ), SongBloom (Yang et al., 2025 ), Muse (Jiang et al., 2026 ), and ACE-Step (Gong et al., 2026 ), have substantially improved full-song generation quality and controllability.

日本語訳:
SongCreator（Lei et al., 2024）、LeVo（Lei et al., 2025）、DiffRhythm（Ning et al., 2025）、DiffRhythm 2（Jiang et al., 2025）、SongBloom（Yang et al., 2025）、Muse（Jiang et al., 2026）、ACE-Step（Gong et al., 2026）などのより新しいシステムは、フルソング生成の品質と制御性を大きく向上させている。

解説:
要点:
最近の手法は、曲全体の生成品質と、条件に従わせる制御性の両方を大幅に改善している。

論文全体での役割:
Related Work で、フルソング生成分野の近年の進展をまとめ、以降の議論の前提を作る。

具体例・直感:
以前よりも、歌全体のつながりや自然さが良くなり、歌詞や構成の指定にも従いやすくなった、という流れを示している。

^sec02-03

### 第4文
sentence_id: sec02-04

> Seed-Music (Bai et al., 2024 ) presents a suite of hybrid autoregressive and diffusion systems supporting vocal music generation and interactive editing from multi-modal conditions.

日本語訳:
Seed-Music [3] は、マルチモーダル条件からのボーカル音楽生成と対話的編集を支える、ハイブリッドな自己回帰・拡散システム群を提示している。

解説:
要点:
Seed-Music は、複数種類の条件を使って歌もの音楽を生成し、対話的に編集できる仕組みを持つ。

論文全体での役割:
編集可能で対話的な生成の例として位置づける。

具体例・直感:
テキストや他の手がかりを使って作り、あとから部分修正もしやすい構成。

^sec02-04

### 第5文
sentence_id: sec02-05

> YuE (Yuan et al., 2025 ) scales open foundation models for long-form music generation with large language model backbones.

日本語訳:
YuE [33] は、大規模言語モデルをバックボーンとして用い、長尺の音楽生成に向けてオープンな基盤モデルをスケールさせている。

解説:
要点:
YuE は、言語モデル系のバックボーンを使って長い音楽を生成する基盤モデルを拡張している。

論文全体での役割:
長文脈・長尺生成へのスケーリング路線を示す。

具体例・直感:
言語モデルの長い文脈保持を、長い曲の一貫性維持に活かす発想。

^sec02-05

### 第6文
sentence_id: sec02-06

> However, these systems generally do not combine explicit song-level planning with finer-grained track refinement in the way targeted by SketchSong.

日本語訳:
しかし、これらのシステムは一般に、SketchSong が狙うような、明示的な曲レベルの計画と、より細粒度なトラックの洗練を組み合わせてはいない。

解説:
要点:
既存システムは、曲全体の計画と各トラックの細かな磨き込みを同時に扱うわけではない。

論文全体での役割:
SketchSong の必要性を示すギャップ提示。

具体例・直感:
まず曲の設計図を作ってから、各パートを詰める二段構えがまだ弱い、という指摘。

^sec02-06

### 第7文
sentence_id: sec02-07

> Hierarchical Planning and Structured Control.

日本語訳:
階層的計画と構造化制御。

解説:
要点:
この小節は、細部をいきなり生成するのではなく、高レベルの計画や構造化された条件付けで音楽を制御する系統を扱う。

論文全体での役割:
Related Work 内の小見出しとして、この後に続く関連手法群の分類軸を提示する。

具体例・直感:
まず曲全体の設計図を作り、その後に各部分を埋めていく、という発想を表している。

^sec02-07

### 第8文
sentence_id: sec02-08

> Intermediate representations and structured controls have become an important direction in music generation.

日本語訳:
階層的計画と構造化制御。中間表現と構造化された制御は、音楽生成において重要な方向性となっている。

解説:
要点:
中間表現を使った計画と制御は、音楽生成の重要な流れである。

論文全体での役割:
関連研究の次のトピックとして、計画・制御系の研究群へ橋渡しする。

具体例・直感:
完成音をいきなり出すのではなく、コードや構造などの中間段階を挟むと扱いやすい。

^sec02-08

### 第9文
sentence_id: sec02-09

> MusicLM (Agostinelli et al., 2023 ) uses semantic-to-acoustic generation with MuLan-based conditioning.

日本語訳:
MusicLM [1] は、MuLan ベースの条件付けを用いた semantic-to-acoustic 生成を採用している。

解説:
要点:
MusicLM は、意味情報を音響に変換する生成を、MuLan による条件付けで行う。

論文全体での役割:
構造化条件による生成の代表例として挙げる。

具体例・直感:
テキストなどの意味を与えると、その内容に合う音を出す方式。

^sec02-09

### 第10文
sentence_id: sec02-10

> MusicFlow (Prajwal et al., 2024 ) adopts a cascaded flow-matching design that first generates semantic features from text and then acoustic features from semantics, reinforcing the now-common pattern of splitting generation into a semantic stage and an acoustic stage.

日本語訳:
MusicFlow [20] は、まずテキストから意味特徴を生成し、次にその意味特徴から音響特徴を生成する段階的な flow matching 設計を採用しており、生成を意味段階と音響段階に分けるという、現在では一般的な構成を後押ししている。

解説:
要点:
段階的生成によって、テキストから音楽を直接作るよりも扱いやすい中間表現を挟めることを示している。

論文全体での役割:
関連研究として、階層的生成や中間表現の流れを紹介する。

具体例・直感:
まず曲の設計図のような意味特徴を作り、その後に波形や音色に近い具体的な音響特徴へ落とし込むイメージ。

^sec02-10

### 第11文
sentence_id: sec02-11

> MusiCoT (Lam et al., 2025 ) introduces CoT-style latent musical thoughts, where CLAP-derived latent representations serve as an analyzable intermediate planning sequence ahead of audio-token generation.

日本語訳:
MusiCoT [13] は CoT 風の潜在的な音楽的思考を導入し、CLAP 由来の潜在表現を、音声トークン生成の前に解釈可能な中間計画列として用いる。

解説:
要点:
潜在空間に計画の列を置くことで、生成前の思考過程を可視化・解釈できるようにしている。

論文全体での役割:
中間計画を使う既存研究の例として位置づける。

具体例・直感:
いきなり曲を出すのではなく、まず「こういう雰囲気、こういう構成」といったメモを内部で並べてから音を作る感じ。

^sec02-11

### 第12文
sentence_id: sec02-12

> SongBloom (Yang et al., 2025 ) applies sketch-based intermediate generation to full songs, and SegTune (Cai et al., 2025 ) enables segment-level structured control.

日本語訳:
SongBloom [29] はスケッチベースの中間生成を楽曲全体に適用し、SegTune [4] はセグメント単位の構造化された制御を可能にする。

解説:
要点:
楽曲全体や区間ごとに、中間的なスケッチや構造情報を使って制御できることを示している。

論文全体での役割:
細かな生成制御へ広がる関連研究を並べる。

具体例・直感:
全体のラフ案を先に作る方式と、曲の各区間ごとに指示を与える方式の両方がある、という整理。

^sec02-12

### 第13文
sentence_id: sec02-13

> On the controllability side, JASCO (Tal et al., 2024 ) combines global text control with local, time-aligned conditioning from symbolic or audio-derived signals such as chords, melody, and drum tracks.

日本語訳:
制御可能性の面では、JASCO [23] は、和音・旋律・ドラムトラックのような記号信号または音声由来信号による局所的で時間整合な条件付けと、グローバルなテキスト制御を組み合わせている。

解説:
要点:
全体のテキスト条件に加えて、時間に沿った局所条件を入れることで、より細かい制御を実現している。

論文全体での役割:
controllability に関する代表例として挙げる。

具体例・直感:
曲全体の説明文に加えて、特定の小節だけコード進行やドラムを指定して、そこを狙ってコントロールするイメージ。

^sec02-13

### 第14文
sentence_id: sec02-14

> MusiConGen (Lan et al., 2024 ) extends MusicGen (Copet et al., 2023 ) with temporally aligned rhythm and chord control, while Mustango (Melechovsky et al., 2024 ) enriches textual prompts with music-theoretic attributes such as beats, tempo, key, and chord progression.

日本語訳:
MusiConGen（Lan et al., 2024）は MusicGen（Copet et al., 2023）を拡張し、時間的に整合したリズムとコードの制御を加えている。一方 Mustango（Melechovsky et al., 2024）は、ビート、テンポ、キー、コード進行といった音楽理論的属性をテキストプロンプトに付加している。

解説:
要点:
一つの系統はリズムやコードを時間整合的に制御し、別の系統はテキスト条件に音楽理論情報を埋め込んで制御性を高めている。

論文全体での役割:
構造化された条件付けで生成を制御する既存研究の具体例を挙げる。

具体例・直感:
「このタイミングでこの和音」「このテンポで」といった指定を与えることで、単なる文章指示よりも狙った音楽に近づける。

^sec02-14

### 第15文
sentence_id: sec02-15

> These works show the value of intermediate abstractions for long-range coherence and controllability, but they either target general music generation, rely on externally specified controls, or do not connect song-level planning to later fine-grained track modeling.

日本語訳:
これらの研究は、長距離の一貫性と制御可能性に対して中間抽象化が有効であることを示しているが、対象が一般的な音楽生成であったり、外部から与えられる制御に依存していたり、あるいは曲レベルの計画を後段の細粒度なトラックモデリングに結び付けていなかったりする。

解説:
要点:
中間表現は有効だが、曲レベルの計画から細かなトラック生成まで一貫してつなぐ点は不足している。

論文全体での役割:
先行研究の限界をまとめ、次の提案の必要性を示す。

具体例・直感:
大づかみの設計図はあるが、それが各楽器トラックの具体的な作り方まできれいに連動していない、という指摘。

^sec02-15

### 第16文
sentence_id: sec02-16

> In contrast, SketchSong predicts compact song-level sketch tokens and uses them as an internal planning stage before detailed song synthesis.

日本語訳:
これに対して Sketch-Song は、コンパクトな曲レベルのスケッチトークンを予測し、それを詳細な楽曲合成の前段にある内部計画段階として用いる。

解説:
要点:
Sketch-Song は外部条件ではなく内部のスケッチトークンを計画表現として使う点が特徴である。

論文全体での役割:
自分たちの手法の対比を明確にする。

具体例・直感:
完成曲をいきなり作るのではなく、短い要約メモを先に作ってから、そのメモを元に詳細化していく。

^sec02-16

### 第17文
sentence_id: sec02-17

> Part-Aware and Multi-Track Modeling.

日本語訳:
パート認識型・マルチトラックモデリング。

解説:
要点:
この小節は、楽曲を役割の異なるパートや複数トラックとして捉え、それぞれを区別しながら扱う手法群を示す。

論文全体での役割:
Related Work 内の別の小見出しとして、曲の内部構造に着目する研究を分類する。

具体例・直感:
ボーカル、ドラム、ベース、伴奏のように、曲を一枚の音ではなく複数の役割の層として見る考え方を表している。

^sec02-17

### 第18文
sentence_id: sec02-18

> Explicit modeling of musical parts is important for arrangement quality and controllability.

日本語訳:
パート認識型およびマルチトラックモデリング。音楽の各パートを明示的にモデル化することは、アレンジの品質と制御可能性にとって重要である。

解説:
要点:
各パートを分けて扱うことが、良い編曲と操作しやすさに直結する。

論文全体での役割:
新しい小節の見出しとして、パート単位モデリングの議論へ移る導入。

具体例・直感:
ドラム、ベース、メロディを一つの塊としてではなく、別々の役割として扱うと、曲作りの調整がしやすくなる。

^sec02-18

### 第19文
sentence_id: sec02-19

> SongCreator (Lei et al., 2024 ) and LeVo (Lei et al., 2025 ) separate vocals and accompaniment, with LeVo further coupling mixed-token and dual-track modeling in a two-stage framework built on a specialized music codec (Xu et al., 2025b ).

日本語訳:
SongCreator [16] と LeVo [15] はボーカルと伴奏を分離しており、LeVo はさらに、特化した音楽コーデック [28] を基盤とする二段階フレームワークの中で、混合トークンと二重トラックのモデリングを結び付けている。

解説:
要点:
既存研究では、ボーカルと伴奏を分けて扱うことで生成を制御しやすくしている。

論文全体での役割:
Related Work で、既存の分離型・マルチトラック型生成手法の流れを具体例で示す文。

具体例・直感:
歌をひとまとめに作るのではなく、歌声と伴奏を別々に扱うと、各要素をより細かく制御できる。LeVo はそれをさらに段階的に学習している。

^sec02-19

### 第20文
sentence_id: sec02-20

> Beyond dual-track formulations, JEN-1 Composer (Yao et al., 2025b ) models conditional generation over multiple tracks for human–AI co-composition, StemGen (Parker et al., 2024 ) generates missing stems conditioned on an existing context mix, and VersBand (Zhang et al., 2025 ) decomposes song creation into dedicated vocal and accompaniment modules.

日本語訳:
二重トラックの枠組みを超えて、JEN-1 Composer [31] は人間とAIの共作のために複数トラック上で条件付き生成を行い、StemGen [19] は既存のコンテキストとなるミックスを条件として不足しているステムを生成し、VersBand [34] は楽曲生成をボーカル用と伴奏用の専用モジュールに分解している。

解説:
要点:
関連研究は、複数トラックの条件付き生成や、欠けたステムの補完、モジュール分割による生成へと広がっている。

論文全体での役割:
Related Work で、マルチトラック生成の代表的な派生方向を列挙する文。

具体例・直感:
ある曲の一部を手がかりに別のパートを補ったり、人間とAIで別々のトラックを分担して作るような発想を示している。

^sec02-20

### 第21文
sentence_id: sec02-21

> These works highlight the benefits of part-aware generation, but fine-grained track organization remains relatively limited in end-to-end song generation.

日本語訳:
これらの研究はパートを意識した生成の利点を示しているが、エンドツーエンドの楽曲生成におけるきめ細かなトラック編成は、なお比較的限られている。

解説:
要点:
パート別生成は有効だが、最初から最後まで一貫して細粒度のトラック構造を扱う手法はまだ少ない。

論文全体での役割:
先行研究の成果を認めつつ、本研究が解くギャップを明確にするまとめの文。

具体例・直感:
ボーカルと伴奏を分けるだけでは十分でなく、ドラムやベースなども含めてもっと細かく設計できる余地がある、ということ。

^sec02-21

### 第22文
sentence_id: sec02-22

> SketchSong extends this direction by refining songs into four explicit tracks—vocals, bass, drums, and other instruments—while coupling this finer-grained track modeling with song-level sketch planning.

日本語訳:
SketchSong はこの方向を拡張し、楽曲をボーカル、ベース、ドラム、その他の楽器という4つの明示的なトラックに細分化するとともに、そのより細粒度なトラックモデリングを楽曲レベルのスケッチ計画と結び付けている。

解説:
要点:
SketchSong は4トラックの明示的な構成と、楽曲全体のスケッチ計画を組み合わせて、より細かな制御を実現する。

論文全体での役割:
Related Work の締めとして、本研究手法が先行研究より進んでいる点を示す文。

具体例・直感:
曲全体の設計図を先に描き、そのうえで各パートを4つに分けて作ることで、全体構成と細部の両方を扱える。

^sec02-22

## 全体の流れ

- arXiv公式HTMLの構造化本文でPDF抽出順を照合・補正済み。
