---
paper_id: paper-2025-segment-factorized-full-song-generation-on-symbolic-piano-music
section_id: methodology
section_order: 2
title: Methodology
status: complete
coverage_status: complete
source_sentence_count: 28
created: 2026-04-18
updated: 2026-04-18
---

# Methodology

## 精読

### Segment-Factorized Full-Song Generation

#### 第1文
sentence_id: sec02-segment-factorized-full-song-generation-01

> SFS focuses on transforming a fixed music structure into a complete song while adhering to specified themes.

日本語訳:
- SFS は、与えられた音楽構造を、指定されたテーマに従いながら完全な一曲へ変換することに焦点を当てている。

解説:
要点:
- ここで重要なのは、`fixed music structure` と `specified themes` の 2 点である。
- 構造はモデルが自由に決めるのではなく、外から与えられる前提に立っている。
- さらに、単に構造を埋めるだけでなく、seed や theme のような曲の核にも従うことを狙っている。

論文全体での役割:
- この文は、SFS の問題設定が「構造条件付き full-song generation」であることを最初に明示している。

具体例・直感:
- あなたの研究でいう `SEC schedule` に従って曲全体を生成する設定にかなり近い。

^sec02-segment-factorized-full-song-generation-01

#### 第2文
sentence_id: sec02-segment-factorized-full-song-generation-02

> Therefore, we assume that the music structure is provided by the user.

日本語訳:
- したがって、音楽構造はユーザーから与えられるものと仮定する。

解説:
要点:
- `music structure` は、脚注で musical form と segment lengths の組み合わせだと説明されている。
- つまり、A が何小節、B が何小節、というようなセクションの並びと長さを指す。
- この論文は、構造そのものを自動発見するのではなく、与えられた構造に沿って曲を作る立場に立っている。

論文全体での役割:
- この文は、SFS が受け取る条件のうち、もっとも重要な前提である構造入力を明確にしている。

具体例・直感:
- `A 2小節 -> B 2小節 -> A 1小節 -> B 2小節` のような並びを人が与え、それに従って生成するイメージである。

^sec02-segment-factorized-full-song-generation-02

#### 第3文
sentence_id: sec02-segment-factorized-full-song-generation-03

> Given a song with N bars {B1, B2, . . . , BN} and M segments, we represent its structure as (ŝ1:M, ê1:M, l̂1:M), where (ŝi, êi, l̂i) denote the start bar, end bar, and label of the ith segment, respectively, indexed from the beginning of the song.

日本語訳:
- N 小節からなる曲と M 個のセグメントが与えられたとき、その構造を `(ŝ1:M, ê1:M, l̂1:M)` と表し、各 `(ŝi, êi, l̂i)` は曲頭から数えた第 i セグメントの開始小節、終了小節、ラベルを表す。

解説:
要点:
- ここでは構造の記法を定義している。
- `ŝi` は開始小節、`êi` は終了小節、`l̂i` はセグメント種別のラベルである。
- SFS は構造を曖昧に扱うのではなく、各セグメントの位置と種類を明示的な変数として保持している。

論文全体での役割:
- この文は、以後の確率分解や context 選択で使う構造表現の基礎を与えている。

具体例・直感:
- `Segment 1 = bars 1-2, label A`、`Segment 2 = bars 3-4, label B` のような情報を、構造の正規形として保持していると考えるとわかりやすい。

^sec02-segment-factorized-full-song-generation-03

#### 第4文
sentence_id: sec02-segment-factorized-full-song-generation-04

> Rather than generating music strictly in chronological order, our model is capable of generating segments in an arbitrary order.

日本語訳:
- 我々のモデルは、音楽を厳密に時系列順で生成するのではなく、セグメントを任意の順序で生成できる。

解説:
要点:
- 通常の自己回帰生成は `1小節目 -> 2小節目 -> 3小節目` のように時間順にしか進めない。
- SFS はその制約を外し、segment 単位で任意順生成を可能にしている。
- これは人間の作曲が必ずしも頭から順番に進まないことを踏まえた設計である。

論文全体での役割:
- この文は、SFS の大きな特徴である `arbitrary order generation` を導入している。

具体例・直感:
- 先にサビを書き、次に冒頭を埋め、最後に中間部を書くような作曲の流れに近い。

^sec02-segment-factorized-full-song-generation-04

#### 第5文
sentence_id: sec02-segment-factorized-full-song-generation-05

> Let {o1, . . . , oM} denote the order in which the segments are generated.

日本語訳:
- `{o1, ..., oM}` を、セグメントが生成される順序を表す変数として定義する。

解説:
要点:
- `o1, ..., oM` は、どのセグメントを何番目に生成するかを表す順序変数である。
- 構造上の順番と生成順は別物であり、ここで後者を明示している。

論文全体での役割:
- この文は、任意順生成を数式の中で扱うための記法を導入している。

具体例・直感:
- `o1:4 = (2, 1, 4, 3)` なら、2 番目のセグメントを最初に、1 番目を次に、4 番目をその次に生成することを意味する。

^sec02-segment-factorized-full-song-generation-05

#### 第6文
sentence_id: sec02-segment-factorized-full-song-generation-06

> Using this order, we define the annotations si = ŝoi, ei = êoi, and li = l̂oi, so that (si, ei, li) specifies the ith segment to be generated.

日本語訳:
- この順序を用いて、`si = ŝoi`、`ei = êoi`、`li = l̂oi` と定義し、`(si, ei, li)` が生成順で見た第 i セグメントを指定するようにする。

解説:
要点:
- 元の `ŝ, ê, l̂` は曲の構造順で定義されている。
- ここではそれを生成順に並び替えた `s, e, l` を定義している。
- これによって、「今まさに生成する i 番目の segment はどこにあり何ラベルか」を簡潔に書ける。

論文全体での役割:
- この文は、以後の確率分解で「生成順ベースの segment」を扱うための準備をしている。

具体例・直感:
- 曲の地図そのものと、実際に埋めていく作業順を分けて管理しているイメージである。

^sec02-segment-factorized-full-song-generation-06

#### 第7文
sentence_id: sec02-segment-factorized-full-song-generation-07

> We can then factorize the joint probability of the entire song as:

日本語訳:
- これによって、曲全体の同時確率を次のように分解できる。

解説:
要点:
- ここから式 (1) に入り、full-song generation を segment 単位の確率に分解する。
- 著者がやりたいのは、曲全体を一気に扱うのではなく、segment ごとの条件付き生成として扱うことである。

論文全体での役割:
- この文は、SFS の確率モデルの中核である joint probability factorization への導入である。

具体例・直感:
- 一曲を一発で出すのではなく、「次のセグメントをどう出すか」を順に積み上げて一曲を作る考え方である。

^sec02-segment-factorized-full-song-generation-07

#### 第8文
sentence_id: sec02-segment-factorized-full-song-generation-08

$$
P(B_{1:N} \mid \hat{s}_{1:M}, \hat{e}_{1:M}, \hat{l}_{1:M})
= \prod_{i=1}^{M} P\left(B_{s_i:e_i} \mid B_{s_1:e_1}, \ldots, B_{s_{i-1}:e_{i-1}}, s_{1:M}, e_{1:M}, l_{1:M}\right)
$$

日本語訳:
- 構造 `(ŝ1:M, ê1:M, l̂1:M)` が与えられたときの曲全体 `B1:N` の生成確率は、各セグメント `Bsi:ei` を、すでに生成済みのセグメント群と全体構造に条件付けた確率の積として表せる。

解説:
要点:
- 式 (1) は、「曲全体の確率 = 各 segment の条件付き確率の積」と表している。
- 条件には、すでに生成した segment だけでなく、曲全体の構造情報 `s1:M, e1:M, l1:M` も入る。
- つまり SFS は、次を出すときに過去の音列だけでなく、まだ先も含めた全体構造を知っている。

論文全体での役割:
- この式は、SFS が構造条件付き full-song generation をどう形式化しているかを示す中心式である。

具体例・直感:
- 普通の左から右の自己回帰よりも、「完成図を見ながら次の section を書く」設計に近い。

^sec02-segment-factorized-full-song-generation-08

#### 第9文
sentence_id: sec02-segment-factorized-full-song-generation-09

> For simplicity, we refer to the ith segment Bsi:ei as Segi in the following discussion.

日本語訳:
- 以後の議論では、i 番目に生成するセグメント `Bsi:ei` を `Segi` と呼ぶ。

解説:
要点:
- これは単純な略記であり、数式や説明を読みやすくするためのものだ。
- 以後の `Segi` は「i 番目に生成する対象のセグメント」を意味する。

論文全体での役割:
- この文は、後続の context 定義や近似式を簡潔に書くための記号整理である。

具体例・直感:
- 長い添字表記の代わりに「今書く segment」と呼ぶラベルを付けた、と考えればよい。

^sec02-segment-factorized-full-song-generation-09

#### 第10文
sentence_id: sec02-segment-factorized-full-song-generation-10

> From our observations, musicians tend to focus on the main musical idea while selectively attending to specific contexts to ensure coherence across the song.

日本語訳:
- 著者たちの観察によれば、音楽家は曲全体の一貫性を保つために、主たる音楽的アイデアを意識しながら、特定の文脈だけを選択的に参照する傾向がある。

解説:
要点:
- ここで著者は、人間の作曲行動をモデル設計の動機としている。
- 人は全履歴を均等に全部見るのではなく、主題や関連部分など意味的に重要な文脈だけを見る。
- この観察が SFS の selective context 設計の直感的な根拠になっている。

論文全体での役割:
- この文は、単純な全履歴参照ではなく、relevant context selection を行う理由を与えている。

具体例・直感:
- 作曲時に、直前部分、対応する前の A セクション、seed など必要な箇所だけ見返す感覚である。

^sec02-segment-factorized-full-song-generation-10

#### 第11文
sentence_id: sec02-segment-factorized-full-song-generation-11

> Inspired by this, we define four types of essential information (referred to as the context): Left, Right, Seed, and Ref.

日本語訳:
- この発想に基づき、著者たちは重要な情報を表す 4 種類の context、すなわち Left、Right、Seed、Ref を定義する。

解説:
要点:
- ここで SFS の最重要アイデアが導入される。
- context を一様なひと塊として扱わず、役割の異なる 4 種類に分けている。
- これが `文脈を一様に扱わない` という SFS の設計の中心である。

論文全体での役割:
- この文は、後続のモデル設計で使う核心概念 `Left / Right / Seed / Ref` を導入している。

具体例・直感:
- 「全部の過去を見せる」のではなく、「何を見せるべきか」を設計として明示した形である。

^sec02-segment-factorized-full-song-generation-11

#### 第12文
sentence_id: sec02-segment-factorized-full-song-generation-12

> Here, Left and Right denote the nearest existing segments to the left and right of the target segment, Seed represents the segment carrying the main idea of the song, and Ref is a reference segment with the same label among the existing segments.

日本語訳:
- Left と Right は対象セグメントの左右で最も近い既存セグメントを表し、Seed は曲の主要アイデアを担うセグメント、Ref は既存セグメントの中で対象と同じラベルを持つ参照セグメントを表す。

解説:
要点:
- `Left` は左側の最近傍文脈、`Right` は右側の最近傍文脈である。
- `Seed` は曲全体の main idea を担う中心的セグメントである。
- `Ref` は target と同じ label を持つ参照セグメントであり、section-level coherence に重要である。

論文全体での役割:
- この文は、4 種類の context の意味づけを明示し、どの文脈が何を担うかを定義している。

具体例・直感:
- `Ref` は「以前に出た同じ A セクションを見る」に対応し、あなたの研究でいう `同一 SEC ラベル参照` にかなり近い。

補足メモ:

| 項目 | 人手指定か | どう決まるか | 備考 |
| --- | --- | --- | --- |
| `structure` (`start / end / label`) | はい | ユーザーが与える | SFS の基本条件である。 |
| `Seed` | 基本的にははい | ユーザーが与える短い seed segment | オプション入力である。 |
| `Left` | いいえ | 現在の target segment の左側にある最も近い既存 segment を自動抽出する | 生成順に依存する。 |
| `Right` | いいえ | 現在の target segment の右側にある最も近い既存 segment を自動抽出する | 生成順に依存する。 |
| `Ref` | いいえ | 既存 segment のうち target と同じ label を持つものを自動抽出する | 同一ラベル参照に対応する。 |

- 一言でまとめると、人が与えるのは `structure` と必要なら `Seed` であり、モデルが自動で選ぶのは `Left / Right / Ref` である。
- もう少し厳密に言うと、`Left / Right / Ref` は完全に自由学習で決まるのではなく、与えられた構造と、その時点までの生成済み segment に基づいて選ばれる参照文脈である。

^sec02-segment-factorized-full-song-generation-12

#### 第13文
sentence_id: sec02-segment-factorized-full-song-generation-13

> The precise definition of the context is provided in Appendix A.

日本語訳:
- context の厳密な定義は付録 A に示されている。

解説:
要点:
- Left / Right / Seed / Ref は曖昧な概念ではなく、付録で明示的に定義されている。
- つまり著者は、relevance の判断を完全に学習任せにせず、ある程度ルールベースに設計している。

論文全体での役割:
- この文は、context selection が明示的規則を持つ設計であることを示している。

具体例・直感:
- 「関連文脈だけ見る」と言っても、何が関連かは構造に基づいて決める仕組みになっている。

^sec02-segment-factorized-full-song-generation-13

#### 第14文
sentence_id: sec02-segment-factorized-full-song-generation-14

> Instead of attending to all previously generated tokens, the model attends to these four segments at the token level, while all existing segments are encoded into a compact representation through a global vision module G.

日本語訳:
- モデルは、過去に生成したすべてのトークンへ注意を向ける代わりに、この 4 つのセグメントをトークンレベルで参照し、その他の既存セグメント全体は global vision module G を通じてコンパクトな表現に符号化する。

解説:
要点:
- SFS は 2 系統の情報を使う。
- `Left / Right / Seed / Ref` は重要な少数文脈として token-level で高解像度に参照する。
- 一方で全既存セグメントは `G` によって粗い summary に圧縮し、全体像だけ保持する。

論文全体での役割:
- この文は、SFS のハイブリッド文脈設計、つまり `高解像度の重要文脈 + 低解像度の全体要約` を一文で述べている。

具体例・直感:
- 本当に重要な文脈は細かく読み、残りの全体像は鳥瞰図として持つ設計である。

^sec02-segment-factorized-full-song-generation-14

#### 第15文
sentence_id: sec02-segment-factorized-full-song-generation-15

> The approximated joint probability is formulated as:

日本語訳:
- この近似的な同時確率は次のように定式化される。

解説:
要点:
- ここから式 (2) に入り、式 (1) の理想的な確率分解を実際のモデル入力に合わせて近似する。
- 著者は、過去の全 segment 列に直接条件付ける代わりに、selected context と global summary に置き換えている。

論文全体での役割:
- この文は、SFS の実装可能な確率モデルへの橋渡しである。

具体例・直感:
- 理想式を、そのままでは重いので、実際に使える入力形式へ落とし直す段階だと考えればよい。

^sec02-segment-factorized-full-song-generation-15

#### 第16文
sentence_id: sec02-segment-factorized-full-song-generation-16

$$
P(B_{1:N} \mid s_{1:M}, e_{1:M}, l_{1:M})
\approx \prod_{i=1}^{M} P\left(\mathrm{Seg}_i \mid \mathrm{Left}_i, \mathrm{Right}_i, \mathrm{Seed}_i, \mathrm{Ref}_i, s_i, e_i, G(\mathrm{Seg}_{1:i-1}, s_{1:i-1}, e_{1:i-1})\right)
$$

日本語訳:
- 構造 `(s1:M, e1:M, l1:M)` が与えられたときの曲全体の生成確率は、各 `Segi` を `Lefti`、`Righti`、`Seedi`、`Refi`、位置情報 `(si, ei)`、および過去セグメント群の要約 `G` に条件付けた確率の積として近似される。

解説:
要点:
- i 番目のセグメントを生成するとき、モデルが使う条件は `Left / Right / Seed / Ref`、位置情報、そして `G` の summary である。
- 式 (1) では過去の全生成セグメント列そのものに条件付けていたが、式 (2) では重要文脈の抽出と global summary に置き換えている。
- これが SFS の核であり、効率と構造保持の両立を狙う近似である。

論文全体での役割:
- この式は、SFS が実際にどの条件情報で次の segment を生成するかを正式に示している。

具体例・直感:
- 「全部読む」のではなく、「本当に必要な数個の参照 + 全体の粗い地図」で次を作るモデルだと理解できる。

^sec02-segment-factorized-full-song-generation-16

#### 第17文
sentence_id: sec02-segment-factorized-full-song-generation-17

> where Lefti, Righti, Seedi, and Refi are token-level references extracted from previously generated segments Seg1:i that are most relevant to the current segment according to the given structure.

日本語訳:
- ここで `Lefti`、`Righti`、`Seedi`、`Refi` は、与えられた構造に従って現在のセグメントに最も関連すると判断された、既生成セグメント `Seg1:i` から抽出されるトークンレベルの参照である。

解説:
要点:
- 4 つの context は、すでに生成された segment の中から選ばれる。
- relevance は、学習任せに決まるのではなく、structure に基づいて選択される。
- したがって、構造差が本当に参照対象の差として効く設計になっている。

論文全体での役割:
- この文は、selected context が `構造ベースで選ばれる explicit reference` であることを明確にしている。

具体例・直感:
- あなたの研究でいう `correct / shuffle / other_song` の差が、参照設計にどう効くかという問いに近い。

補足メモ:

- Appendix A では、`Left_i` は `e_j <= s_i` を満たす既存 segment のうち終端が最も右にあるもの、`Right_i` は `s_j >= e_i` を満たす既存 segment のうち開始位置が最も左にあるものとして定義される。
- `Ref_i` は `j < i` かつ `l_j = l_i` を満たす既存 segment のうち最も早いもの、`Seed_i` は `i > 1` のとき `Seg_1` として与えられる。
- つまり `Left / Right / Ref` は学習で自由に検索される latent attention ではなく、`既生成 segment 群 + 与えられた構造` から規則的に切り出される explicit context である。
- 実装上は計算量を抑えるため、各 context は最大 8 bars に切り詰められる。`Left` は右端 8 bars、`Right / Seed / Ref` は左端 8 bars を残す。

- 訓練時には、まず 1 曲を segmentation し、生成順 `o` を構成する。論文では `all permutations` で学習すると書かれており、少なくとも学習時に多様な生成順を経験させることで、推論時の任意順生成に適応できるようにしている。
- 学習サンプルでは、target segment を 1 つ選び、その時点までに `既に生成済み` とみなした `Seg_{1:i-1}` から `Left / Right / Seed / Ref` を抽出して target を予測する。
- したがって訓練時の context は、`正解曲から作った疑似的な生成履歴` に基づく条件である。

- 生成時には、ユーザーが `structure` と必要なら `seed` を与え、任意の順で segment を埋めていく。
- ある target segment を生成するたびに、その時点で既に生成済みの segment 群から `Left / Right / Ref` を再計算して取り出し、generator `P` の encoder 側へ token-level context として与える。
- 同時に、既生成 segment 全体は `G` によって bar-level の粗い要約へ圧縮され、decoder 側の global summary として使われる。
- 一言で言うと、訓練時は `正解曲から疑似履歴を作って target を当てる` 学習であり、生成時は `自分がすでに作った segment から context を再抽出して次を埋める` 運用である。

^sec02-segment-factorized-full-song-generation-17

#### 第18文
sentence_id: sec02-segment-factorized-full-song-generation-18

> The global vision module G provides a coarse summary of all previously generated segments, giving the model awareness of the song’s overall content.

日本語訳:
- global vision module G は、これまでに生成されたすべてのセグメントの粗い要約を与え、モデルに曲全体の内容への awareness を与える。

解説:
要点:
- `G` は過去のすべての生成済みセグメントをまとめ、全体像を粗く伝える。
- 役割としては、局所・選択的な high-resolution context に対する、大域的・low-resolution な鳥瞰図である。
- これにより、細かな参照と全体の流れの両方を同時に扱える。

論文全体での役割:
- この文は、SFS における global summary 側の役割を締めくくっている。

具体例・直感:
- `Left / Right / Seed / Ref` が拡大鏡なら、`G` は曲全体を見渡す地図に相当する。

^sec02-segment-factorized-full-song-generation-18

### Tokenization

#### 第1文
sentence_id: sec02-tokenization-01

> We represent music using a frame-based representation.

日本語訳:
- 我々は音楽を frame-based representation で表現する。

解説:
要点:
- SFS は event-based ではなく、一定時間幅のフレームで音楽を表す方式を採用している。
- つまり「イベントが起きたときだけ token を置く」よりも、時間軸を先に細かく区切る立場である。

論文全体での役割:
- この文は、SFS の音楽表現がどのタイプの tokenization に属するかを示している。

具体例・直感:
- 楽譜を出来事の列ではなく、細かな時間グリッド上の状態として読むイメージである。

^sec02-tokenization-01

#### 第2文
sentence_id: sec02-tokenization-02

> The note onsets and offsets are first quantized into frames of length 1/8 beat.

日本語訳:
- 音符の onset と offset は、まず 1/8 beat 長のフレームへ量子化される。

解説:
要点:
- 時間解像度は 1 拍を 8 分割する細かさである。
- これは十分細かいタイミング表現を維持しつつ、連続時間を直接扱わないための折衷になっている。

論文全体での役割:
- この文は、frame-based representation の時間解像度を定めている。

具体例・直感:
- 完全な自由時間ではなく、細かいグリッドにノートの始点と終点を吸着させる設計である。

^sec02-tokenization-02

#### 第3文
sentence_id: sec02-tokenization-03

> For each frame, a frame token is added to the sequence, followed by note tokens representing the notes that onset at that frame, sorted in ascending pitch order.

日本語訳:
- 各フレームについて、まず frame token を系列に追加し、その後にそのフレームで onset した音符を表す note token を音高昇順で並べる。

解説:
要点:
- 各フレームでの系列は、`frame token -> その時点で始まる note tokens` という順で構成される。
- polyphony は、フレーム内で複数の note token を並べることで表現される。
- note を pitch 昇順で並べることで、フレーム内の順序を一意に近づけている。

論文全体での役割:
- この文は、frame-based representation を具体的な token sequence に落とし込むルールを説明している。

具体例・直感:
- 時系列は `Frame -> その瞬間に始まる音たち -> 次の Frame -> その瞬間に始まる音たち` と進んでいく。

^sec02-tokenization-03

#### 第4文
sentence_id: sec02-tokenization-04

> The sequence then continues with the frame token and note tokens of the next frame.

日本語訳:
- その系列は、次のフレームの frame token と note tokens へと続いていく。

解説:
要点:
- この文は、前文で説明したフレームごとの構成が時系列に沿って繰り返されることを述べている。
- 全体の token sequence は、フレーム単位の小さなブロックを連結した形になる。

論文全体での役割:
- この文は、frame-based sequence の反復構造を補足している。

具体例・直感:
- 1 フレームごとに同じ書式で系列を積み重ねていくイメージである。

^sec02-tokenization-04

#### 第5文
sentence_id: sec02-tokenization-05

> A note token is composed of three sub-tokens: pitch, velocity, and duration.

日本語訳:
- 各 note token は、pitch、velocity、duration の 3 つの sub-token から構成される。

解説:
要点:
- 音符は、高さ、強さ、長さの 3 要素に分解して表現される。
- Figure 2 の説明によると、これらは依存関係があるため、生成時には `pitch -> velocity -> duration` の順に逐次出力される。

論文全体での役割:
- この文は、note token の内部構造と、後続の生成ヘッド設計につながる表現単位を示している。

具体例・直感:
- 1 個の note は「どの音か」「どれくらい強く鳴らすか」「どれくらい伸ばすか」に分解されている。

^sec02-tokenization-05

#### 第6文
sentence_id: sec02-tokenization-06

> Positional information is encoded using model-specific embeddings.

日本語訳:
- 位置情報は、このモデル専用に設計された埋め込みによって符号化される。

解説:
要点:
- SFS は単純な絶対位置ではなく、モデル用の positional embedding を使っている。
- 重要なのは、token 順だけでなく、bar や segment の位置も意識した位置表現を工夫している点である。

論文全体での役割:
- この文は、tokenization の最後に、時空間的位置情報がどう扱われるかを示している。

具体例・直感:
- 音符列としての順番だけでなく、「曲のどこにあるか」をモデルが理解しやすいようにしている。

^sec02-tokenization-06

### Implementation

#### 第1文
sentence_id: sec02-implementation-01

> The model consists of two components: the global vision encoder G and the song generator P.

日本語訳:
- モデルは 2 つの構成要素、global vision encoder G と song generator P から成る。

解説:
要点:
- SFS 全体は、全体像を要約する `G` と、実際に segment を生成する `P` の二部構成である。
- これは 2.1 で出てきた `global summary + detailed context` の設計と対応している。

論文全体での役割:
- この文は、Methodology の後半でモデル実装を説明するための全体像を提示している。

具体例・直感:
- `G` は曲全体を粗く見る役、`P` は実際に segment を書く役である。

^sec02-implementation-01

#### 第2文
sentence_id: sec02-implementation-02

> The global vision encoder G employs a pretrained VAE encoder to embed each bar in Seg1:i−1, converting tokens into bar-level embeddings.

日本語訳:
- global vision encoder G は、事前学習済み VAE encoder を用いて `Seg1:i−1` の各小節を埋め込み、token を bar-level embedding へ変換する。

解説:
要点:
- `G` は長い token 列をそのまま扱わず、各 bar をまとまったベクトルへ圧縮する。
- これにより、曲全体を把握する計算を軽くできる。
- pretrained VAE encoder は、小節レベルの音楽内容をコンパクトに表す装置として使われている。

論文全体での役割:
- この文は、`G` がどのようにして全体要約を作るかを具体化している。

具体例・直感:
- 細かなノート列を全部保持する代わりに、「各小節の要約ベクトル」を並べて全体像を見る設計である。

^sec02-implementation-02

#### 第3文
sentence_id: sec02-implementation-03

> The generator P is a Transformer conditioned on two sources: (i) the global vision output, incorporated into the decoder via in-attention, and (ii) the context (Lefti, Righti, Seedi, Refi), provided through the generator’s encoder.

日本語訳:
- generator P は Transformer であり、2 種類の条件入力、すなわち decoder に in-attention で組み込まれる global vision output と、generator の encoder から与えられる context `(Lefti, Righti, Seedi, Refi)` に条件付けられる。

解説:
要点:
- `P` は 2 つの条件源を使う。
- 1 つは `G` が作った全体要約であり、生成中に常に全体鳥瞰図を参照する役割を持つ。
- もう 1 つは `Left / Right / Seed / Ref` であり、今の segment を書くために直接必要な詳細参照である。
- つまり `P` は「全体像」と「直接参照すべき重要文脈」の二層条件で動いている。

論文全体での役割:
- この文は、SFS の generator が context と global summary をどう統合するかを示す、Implementation の核心である。

具体例・直感:
- `G` が「曲全体として今どうなっているか」を教え、`Left / Right / Seed / Ref` が「今この segment を書くためにどこを見るべきか」を教える構図である。

^sec02-implementation-03

#### 第4文
sentence_id: sec02-implementation-04

> To represent positional information in both G and P, we apply positional encodings specifically designed for our model.

日本語訳:
- G と P の両方で位置情報を表すために、このモデル専用に設計された positional encoding を適用する。

解説:
要点:
- 位置情報は generator だけでなく global vision 側にも必要である。
- 単なる token 順ではなく、bar や segment、曲中での位置の違いをうまく表すために専用設計の positional encoding を使っている。

論文全体での役割:
- この文は、実装節の最後に、G と P の両方を支える位置表現の工夫を示している。

具体例・直感:
- `どの音か` だけでなく、`曲のどこにある音か` を両方のモジュールが理解できるようにしている。

^sec02-implementation-04

## 全体の流れ

- この節の全体像は、「曲全体をそのまま 1 本の長い系列として生成するのではなく、segment 単位に分け、各 segment をその時に本当に必要な文脈だけ見ながら生成する」という設計である。
- 2.1 では、問題設定、構造表現、任意順生成、joint probability の factorization、Left / Right / Seed / Ref と global vision を組み合わせた context 設計が説明される。
- 2.2 では、音楽を 1/8 beat 単位の frame 列として表し、各 frame の中で onset した音を pitch 順に並べ、各音を `pitch / velocity / duration` の 3 要素で表す tokenization が定義される。
- 2.3 では、`全体鳥瞰図を作る G` と `実際に segment を書く P` の二部構成が示され、G は bar-level に圧縮された全体情報を与え、P はそれに加えて Left / Right / Seed / Ref を詳細条件として受け取りながら segment を生成する。
- 核心は、重要文脈は高解像度で、全体像は低解像度で扱うというハイブリッド設計にある。
- WholeSong の diffusion より軽い Transformer ベースの実装にすることで、対話的利用や interactive editing に向く方向を目指している。

### 研究上の観点

- SFS は structure を token 列に埋め込むより、segment の `start / end / label` として別立てでかなり明示的に保持しており、SEC schedule と比較しやすい。
- `Ref` が target と同じ label を持つ参照セグメントとして定義されている点は、section-level coherence を保つ設計として自然であり、あなたの `同一 SEC ラベル参照` の関心に近い。
- SFS の最も強い仮説は、「全部を見る」のをやめて、構造に基づく relevant context selection を行う方が plan adherence に効く、というところにある。
- あなたの言葉に置き換えると、`plan に従わせるにはどういう文脈設計が効くか` を、モデル設計の中心課題として扱っている論文だと読める。

### 数式と研究対応

- SFS の式 (1) と (2) は `segment-level autoregressive factorization` として書かれている。
- それに対して、あなたの現在の主系統は、より単純な `token-level autoregressive factorization` として書くのが自然である。

$$
P(x_{1:T} \mid c)
= \prod_{t=1}^{T} P(x_t \mid x_{1:t-1}, c)
$$

- ここで `x1:T` は曲全体の token 列、`c` は与えられた SEC schedule や構造条件を表す。
- SEC schedule をより明示して書くなら、条件を `z` として次のように表せる。

$$
P(x_{1:T} \mid z)
= \prod_{t=1}^{T} P(x_t \mid x_{1:t-1}, z)
$$

- この形の読みは、「SEC schedule `z` を固定条件として与えたうえで、生成本体 `x` を左から右へ自己回帰で出す」である。
- SFS との違いは、SFS が `segment` を生成単位にし、`Left / Right / Seed / Ref / G` を条件として使うのに対し、あなたの現在の主系統は token 単位で prefix と SEC 条件に依存している点にある。
- 研究目的に寄せて言えば、あなたが本当に見たいのは単なる `P(x | z)` だけでなく、`与えた plan z が生成された構造 S(x) に本当に効いているか` である。

$$
S(x) \approx z
$$

$$
\mathrm{score}(x, z_{\mathrm{correct}})
>
\mathrm{score}(x, z_{\mathrm{shuffle}})
$$

$$
\mathrm{score}(x, z_{\mathrm{correct}})
>
\mathrm{score}(x, z_{\mathrm{other}})
$$

- つまり、あなたの研究の核は生成式そのものに加えて、`correct plan が shuffle / other より高く評価されるか` を cross-eval で検証する点にある。
- もし将来的に SFS に近い segment 単位の書き方へ寄せるなら、たとえば次のように書ける。

$$
P(X_{1:M} \mid Z_{1:M})
= \prod_{i=1}^{M} P(X_i \mid X_{1:i-1}, Z_{1:M})
$$

$$
P(X_{1:M} \mid Z_{1:M})
\approx \prod_{i=1}^{M} P(X_i \mid C^{\mathrm{rel}}_i, G(X_{1:i-1}), Z_i)
$$

- ここで `Xi` は第 `i` セグメントの音楽内容、`Zi` は対象セグメントの計画、`Crel_i` は正しい SEC 的に関連する参照文脈である。
- 要するに、SFS は `segment-level, selected-context`、あなたの現在の主モデルは `token-level, SEC-conditioned`、そして研究の本当のコアは `plan adherence の識別可能性` にある、と整理できる。

### Figure 1(a)

- Figure 1(a) は、曲を segment に分け、しかも時間順ではない順序で生成する様子を図示している。
- caption の例では、構造自体は `A, B, A, B` だが、生成順は `o1:4 = (2, 1, 4, 3)` なので、曲中順ではなく任意順で埋めていく。
- 図中の緑色の segment は `今まさに生成する target` を表し、青字で `Left / Right / Seed / Ref` の context が示される。
- 最後の段では、bar 5 の A を生成しようとしていて、左隣既存 segment が `Left`、右隣既存 segment が `Right`、同じ label A の既存 segment が `Ref`、主題核になる最初の segment が `Seed` になる。
- この図の要点は、SFS が「全部の過去を均等に見る」のではなく、「target segment に対して意味のある少数の context を抜き出す」ことを視覚的に示している点にある。
- あなたの観点で読むと、Figure 1(a) は `SEC schedule があり、対象 section に対してどの文脈が relevant かを明示し、同一ラベル参照 Ref がある` 図だと解釈できる。

### Figure 1(b)

- Figure 1(b) は、SFS が音楽をどのような token 列として表現しているかを示す図である。
- caption では、`orange = frame tokens`、`blue = note tokens`、`gray = inferred positions`、`[Duration 0] = 次の同音高 onset か次の bar line まで伸ばす` と説明されている。
- 図の流れは、譜例を 1/8 beat 単位の frame に切り、各 frame ごとに `F` という frame token を置き、その frame で始まる音を note token として並べる、というものである。
- note token 自体は `Pitch / Velocity / Duration` の 3 つの sub-token から成る。
- `[Duration 0]` は長さゼロではなく、明示 duration を持たず、次の同音高 onset か小節終端まで伸ばす特殊な記法である。
- あなたの REMI / TSD 系と比べると、SFS はかなり `frame-based` であり、イベント主導より時間グリッド主導の表現だといえる。

### Figure 2

- Figure 2 は、Segmented Full-Song Model 全体のアーキテクチャを示しており、大きく `Generator (P)` と `Global vision (G)` の 2 系統に分かれる。
- 右側の `G` は、生成済みセグメント全体を粗く要約するモジュールで、各 bar を pretrained VAE encoder で埋め込み、token 列を `bar-level embeddings` に圧縮する。
- 図としては、過去セグメントを入力し、VAE encoder と Transformer encoder blocks を通したあと、target segment に対応する部分を選んで token-level に expand し、Generator に渡す流れになっている。
- 直感的には、`G` は「ここまでの曲全体はざっくりこういう内容です」という鳥瞰図を Generator に渡す役割を持つ。
- 左側の `P` は、実際に target segment の token を生成する Transformer であり、2 種類の条件を受ける。
- 1 つは `global vision output` で、decoder に in-attention として入る全体要約である。
- もう 1 つは `Left / Right / Seed / Ref` で、generator の encoder 側から入る詳細な参照文脈である。
- したがって `P` は、`今どこまで書いたか` を self-attention で見つつ、`重要な参照文脈` を cross-attention で見て、さらに `曲全体の大域要約` も別経路で受け取る構造になっている。
- Figure 2 下部の出力 head では、`token type classifier`、`pitch classifier`、`velocity classifier`、`duration classifier` が分かれており、caption の説明どおり `pitch -> velocity -> duration` の順で逐次生成する。
- 学習時には velocity classifier は ground-truth pitch を、duration classifier は ground-truth pitch と velocity を受け、推論時にはそれらの sampled value を受ける。
- これは、pitch、velocity、duration に自然な依存関係があるため、独立に一度に出すより順に出した方が整合しやすいからである。

### 大きな違い

- あなたの今のモデルは `SEC を与えた token-level autoregressive model` として読むのが自然である。
- SFS は `structure を与えた segment-level autoregressive model with selected context` である。
- 差の本質は、条件の持ち方、生成単位、文脈設計の 3 点にある。
- あなたは `SEC token / prefix` を条件として token 単位で左から右へ生成するのに対し、SFS は `segment start-end-label + Left / Right / Seed / Ref + global summary` を条件として segment 単位で生成する。

### 一言でまとめると

- 曲を segment に分け、segment を任意順で生成し、次の segment を作るときは `Left / Right / Seed / Ref` を細かく見て、それ以外の全体像は `G` で粗く要約する、というのが Methodology の核心である。
