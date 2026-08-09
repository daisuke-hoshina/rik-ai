---
paper_id: paper-2024-whole-song-hierarchical-generation
section_id: methodology
section_order: 3
title: Methodology
status: draft
coverage_status: pdf_aligned_manual
source_sentence_count: pending
created: 2026-04-16
updated: 2026-04-17
---

# Methodology

## 精読

### Method 節導入
sentence_id: sec03-intro

^sec03-intro

#### 第1文
sentence_id: sec03-01

> Our model for whole-song generation is a realization of the music compositional hierarchy.

日本語訳:
著者たちの全曲生成モデルは、音楽の compositional hierarchy を具体化した実装である。

解説:
Method 節の最初の一文で、この節全体の立場が明示される。単なる新モデルではなく、音楽理論側の階層性を計算モデルへ落とし込むことが主題である。

^sec03-01

#### 第2文
sentence_id: sec03-02

> In this section, we first introduce the definition of our hierarchical music languages in Section 3.1.

日本語訳:
この節ではまず 3.1 節で、著者たちの階層的音楽言語の定義を導入する。

解説:
Method 節の内部構成の最初のステップである。

^sec03-02

#### 第3文
sentence_id: sec03-03

> Then, we discuss how to model these languages via cascaded diffusion models, where each level of the language is conditioned on its upper levels.

日本語訳:
次に、各レベルがその上位レベルを条件とする cascaded diffusion model によって、これらの言語をどのようにモデル化するかを議論する。

解説:
階層表現と diffusion をどう結びつけるかが、この節の技術的な中核である。

^sec03-03

#### 第4文
sentence_id: sec03-04

> We show the data representation of these languages in Section 3.2.

日本語訳:
3.2 節では、それらの言語のデータ表現を示す。

解説:
まず表現を定義してからモデルへ進む流れである。

^sec03-04

#### 第5文
sentence_id: sec03-05

> The training and inference of the model are discussed in Section 3.3 and Section 3.4, respectively.

日本語訳:
モデルの学習と推論については、それぞれ 3.3 節と 3.4 節で論じる。

解説:
この節全体は、言語定義、表現、学習、推論の順で構成されている。

^sec03-05

### 3.1 Definition of Hierarchical Music Languages

#### 第1文
sentence_id: sec03-3-1-01

> We define a hierarchical music language with four levels to reveal the generative procedure of music, as shown in Table 1.

日本語訳:
著者たちは、音楽の生成手続きを表すために、4 つのレベルからなる階層的音楽言語を定義する。

解説:
この subsection の役割は、論文の中核である 4 層表現を厳密に定義することにある。

^sec03-3-1-01

#### 第2文
sentence_id: sec03-3-1-02

> The highest level, Form, includes music keys and phrases.

日本語訳:
最上位レベルである Form は、楽曲のキーとフレーズを含む。

解説:
最上位層は、音符列ではなく曲全体の骨組みを表す。

^sec03-3-1-02

#### 第3文
sentence_id: sec03-3-1-03

> This is followed by Reduced Lead Sheet, which contains reduced melody and simplified chords.

日本語訳:
その次に来る Reduced Lead Sheet は、縮約されたメロディと簡略化されたコードを含む。

解説:
Form と最終的な lead sheet のあいだをつなぐ中間層である。

^sec03-3-1-03

#### 第4文
sentence_id: sec03-3-1-04

> The third level, Lead Sheet, includes the lead melody and chords.

日本語訳:
第 3 レベルである Lead Sheet は、主旋律とコードを含む。

解説:
ここでメロディと和声の骨格がかなり具体化される。

^sec03-3-1-04

#### 第5文
sentence_id: sec03-3-1-05

> The final level, Accompaniment, consists of the piano accompaniment.

日本語訳:
最終レベルである Accompaniment は、ピアノ伴奏から成る。

解説:
最下層では、より具体的な演奏テクスチャが決まる。

^sec03-3-1-05

#### 第6文
sentence_id: sec03-3-1-06

> The key idea behind this hierarchical design lies in the relationship among the four levels—more abstract music concepts at higher levels are realized by stylistic specifications at lower levels.

日本語訳:
この階層設計の核心は 4 レベル間の関係にあり、上位レベルのより抽象的な音楽概念が、下位レベルでより様式的に具体化される。

解説:
4 層は単なる分割ではなく、「抽象から具体へ」という生成の向きを持つ。

^sec03-3-1-06

#### 第7文
sentence_id: sec03-3-1-07

> For example, a lead sheet is an abstraction implying many possible ways to arrange the accompaniment that share the same melodic and harmonic structure, while an instantiated accompaniment is one of the possible realizations showing the accompaniment structure in more detail.

日本語訳:
たとえば lead sheet は、同じメロディ構造と和声構造を共有する複数の伴奏編曲の可能性を含む抽象表現であり、具体的な accompaniment は、その可能な実現の 1 つとして伴奏構造をより詳細に示したものである。

解説:
Lead Sheet と Accompaniment の関係が、この文で直感的に説明されている。

^sec03-3-1-07

#### 第8文
sentence_id: sec03-3-1-08

> Note that for Form, Lead Sheet and Accompaniment, there are established music information retrieval algorithms for labeling.

日本語訳:
なお、Form、Lead Sheet、Accompaniment については、それらをラベル付けするための既存の音楽情報検索アルゴリズムが存在する。

解説:
提案法の多くは既存の計算的表現を土台にしていることが分かる。

^sec03-3-1-08

#### 第9文
sentence_id: sec03-3-1-09

> In contrast, the Reduced Lead Sheet is a unique design, which we refer the readers to Appendix A for details.

日本語訳:
これに対して Reduced Lead Sheet は著者たち独自の設計であり、詳細は Appendix A に委ねられている。

解説:
Reduced Lead Sheet が、この論文の表現設計上の肝であることが明示される。

補足:
Reduced Lead Sheet は、一般的に定着した用語というより、この論文が導入する独自の中間表現である。直感的には Form と通常の Lead Sheet のあいだに置かれる「骨格だけの lead sheet」であり、細かな装飾やリズムを落としたメロディ輪郭と、大まかに整理されたコード進行だけを保持する。つまり `Form -> Reduced Lead Sheet -> Lead Sheet -> Accompaniment` という流れの中で、Reduced Lead Sheet は完成形の lead sheet ではなく、その一段手前のラフスケッチにあたる。

Form との違い:
Form は key と phrase からなる曲全体の設計図であり、どの調でどの種類のフレーズが何小節続くか、という大域的構造だけを与える。これに対して Reduced Lead Sheet は、各フレーズの中でメロディがどのような輪郭を描き、和声がどのように進むかという音楽内容の骨格まで含む。言い換えると、Form は「どこで何が起こるか」を決める表現であり、Reduced Lead Sheet は「そこで何がどのように鳴るか」を粗く決める表現である。

^sec03-3-1-09

### 3.2 Data Representation

#### 第1文
sentence_id: sec03-3-2-01

> While music scores are inherently symbolic, we transform them into continuous, image-like piano-roll representations for better compatibility with diffusion models.

日本語訳:
楽譜は本来記号的表現だが、著者たちは diffusion model との適合性を高めるため、それらを連続的で image-like な piano-roll 表現へ変換する。

解説:
音楽を直接トークン列で扱うのではなく、画像 diffusion と相性の良い表現へ寄せている。

^sec03-3-2-01

#### 第2文
sentence_id: sec03-3-2-02

> Specifically, languages at all levels are represented by multi-channel images.

日本語訳:
具体的には、すべての階層レベルの言語が multi-channel image として表現される。

解説:
ここが階層表現と 2D diffusion をつなぐ技術的接点である。

^sec03-3-2-02

#### 第3文
sentence_id: sec03-3-2-03

> The image width represents sequence length under different resolutions, and the height represents 128 MIDI pitches or 12 pitch classes.

日本語訳:
画像の幅は各解像度における系列長を表し、高さは 128 個の MIDI pitch または 12 個の pitch class を表す。

解説:
横軸が時間、縦軸が音高または pitch class という基本構図がここで定義される。

補足:
Figure 4 の具体例で見ると、この文の意味が分かりやすい。Figure 4(a) の Form では、横軸が `Time (Measure)` になっており、画像の幅は「何小節ぶんあるか」を表す。つまり 1 列が 1 小節に対応し、縦軸は実際の音符の高さではなく、12 個の pitch class を使って key や scale を表している。これに対して Figure 4(b) の Reduced Lead Sheet では、横軸が `Time (Beat)` になっており、同じ楽曲断片でも小節単位より細かく、拍単位で時間が刻まれる。さらに縦軸は `Pitch (128-d)` なので、こちらは 128 個の MIDI pitch 上にメロディや簡略化コードが配置される。要するに、画像の「幅」はその階層で採用している時間解像度における系列長を表し、「高さ」はその階層で扱う音高空間、すなわち 12 pitch classes または 128 MIDI pitches を表している。

^sec03-3-2-03

#### 第4文
sentence_id: sec03-3-2-04

> We denote the piece length to be M measures, each measure containing γ beats, and each beat containing δ steps.

日本語訳:
楽曲長を $M$ 小節とし、各小節は $\gamma$ 拍、各拍は $\delta$ step を含むものとする。

解説:
以後の表現サイズや time scope は、この記法に基づいて記述される。

^sec03-3-2-04

#### 第5文
sentence_id: sec03-3-2-05

> In this paper, we consider γ ∈ {3, 4} and δ = 4.

日本語訳:
本論文では、$\gamma \in \{3, 4\}$ かつ $\delta = 4$ を仮定する。

解説:
拍子の違いは許容しつつ、beat 内の step 解像度は固定している。

^sec03-3-2-05

#### 第6文
sentence_id: sec03-3-2-06

> The language Form is a sequence of keys and phrases under the resolution of one measure.

日本語訳:
言語 Form は、1 小節解像度のもとでのキーとフレーズの系列である。

解説:
最上位層は小節単位で管理される。

^sec03-3-2-06

#### 第7文
sentence_id: sec03-3-2-07

> Keys are represented by K ∈ R^{2×M×12}, where tonic information and scale information are stored on the two channels with binary values.

日本語訳:
キーは $K \in \mathbb{R}^{2 \times M \times 12}$ で表され、tonic 情報と scale 情報が 2 つのチャンネルに二値で格納される。

数式:
$$
K \in \mathbb{R}^{2 \times M \times 12}
$$

解説:
Form の key 成分は、連続値ではなく binary channel として保持される。

補足:
ここでの `12` は、1 オクターブを構成する 12 個の pitch class に対応している。つまり `C, C#, D, D#, E, F, F#, G, G#, A, A#, B` の 12 種類であり、MIDI の絶対音高 128 個をそのまま使っているわけではない。Form レベルでは実際の音域やオクターブ位置は重要ではなく、調の主音と音階構成音がどの pitch class に属するかだけを表せばよいため、key 表現の最後の次元が `12` になっている。

^sec03-3-2-07

#### 第8文
sentence_id: sec03-3-2-08

> For phrases, we use P ∈ R^{6×M×1}, where six channels correspond to six phrase types, and the pixel values indicate measure countdown.

日本語訳:
フレーズについては $P \in \mathbb{R}^{6 \times M \times 1}$ を用い、6 つのチャンネルが 6 種類の phrase type に対応し、pixel 値は小節カウントダウンを表す。

数式:
$$
P \in \mathbb{R}^{6 \times M \times 1}
$$

解説:
phrase type と phrase 内の進行位置を同時に表した設計になっている。

補足:
Appendix A の Table 3 によると、6 種類の phrase type は次の通りである。

| phrase type | channel id | 意味 |
| --- | --- | --- |
| `A` | `0` | verse section phrases |
| `B` | `1` | chorus section phrases |
| `X` | `2` | lead melody を持つその他のフレーズ |
| `i` | `3` | intro section phrases |
| `o` | `4` | outro section phrases |
| `b` | `5` | bridge section phrases |

したがって、ここでの 6 チャンネルは単なる匿名ラベルではなく、ポップスに典型的なセクション種別を表している。

^sec03-3-2-08

#### 第9文
sentence_id: sec03-3-2-09

> Formally, let m0, ..., m0 + L − 1 be the indices of a L-measure phrase of type i0, then for m0 ≤ m < m0 + L, P[i, m, :] := 1{i=i0}(1 − (m − m0)/L).

日本語訳:
形式的には、$m_0, \ldots, m_0 + L - 1$ を type $i_0$ の $L$ 小節フレーズのインデックスとすると、$m_0 \le m < m_0 + L$ に対して $P[i, m, :] := \mathbf{1}_{\{i=i_0\}}\left(1 - \frac{m - m_0}{L}\right)$ と定める。

数式:
$$
P[i, m, :] := \mathbf{1}_{\{i=i_0\}}\left(1 - \frac{m - m_0}{L}\right)
\quad
(m_0 \le m < m_0 + L)
$$

解説:
要点:
この式は、phrase type と phrase 内の残り位置を、`P` の値としてどう書き込むかを形式的に定義している。

論文全体での役割:
Form レベルでは、単に「この小節は verse / chorus / intro のどれか」を one-hot で持つだけでなく、そのフレーズの先頭から何小節目かという進行情報も同時に持たせたい。この式は、その countdown 的な情報を 6 チャンネル画像の中へ埋め込むための核心になっている。

具体例・直感:
ここでの `i_0` は phrase type のラベル名そのものではなく、「そのフレーズが属するチャンネル番号」を表す記号である。たとえば Table 3 では `A, B, X, i, o, b` の 6 種類があり、`i_0` はそのうちどの channel id かを指す。したがって、`i_0` は intro を表す文字 `i` とは別物で、単なる変数名だと読むのが大事である。

また、`m_0` はそのフレーズが始まる小節番号で、`L` はフレーズ長である。たとえば 4 小節の verse フレーズが 8 小節目から始まるなら、`m_0 = 8`, `L = 4`, `i_0 = 0` と置ける。このとき verse 用チャンネルだけが

`1, 0.75, 0.5, 0.25`

のように小節ごとに減少し、他の 5 チャンネルは 0 のままになる。つまりこの表現は、「この区間は verse である」という種類情報と、「いまフレーズのどの位置にいるか」という進行度情報を同時に入れている。

補足:
式中の指示関数 $\mathbf{1}_{\{i=i_0\}}$ は、「いま見ているチャンネル `i` が正しい phrase type チャンネル `i_0` と一致するときだけ 1、そうでなければ 0」を意味する。なので値が入るのは 6 チャンネルのうち 1 つだけである。

^sec03-3-2-09

#### 第10文
sentence_id: sec03-3-2-10

> We broadcast P to match the pitch-axis of K and define the first-level language Form as X1 := concat(K, P) ∈ R^{8×M×12}.

日本語訳:
著者たちは $P$ を $K$ の pitch 軸に合うよう broadcast し、第 1 レベル言語 Form を $X_1 := \operatorname{concat}(K, P) \in \mathbb{R}^{8 \times M \times 12}$ と定義する。

数式:
$$
X_1 := \operatorname{concat}(K, P) \in \mathbb{R}^{8 \times M \times 12}
$$

解説:
要点:
`K` と `P` はそのままでは shape が合わないので、まず `P` を pitch 軸方向に複製して `K` と同じ高さにそろえ、そのあとチャンネル方向に結合して Form 表現 `X_1` を作る。

論文全体での役割:
この文は、key 情報と phrase 情報を別々に持っていた `K` と `P` を、diffusion model に入力できる 1 つの multi-channel image にまとめる定義である。ここで初めて、Form が「2 個の key channels + 6 個の phrase channels = 8 channels」を持つ画像テンソルとして完成する。

具体例・直感:
shape の流れをそのまま追うと分かりやすい。

- `K` は $2 \times M \times 12$
  - 2 チャンネルは `tonic` と `scale`
  - `M` は小節数
  - `12` は pitch class 軸
- `P` は $6 \times M \times 1$
  - 6 チャンネルは phrase type
  - `M` は小節数
  - 最後の `1` は、phrase 情報が pitch class ごとに違わないことを意味する

このままだと `K` は最後の次元が `12`、`P` は `1` なので、そのままは結合できない。そこで `P` の各値を pitch class 軸に 12 回コピーして、

$$
6 \times M \times 1 \to 6 \times M \times 12
$$

へ広げる。これが `broadcast` の意味である。

そのうえで `K` と broadcast 後の `P` をチャンネル方向に並べると、

$2 \times M \times 12$ と $6 \times M \times 12$

が結合されて、

$8 \times M \times 12$

になる。これが Form の最終表現 `X_1` である。

さらに小さい例で考えると、`M = 4` の 4 小節曲で、ある小節において `P` の verse channel の値が `0.75` だったとする。broadcast 後は、その `0.75` が 12 個の pitch classes 全部に同じ値として並ぶ。つまり phrase 情報は「どの pitch class か」に依存せず、小節全体にかかる条件として各高さへ一様に貼り付けられる。画像で言えば、1 列ぶんの phrase 条件を縦方向いっぱいに塗り広げてから、key channels と重ねて 8 チャンネル画像にするイメージである。

^sec03-3-2-10

#### 第11文
sentence_id: sec03-3-2-11

> The other levels of languages use a piano-roll representation.

日本語訳:
それ以外のレベルの言語は piano-roll 表現を用いる。

解説:
Form だけが pitch class ベースで、下位層はより通常の piano-roll になる。

^sec03-3-2-11

#### 第12文
sentence_id: sec03-3-2-12

> Reduced Lead Sheet is represented by X2 ∈ R^{2×γM×128} under the resolution of one beat, where two channels correspond to note onset and sustain.

日本語訳:
Reduced Lead Sheet は、1 拍解像度のもとで $X_2 \in \mathbb{R}^{2 \times \gamma M \times 128}$ と表され、2 つのチャンネルは note onset と sustain に対応する。

数式:
$$
X_2 \in \mathbb{R}^{2 \times \gamma M \times 128}
$$

解説:
要点:
Reduced Lead Sheet は、拍ごとに更新される piano-roll であり、2 チャンネルのうち 1 つは「その拍で音が始まるか」、もう 1 つは「その拍で音が伸び続けているか」を表す。

論文全体での役割:
Form が小節単位の粗い設計図だったのに対し、Reduced Lead Sheet では時間解像度が 1 拍まで細かくなる。この文は、上位の構造情報を受けつつ、実際のメロディ輪郭と簡略化コード進行を扱える最初の piano-roll 表現がどう定義されるかを示している。

具体例・直感:
まず shape を分解すると、

- `2` は `onset` と `sustain` の 2 チャンネル
- `\gamma M` は全拍数
- `128` は MIDI pitch の高さ

である。たとえば 4/4 拍子の 2 小節曲なら、`\gamma = 4`, `M = 2` なので、時間軸の長さは `\gamma M = 8` になる。つまり `X_2` は

$$
2 \times 8 \times 128
$$

のテンソルになる。

ここで、1 小節目の 1 拍目から 2 拍ぶん `C4` が鳴るとする。このとき `C4` に対応する pitch 行では、

- `onset` チャンネル: 1 拍目で `1`、2 拍目では `0`
- `sustain` チャンネル: 1 拍目で `0`、2 拍目で `1`

のように置くのが基本イメージである。つまり `onset` は「音の開始点」、`sustain` は「前の拍から音が伸びている状態」を分けて記録する。

たとえば拍ごとの状態を単純化して書くと、

`C4: onset = [1, 0, 0, 0, 0, 0, 0, 0]`

`C4: sustain = [0, 1, 0, 0, 0, 0, 0, 0]`

のようになる。もし 3 拍ぶん伸びるなら、`sustain` 側は `[0, 1, 1, 0, ...]` になる。

この 2 チャンネル化の利点は、「その拍で新しく鳴り始めた音」と「すでに鳴っている音の伸び」を区別できることにある。単一の binary piano-roll だと両者が同じ `1` になってしまうが、onset / sustain を分けるとメロディ輪郭や和音の保持時間を diffusion model が扱いやすくなる。

^sec03-3-2-12

#### 第13文
sentence_id: sec03-3-2-13

> Both melody reduction and simplified chord progression share the same piano-roll using different pitch registers.

日本語訳:
縮約メロディと簡略化コード進行は、異なる pitch register を使いながら同じ piano-roll を共有する。

解説:
要点:
`pitch register` とは音の高さの帯域、つまり低音域・中音域・高音域のどこに置くかを指す。この文は、縮約メロディと簡略化コードを別々のテンソルに分けず、同じ piano-roll の中で別の音域へ配置して共存させることを意味している。

論文全体での役割:
Reduced Lead Sheet は Form より具体的だが、まだ完成版の Lead Sheet ほど細かくない中間表現である。そのため著者は、メロディ骨格とコード骨格を 1 つの表現にまとめつつ、互いに混線しないよう `pitch register` を分ける設計を採っている。これは情報をコンパクトにまとめながら、diffusion model が 1 枚の piano-roll 画像として扱えるようにするための工夫である。

具体例・直感:
たとえばメロディが `C5 - D5 - E5` のような高めの音域に置かれ、コードが `C3, E3, G3` のような低めの音域に置かれるとする。このとき、音名としてはどちらにも `C` や `E` が出てきても、piano-roll 上では

- メロディは上のほうの行
- コードは下のほうの行

に現れるので、同じ時間位置にあっても重なって見えにくい。これが「異なる pitch register を使う」という意味である。

言い換えると、`pitch class` が「C, D, E のような音名の種類」を表すのに対し、`pitch register` は「それを C3 に置くか C5 に置くか」という高さの層を表す。著者はこの違いを利用して、メロディとコードを 1 つの 128 pitch 軸の中で住み分けさせている。

補足:
もし両者を同じ register に置くと、どのノートがメロディでどのノートがコードかを piano-roll だけから読み分けにくくなる。register を分けることで、モデルにとっても「上側は主にメロディ、下側は主にコード」という弱い構造バイアスが入る。

^sec03-3-2-13

#### 第14文
sentence_id: sec03-3-2-14

> Similarly, Lead Sheet uses X3 ∈ R^{2×δγM×128} to represent the actual melody and chords, and Accompaniment uses X4 ∈ R^{2×δγM×128} to represent the accompaniment, both in the same resolution of one step.

日本語訳:
同様に、Lead Sheet は $X_3 \in \mathbb{R}^{2 \times \delta \gamma M \times 128}$ で実メロディとコードを表し、Accompaniment は $X_4 \in \mathbb{R}^{2 \times \delta \gamma M \times 128}$ で伴奏を表し、どちらも 1 step の同じ解像度を用いる。

数式:
$$
X_3 \in \mathbb{R}^{2 \times \delta \gamma M \times 128},
\qquad
X_4 \in \mathbb{R}^{2 \times \delta \gamma M \times 128}
$$

解説:
下位 2 層は step-level の同一解像度を共有する。

^sec03-3-2-14

#### 第15文
sentence_id: sec03-3-2-15

> Note that for the four levels k = 1, ..., 4, Xk have different shapes.

日本語訳:
4 つのレベル $k = 1, \ldots, 4$ に対して、$X_k$ はそれぞれ異なる shape を持つことに注意されたい。

解説:
階層ごとに resolution と tensor size が違うため、そのままでは単純連結できない。

補足:
4 つの階層表現を、チャンネル数・横軸・縦軸で見比べると次のようになる。

| 階層 | 記号 | shape | チャンネル数 | 横軸 | 縦軸 |
| --- | --- | --- | --- | --- | --- |
| Form | `X_1` | `8 × M × 12` | `8` | `M` 小節 | `12` pitch classes |
| Reduced Lead Sheet | `X_2` | `2 × \gamma M × 128` | `2` | `\gamma M` 拍 | `128` MIDI pitches |
| Lead Sheet | `X_3` | `2 × \delta \gamma M × 128` | `2` | `\delta \gamma M` steps | `128` MIDI pitches |
| Accompaniment | `X_4` | `2 × \delta \gamma M × 128` | `2` | `\delta \gamma M` steps | `128` MIDI pitches |

この表から分かるように、4 階層にはそれぞれ 1 つの multi-channel image が対応しているが、時間解像度と音高空間が階層ごとに異なる。Form だけは pitch class ベースで小節解像度を持ち、他の 3 層は piano-roll ベースで、Reduced Lead Sheet は拍単位、Lead Sheet と Accompaniment は step 単位で表現される。

^sec03-3-2-15

#### 第16文
sentence_id: sec03-3-2-16

> In the following sections, we write {Xk | k ⊂ {1, 2, 3, 4}} to denote the concatenation along the channel axes with possible broadcasting and repetition operations.

日本語訳:
以下の節では、$\{X_k \mid k \subset \{1, 2, 3, 4\}\}$ を、必要に応じて broadcasting と repetition を施したうえで channel 軸に沿って連結したものとして表す。

解説:
以後の条件付けでは、異なる shape の表現を整形して channel-wise にまとめて扱う。

^sec03-3-2-16

#### 第17文
sentence_id: sec03-3-2-17

> For example, X1 can be expanded γ times in width and repeated 11 times in height to be concatenated with X2, resulting in a tensor X≤2 ∈ R^{10×γM×128}.

日本語訳:
たとえば $X_1$ は幅方向に $\gamma$ 倍拡張し、高さ方向に 11 回繰り返すことで $X_2$ と連結でき、その結果 $X_{\le 2} \in \mathbb{R}^{10 \times \gamma M \times 128}$ というテンソルになる。

数式:
$$
X_{\le 2} \in \mathbb{R}^{10 \times \gamma M \times 128}
$$

解説:
上位条件を下位表現へ埋め込む具体例がここで示されている。

^sec03-3-2-17

#### 第18文
sentence_id: sec03-3-2-18

> Additionally, we write the time-series expression Xk_t to denote Xk[:, t, :] for simplicity.

日本語訳:
さらに、簡単のため時系列表現 $X_{k,t}$ を $X_k[:, t, :]$ の略記として用いる。

解説:
以後の確率表記や条件付けでこの略記が使われる。

補足:
ここでいう multi-channel image は、写真のような画像そのものではなく、$(\mathrm{channel}, \mathrm{time}, \mathrm{height})$ の 3 次元配列として音楽を並べた表現だと考えると分かりやすい。時間方向に進行を、縦方向に音高やコード用スロットを、チャンネル方向に別種の音楽情報を持たせる。

実装ベースでは、各レベルはおおむね次のようなチャンネル構成を持つ。

- `Form`: key `2` + phrase `6` の `8` チャンネル
- `Reduced Lead Sheet`: current `2` + key `2` + phrase `6` の `10` チャンネル
- `Lead Sheet`: current `2` + reduced lead sheet `2` + key `2` + phrase `6` の `12` チャンネル
- `Accompaniment`: current `2` + lead sheet `2` + reduced lead sheet `2` + key `2` + phrase `6` の `14` チャンネル

^sec03-3-2-18

### 3.3 Model Architecture

#### 第1文
sentence_id: sec03-3-3-01

> Whole-song music generation is achieved by generating the four levels of hierarchical music languages one after another in a top-down order (as shown in Figure 1).

日本語訳:
全曲音楽生成は、4 層の階層的音楽言語をトップダウン順に一つずつ生成することで実現される。

解説:
全体の生成戦略は、粗い構造から細部へ降りる cascaded generation である。

^sec03-3-3-01

#### 第2文
sentence_id: sec03-3-3-02

> For each level, we train a diffusion model to realize the current-level language based on the existing upper-level languages.

日本語訳:
各レベルでは、既存の上位レベル言語を条件として現在レベルの言語を実現する diffusion model を学習する。

解説:
各段のモデルは独立ではなく、常に上位構造の条件付きで動く。

^sec03-3-3-02

#### 第3文
sentence_id: sec03-3-3-03

> The actual scopes (image widths) of these diffusion models are generally the same, yet the music scopes vary significantly since the resolution in lower-level languages is finer.

日本語訳:
これらの diffusion model の実際の scope、すなわち image width は概ね同じだが、下位言語ほど解像度が細かいため、対応する音楽的 scope は大きく異なる。

解説:
同じ width の image でも、measure-level と step-level では意味する時間長が違う。

^sec03-3-3-03

#### 第4文
sentence_id: sec03-3-3-04

> In this paper, for level k = 1, ..., 4, we set the actual scope bk to be b1 = 256 and b2:4 = 128, which means the music scopes for these levels are 256 measures, 128 beats, 128 steps, and 128 steps, respectively.

日本語訳:
本論文では $k = 1, \ldots, 4$ に対して実際の scope $b_k$ を $b_1 = 256$、$b_{2:4} = 128$ と設定し、これはそれぞれ 256 measures、128 beats、128 steps、128 steps の音楽 scope を意味する。

数式:
$$
b_1 = 256, \qquad b_{2:4} = 128
$$

解説:
要点:
`b_k` は各 diffusion model が一度に見る「画像の横幅」を表すが、各 stage で 1 列が表す時間単位が違うため、同じ `128` 列でも担当する音楽時間は一致しない。

論文全体での役割:
この文は、4 段の diffusion model が見た目には近いサイズの入力を処理していても、実際には異なる時間スケールを担当していることを明示している。提案法が「上位では長期構造、下位では局所詳細」を分担できるのは、この解像度差があるからである。

具体例・直感:
まず各 stage で「1 列が何を意味するか」を並べると、次のようになる。

| stage | 表現 | width `b_k` | 1 列の意味 | 実際にカバーする音楽時間 |
| --- | --- | --- | --- | --- |
| 1 | Form | `256` | 1 measure | `256` measures |
| 2 | Reduced Lead Sheet | `128` | 1 beat | `128` beats |
| 3 | Lead Sheet | `128` | 1 step | `128` steps |
| 4 | Accompaniment | `128` | 1 step | `128` steps |

つまり、stage 2 から stage 4 は image width だけ見ると全部 `128` で似ているが、

- stage 2 は 1 列 = 1 拍
- stage 3, 4 は 1 列 = 1 step

なので、実時間はかなり違う。

たとえば通常設定の `\gamma = 4`, `\delta = 4` では、

- 1 measure = 4 beats
- 1 beat = 4 steps
- したがって 1 measure = 16 steps

となる。このとき

- stage 2 の `128 beats` は $128 / 4 = 32$ measures
- stage 3, 4 の `128 steps` は $128 / 16 = 8$ measures

になる。つまり同じ `128` 列でも、stage 2 は 32 小節ぶんのやや広い文脈を見ているのに対し、stage 3 と stage 4 は 8 小節ぶんのより細かい局所文脈だけを見ている。

直感的には、同じ横 128 ピクセルの画像でも、地図の縮尺が違えば表している距離が変わるのと同じである。stage 1 は「曲全体の大まかな地図」、stage 2 は「32 小節単位の骨格」、stage 3 と 4 は「8 小節単位の具体的な音の動き」を扱う、と理解するとよい。

^sec03-3-3-04

#### 第5文
sentence_id: sec03-3-3-05

> In the usual setting when γ = δ = 4, the music scopes of the models are 256 measures, 32 measures, 8 measures, and 8 measures, respectively.

日本語訳:
通常設定 $\gamma = \delta = 4$ のとき、各モデルの音楽 scope はそれぞれ 256 measures、32 measures、8 measures、8 measures となる。

解説:
実際のポップス生成で見ると、Stage 2 は 32 小節、Stage 3 と 4 は 8 小節単位の局所生成になる。

^sec03-3-3-05

#### 第6文
sentence_id: sec03-3-3-06

> Consequently, except that the first layer is an unconditional generation of the whole sequence, the generation at all the other layers are essentially conditional generation of music segments sliced from the entire sequences.

日本語訳:
したがって、第 1 層が全系列の無条件生成であることを除けば、他の層の生成は本質的に、全系列から切り出された音楽セグメントの条件付き生成になる。

解説:
下位層は全曲を一度に出すのではなく、window ベースの conditional generation として学習される。

^sec03-3-3-06

#### 第7文
sentence_id: sec03-3-3-07

> The generation of a music language slice Xk_{t:t+bk} at level k ≠ 1 can be conditioned on multiple resources inside and outside the defined hierarchy.

日本語訳:
$k \ne 1$ における音楽言語スライス $X_k{}_{t:t+b_k}$ の生成は、定義された階層の内外にある複数の資源を条件として利用できる。

解説:
要点:
ここでいう `a music language slice X_k{}_{t:t+b_k}` とは、レベル `k` の全曲表現 `X_k` から、時間軸に沿って位置 `t` から長さ `b_k` だけ切り出した局所セグメントのことである。

論文全体での役割:
この文は、第 2 層以降の生成が「全曲を一度に作る」ものではなく、「全曲から切り出した window を条件付きで生成する」ものだと明示している。つまり stage 2, 3, 4 は、全体テンソルの局所窓を順に扱う sliding-window 的な生成問題として定式化されている。

具体例・直感:
記号としては、

$$
X_k{}_{t:t+b_k}
\;\approx\;
X_k[:,\, t:t+b_k,\, :]
$$

と読むとよい。つまり

- 最初の軸は channel なので全部使う
- 真ん中の時間軸だけ `t` から `t+b_k` まで切り出す
- 最後の高さ軸も全部使う

という意味である。

たとえば stage 2 では `k = 2`, `b_2 = 128` なので、`X_2{}_{t:t+128}` は Reduced Lead Sheet 全体から「128 拍ぶん」を切り出したものになる。通常設定 `\gamma = 4` では 128 拍 = 32 小節なので、これは「全曲の中の 32 小節ぶんの Reduced Lead Sheet 窓」を表している。

同様に stage 3 では `k = 3`, `b_3 = 128` だが、こちらは 1 列 = 1 step なので、`X_3{}_{t:t+128}` は「128 step ぶん」、つまり通常設定では 8 小節ぶんの Lead Sheet 窓になる。

たとえば 64 小節の曲を考えると、

- stage 2 の `X_2{}_{0:128}` は曲の冒頭 32 小節ぶん
- stage 2 の `X_2{}_{64:192}` はその途中から始まる別の 32 小節窓
- stage 3 の `X_3{}_{0:128}` は冒頭 8 小節ぶん

のように解釈できる。つまり同じ `t:t+b_k` という記法でも、`k` によって「何小節ぶんを切っているか」が変わる。

また `k \ne 1` と書かれているのは、第 1 層だけは全文の Form を無条件で生成するので、こうした局所 slice を作る setting ではないからである。slice という考え方が本格的に出てくるのは、第 2 層以降の conditional generation である。

^sec03-3-3-07

#### 第8文
sentence_id: sec03-3-3-08

> In this study, our model is designed to take in three sources of structural conditions:

日本語訳:
本研究では、モデルは 3 種類の構造条件を受け取るよう設計されている。

解説:
この後に、background、autoregressive、external の 3 条件が定義される。

^sec03-3-3-08

#### 第9文
sentence_id: sec03-3-3-09

> Background condition.

日本語訳:
第 1 の条件は background condition である。

解説:
まずは上位階層から来る条件である。

^sec03-3-3-09

#### 第10文
sentence_id: sec03-3-3-10

> We regard the generation as a realization of existing higher-level languages at the corresponding scope X<k_{t:t+bk}, where the higher-level language segments are like sketch images directly guiding the current generation.

日本語訳:
著者たちは生成を、対応する scope $X_{<k,\, t:t+b_k}$ における既存の上位レベル言語の実現とみなし、上位言語セグメントは現在の生成を直接導く sketch image のような役割を果たす。

解説:
上位表現は下位生成にとって、輪郭や下書きのような条件になる。

^sec03-3-3-10

#### 第11文
sentence_id: sec03-3-3-11

> Background condition is applied by concatenating the input with X<k_{t:t+bk} along the channel axis.

日本語訳:
background condition は、入力を $X_{<k,\, t:t+b_k}$ と channel 軸で連結することで適用される。

解説:
要点:
background condition とは、上位階層の slice を別の条件ベクトルとして外から渡すのではなく、現在生成したい slice と同じ大きさにそろえたうえで、画像の追加チャンネルとしてそのまま入力に積むことを指す。

論文全体での役割:
この文は、提案法が上位構造をどう下位生成へ注入するかの実装上の核心である。上位表現は「参照情報」として別経路で読むのではなく、現在の noisy input と横並びの multi-channel image として扱われる。これにより diffusion model は、各時刻・各高さに対して「いま生成中の内容」と「上位の設計図」を同時に見ながら処理できる。

具体例・直感:
ここでの `concatenate along the channel axis` は、時間軸や高さ軸には手を加えず、チャンネル数だけを増やすという意味である。イメージとしては

$$
\text{input}_k
=
\operatorname{concat}\bigl(
\text{current noisy slice},
X_{<k,\, t:t+b_k}
\bigr)
$$

のように読むとよい。

重要なのは、`X_{<k,\, t:t+b_k}` はそのまま結合されるのではなく、前節で説明された broadcasting / repetition によって、現在レベルの slice と同じ時間幅・同じ高さへ整形されてから結合される点である。

たとえば stage 2 では、現在生成したい Reduced Lead Sheet の slice は 2 チャンネルの piano-roll で、shape はおおむね

$$
2 \times 128 \times 128
$$

である。一方、上位条件は Form なので、`X_1` を stage 2 用の解像度へ広げると 8 チャンネル相当になる。したがって入力全体は

$$
2 + 8 = 10 \text{ channels}
$$

となり、実際に前節の `X_{\le 2} \in \mathbb{R}^{10 \times \gamma M \times 128}` という説明につながる。

同様に stage 3 では、現在生成中の Lead Sheet slice が 2 チャンネル、background として `X_1` と `X_2` を合わせた上位条件が 10 チャンネルなので、合計 12 チャンネル入力になる。stage 4 ではさらに `X_3` も background に加わるので、合計 14 チャンネル入力になる。

直感的には、下書きの紙を別に参照するのではなく、下書き自体を半透明レイヤーとしてキャンバスの上に重ね、その上から現在の詳細を書き込む感じである。モデルは各位置で「上位構造ではここが verse か」「ここではコード骨格がこうなっているか」を、現在の生成対象と同じ座標系で直接読める。

補足:
ここでいう `input` は、diffusion の各ステップで更新される current-level の noisy sample を指している。つまり background condition は学習時も推論時も、毎回その noisy sample に追加チャンネルとして付与される。

^sec03-3-3-11

#### 第12文
sentence_id: sec03-3-3-12

> Autoregressive condition.

日本語訳:
第 2 の条件は autoregressive condition である。

解説:
次に、過去の生成結果との整合性を担う条件が導入される。

^sec03-3-3-12

#### 第13文
sentence_id: sec03-3-3-13

> The segment should not only be a realization of the background condition, but also coherent with prior realizations X≤k_{<t}.

日本語訳:
そのセグメントは、background condition の実現であるだけでなく、過去の実現 $X_{\le k,<t}$ とも整合していなければならない。

解説:
上位条件だけでは長距離一貫性が足りないため、過去生成との整合も別途必要になる。

^sec03-3-3-13

#### 第14文
sentence_id: sec03-3-3-14

> For example, the realization of a verse phrase in the end of the composition is usually similar to the realization in the beginning.

日本語訳:
たとえば、曲の終盤に現れる verse フレーズの実現は、通常、冒頭に現れる verse の実現と似ている。

解説:
この例で、遠く離れた同型フレーズ間の類似を保つ必要性が説明される。

^sec03-3-3-14

#### 第15文
sentence_id: sec03-3-3-15

> In our model, we make an autoregressive assumption that Xk_{<t} are known.

日本語訳:
著者たちのモデルでは、$X_k{}_{<t}$ が既知であるという autoregressive 仮定を置く。

解説:
推論は既生成部分を条件にしながら進む。

^sec03-3-3-15

#### 第16文
sentence_id: sec03-3-3-16

> We select Sk relevant music segments prior to t based on a defined similarity metric on X1.

日本語訳:
著者たちは $X_1$ 上の定義済み類似度に基づいて、時刻 $t$ より前の関連音楽セグメント $S_k$ を選択する。

解説:
過去のどの部分を参照するかも、Form ベースの類似性で決めている。

^sec03-3-3-16

#### 第17文
sentence_id: sec03-3-3-17

> These music segments are encoded into latent representations and being cross-attended in the diffusion models.

日本語訳:
それらの音楽セグメントは潜在表現へ符号化され、diffusion model 内で cross-attention によって参照される。

解説:
要点:
ここで言っているのは、過去の関連セグメントを生の piano-roll のまま入力チャンネルへ足すのではなく、いったん要約された latent representation に変換し、その latent memory を diffusion model が cross-attention で参照する、ということである。

論文全体での役割:
この文は autoregressive condition の実装方法を説明している。background condition は上位階層の設計図なので、現在の slice と同じ座標系へそろえて channel concatenation するのが自然だった。一方、autoregressive condition で参照したいのは「前に出てきた似た verse」や「直前までの流れ」のような過去文脈であり、現在の slice と時間位置が一致しない。そのため、同じ画像として重ねるより、内容を latent memory 化して attention で必要な情報だけ取り出すほうが適している。

具体例・直感:
たとえば stage 3 で、いま曲の終盤の verse を生成したいとする。このとき著者は、`X_1` 上の類似度で「前半に出てきた verse の 8 小節」などを relevant segment として選ぶ。その過去セグメントを encoder で latent vector 列へ変換し、現在の diffusion model は各 denoising step でその latent 列を cross-attention する。

つまり流れとしては、

1. 過去の関連セグメントを選ぶ
2. それらを encoder で latent representation に変換する
3. 現在の noisy slice が attention query になる
4. 過去セグメント由来の latent memory から、必要な情報を参照する

という構造である。

直感的には、background condition は「下書きをキャンバスの上に重ねる」方式だが、autoregressive condition は「過去の似たフレーズをメモとして横に置き、必要な箇所だけ見返す」方式に近い。前者は位置合わせされた構造条件、後者は内容的に関連する記憶の参照である。

なぜ latent にするのかも重要で、生の過去セグメントを全部そのまま current input に連結すると、時間位置も長さも現在の slice と合いにくく、チャンネル数も大きく増えてしまう。latent representation に圧縮しておけば、モデルは「過去 verse の輪郭」「以前のコード進行パターン」などの要点だけを memory として保持し、cross-attention で必要な成分を柔軟に引ける。

補足:
この文の `These music segments` は、直前の `S_k`、つまり時刻 `t` より前から選ばれた relevant music segments を指す。したがって、ここで参照されるのは単なる直前 window だけではなく、Form 類似度に基づいて選ばれた「過去の関連部分」全体である。

^sec03-3-3-17

#### 第18文
sentence_id: sec03-3-3-18

> External condition.

日本語訳:
第 3 の条件は external condition である。

解説:
最後に、階層外から与える柔軟な制御条件が導入される。

^sec03-3-3-18

#### 第19文
sentence_id: sec03-3-3-19

> Besides the compositional hierarchy, music generation can be controlled by other external conditions.

日本語訳:
compositional hierarchy 以外にも、音楽生成は他の外部条件によって制御できる。

解説:
提案法は階層だけに閉じたモデルではなく、追加制御にも開かれている。

^sec03-3-3-19

#### 第20文
sentence_id: sec03-3-3-20

> These conditions can be stylistic controls of multiple scopes, or cross-modality controls of text or audio.

日本語訳:
これらの条件は、多様なスコープの stylistic control であったり、text や audio といった cross-modality control であったりしうる。

解説:
制御の一般性を示す一文である。

^sec03-3-3-20

#### 第21文
sentence_id: sec03-3-3-21

> As an illustration of our model compatibility, we use pre-trained latent representations of chords, rhythmic pattern, and accompaniment texture as the control for Reduced Lead Sheet, Lead Sheet, and Accompaniment generation, respectively.

日本語訳:
モデル互換性の例として、著者たちは chords、rhythmic pattern、accompaniment texture の事前学習済み潜在表現を、それぞれ Reduced Lead Sheet、Lead Sheet、Accompaniment 生成の制御として用いる。

解説:
各階層に対応した外部制御の入れ方がここで具体化される。

^sec03-3-3-21

#### 第22文
sentence_id: sec03-3-3-22

> At each level k, we denote the array of external latent codes by Zk_{t:t+bk}, which are cross-attended in our diffusion models.

日本語訳:
各レベル $k$ において、外部潜在コード列を $Z_k{}_{t:t+b_k}$ と表し、それらは diffusion model 内で cross-attention によって参照される。

解説:
外部条件の実装位置は cross-attention である。

^sec03-3-3-22

#### 第23文
sentence_id: sec03-3-3-23

> For all four levels, we adopt a 2D-UNet with cross-attention similar to Min et al. (2023) as the backbone neural architecture and make several modifications.

日本語訳:
4 つのすべてのレベルで、著者たちは Min ら (2023) に類似した cross-attention 付き 2D-UNet をバックボーンとし、いくつかの修正を加える。

解説:
各 stage は別物ではなく、共通 backbone の上で条件の与え方を変えている。

^sec03-3-3-23

#### 第24文
sentence_id: sec03-3-3-24

> First, the input channels are increased to allow background condition.

日本語訳:
第 1 に、background condition を許容するため入力チャンネル数を増やす。

解説:
上位条件を channel concatenation で入れるための変更である。

^sec03-3-3-24

#### 第25文
sentence_id: sec03-3-3-25

> Second, autoregressive and external conditions are fed through cross-attention layers with classifier-free guidance.

日本語訳:
第 2 に、autoregressive 条件と external 条件は classifier-free guidance 付き cross-attention layer を通して与えられる。

解説:
要点:
この文は、`autoregressive condition` と `external condition` は、background condition のように入力チャンネルへ直接足すのではなく、cross-attention 経由でモデル内部へ与え、さらに classifier-free guidance によってその条件の効きを強めたり弱めたりできる、という意味である。

論文全体での役割:
直前の第24文では、background condition は channel concatenation で入れると説明された。ここではそれと対照的に、過去文脈と外部制御は `cross-attention` で入れると整理している。つまり著者は、条件の種類ごとに注入方法を分けている。

- 上位階層の設計図は、現在の slice と同じ座標系へそろえて「画像の追加チャンネル」として渡す
- 過去の関連セグメントや外部 latent code は、memory として保持し、attention で必要な情報だけ読む

という役割分担になっている。

具体例・直感:
たとえば stage 3 で Lead Sheet を生成するとき、

- background condition:
  - `X_1`, `X_2` を現在の slice と同じ shape にそろえて入力チャンネルへ連結する
- autoregressive condition:
  - 前に出てきた似た verse などを latent memory として cross-attention で参照する
- external condition:
  - rhythmic pattern などの外部 latent code を cross-attention で参照する

という形で、3 種類の条件が別々の経路から入る。

ここで `cross-attention` を使う利点は、現在生成中の位置ごとに、過去文脈や外部条件の中から「いま必要な部分だけ」を選んで参照できることにある。固定ベクトルを一律に足すより柔軟で、時間位置の完全一致がなくても関連情報を引ける。

`classifier-free guidance` は、その条件にどれだけ強く従うかを調整するための仕組みと考えると分かりやすい。直感的には、

- 条件なしで生成した場合の予測
- 条件ありで生成した場合の予測

の差を使って、「条件にもっと従った出力」に寄せる方法である。ここでは、autoregressive memory や external control があるときに、それらの条件を無視しすぎないよう guidance をかけられる、という理解でよい。

たとえば external condition が「このリズムパターンに寄せたい」という信号なら、guidance を強めるほどそのパターンへの追従が強くなりやすい。同様に autoregressive condition では、過去の似た phrase との整合性をより強く保つ方向へ寄せられる。

補足:
この文で `classifier-free guidance` が付いているのは autoregressive / external conditions の cross-attention layers であり、background condition の channel concatenation に対して直接言っているわけではない。つまり「どの条件をどの注入経路で、どの程度強く効かせるか」を分けて設計している、というのがポイントである。

^sec03-3-3-25

#### 第26文
sentence_id: sec03-3-3-26

> In Appendix B we include more details on the model architecture and training.

日本語訳:
Appendix B には、モデル構造と学習のより詳細な説明を含める。

解説:
本文では設計の骨子のみが示され、実装細部は補遺へ回されている。

^sec03-3-3-26

#### 第27文
sentence_id: sec03-3-3-27

> Mathematically, we use diffusion to model the conditional probability of multiple levels of music segments.

日本語訳:
数理的には、著者たちは diffusion を用いて複数レベルの音楽セグメントの条件付き確率をモデル化する。

解説:
ここから言葉による説明が確率モデルの形へ落とし込まれる。

^sec03-3-3-27

#### 第28文
sentence_id: sec03-3-3-28

> Let the backbone model at level k be denoted by εθk(xn, n, ybg, yar, yext).

日本語訳:
レベル $k$ のバックボーンモデルを $\epsilon_{\theta_k}(x_n, n, y_{\mathrm{bg}}, y_{\mathrm{ar}}, y_{\mathrm{ext}})$ と表す。

数式:
$$
\epsilon_{\theta_k}(x_n, n, y_{\mathrm{bg}}, y_{\mathrm{ar}}, y_{\mathrm{ext}})
$$

解説:
この記法で、ノイズ除去器に入る条件の種類が明示される。

^sec03-3-3-28

#### 第29文
sentence_id: sec03-3-3-29

> where θk is the model parameter, n = 0, ..., N is the diffusion step, xn is the input image mixed with Gaussian noise at diffusion step n, and ybg, yar, and yext are background, autoregressive, and external control, respectively.

日本語訳:
ここで $\theta_k$ はモデルパラメータ、$n = 0, \ldots, N$ は diffusion step、$x_n$ は step $n$ において Gaussian noise が混合された入力 image、$y_{\mathrm{bg}}$、$y_{\mathrm{ar}}$、$y_{\mathrm{ext}}$ はそれぞれ background、autoregressive、external control を表す。

解説:
モデルに入る 3 種の条件が数式レベルでも整理される。

^sec03-3-3-29

#### 第30文
sentence_id: sec03-3-3-30

> Our training objective is to model the probability pθk(Xk_{t:t+bk} | X<k_{t:t+bk}, X≤k_{<t}, Zk_{t:t+bk}).

日本語訳:
学習目標は、$p_{\theta_k}(X_k{}_{t:t+b_k} \mid X_{<k,\, t:t+b_k}, X_{\le k,<t}, Z_k{}_{t:t+b_k})$ をモデル化することである。

数式:
$$
p_{\theta_k}\!\left(
X_k{}_{t:t+b_k}
\mid
X_{<k,\, t:t+b_k},
X_{\le k,<t},
Z_k{}_{t:t+b_k}
\right)
$$

解説:
要点:
この式は、「現在生成したい slice `X_k{}_{t:t+b_k}` を、3 種類の条件に基づく条件付き確率として学習する」という意味である。

論文全体での役割:
ここは 3.3 節で説明してきた 3 つの条件 source を、1 本の確率式にまとめた箇所である。つまり、これまで言葉で説明してきた

- background condition
- autoregressive condition
- external condition

が、それぞれ式の

- $X_{<k,\, t:t+b_k}$
- $X_{\le k,<t}$
- $Z_k{}_{t:t+b_k}$

に対応している。

具体例・直感:
各記号の意味は次の通りである。

- $X_{<k,\, t:t+b_k}$:
  - 現在の level `k` より上位にある言語のうち、同じ時間範囲 `t:t+b_k` を切り出したもの
  - background condition に対応する
  - 直感的には「いま描く 8 小節や 32 小節に対する上位の設計図」

- $X_{\le k,<t}$:
  - 現在 level までにおいて、時刻 `t` より前にすでに存在している内容
  - autoregressive condition に対応する
  - 直感的には「すでに書かれた前半部分」や「過去に出てきた関連 phrase の記憶」

- $Z_k{}_{t:t+b_k}$:
  - level `k` に対して与えられる外部 latent code のうち、同じ時間範囲に対応するもの
  - external condition に対応する
  - 直感的には「この区間に与えたい追加制御信号」

たとえば stage 3 で Lead Sheet の 8 小節 window を生成するとき、

- $X_k{}_{t:t+b_k}$ は「いま生成したい 8 小節の Lead Sheet」
- $X_{<k,\, t:t+b_k}$ は「その 8 小節に対応する Form と Reduced Lead Sheet」
- $X_{\le k,<t}$ は「それ以前にすでに生成済みの部分」
- $Z_k{}_{t:t+b_k}$ は「リズムパターンなどの外部制御 latent」

という対応になる。

要するにこの式は、

「上位の設計図」と
「過去の文脈」と
「外部から与える制御信号」

を見ながら、現在の music slice を生成する確率を学習する、

というモデル全体の目的をそのまま数式化したものである。

補足:
なぜ background condition と autoregressive condition は `X` で、external condition だけ `Z` なのかも重要である。論文では `X` は一貫して hierarchical music language 自体を表す記号として使われており、`X_1, X_2, X_3, X_4` は Form / Reduced Lead Sheet / Lead Sheet / Accompaniment を指す。したがって

- $X_{<k,\, t:t+b_k}$ は「同じ時間範囲の上位 music language」
- $X_{\le k,<t}$ は「時刻 `t` より前に存在する music language」

であり、どちらも情報源は階層内の `X` である。

一方、$Z_k{}_{t:t+b_k}$ は論文の階層定義の外から与えられる external latent code であり、事前学習済み encoder から得た chord / rhythmic pattern / accompaniment texture などの制御表現を指す。これらは `X_1` から `X_4` のどれにも属さないため、別記号 `Z` が使われている。

特に autoregressive condition は実装上いったん latent representation に変換されて cross-attention されるが、元の情報源はあくまで過去の `X` である。つまり

- `X` = 階層内の音楽言語表現
- `Z` = 階層外から来る外部 latent code

という記号の役割分担になっている。

^sec03-3-3-30

#### 第31文
sentence_id: sec03-3-3-31

> under the loss function L(θk) = EX,t ℓθk(Xk_{t:t+bk}, X<k_{t:t+bk}, X≤k_{<t}, Zk_{t:t+bk}).

日本語訳:
それは、$L(\theta_k) = \mathbb{E}_{X,t}\,\ell_{\theta_k}(X_k{}_{t:t+b_k}, X_{<k,\, t:t+b_k}, X_{\le k,<t}, Z_k{}_{t:t+b_k})$ という loss function のもとで学習される。

数式:
$$
L(\theta_k)
=
\mathbb{E}_{X,t}\,
\ell_{\theta_k}
\!\left(
X_k{}_{t:t+b_k},
X_{<k,\, t:t+b_k},
X_{\le k,<t},
Z_k{}_{t:t+b_k}
\right)
$$

解説:
確率目標が実際の学習損失へ接続される。

^sec03-3-3-31

#### 第32文
sentence_id: sec03-3-3-32

> where ℓθk(x, ybg, yar, yext) = Eϵ,n ||ϵ − εθk(xn, n, ybg, yar, yext)||2^2.

日本語訳:
ここで $\ell_{\theta_k}(x, y_{\mathrm{bg}}, y_{\mathrm{ar}}, y_{\mathrm{ext}}) = \mathbb{E}_{\epsilon,n}\lVert \epsilon - \epsilon_{\theta_k}(x_n, n, y_{\mathrm{bg}}, y_{\mathrm{ar}}, y_{\mathrm{ext}})\rVert_2^2$ である。

数式:
$$
\ell_{\theta_k}(x, y_{\mathrm{bg}}, y_{\mathrm{ar}}, y_{\mathrm{ext}})
=
\mathbb{E}_{\epsilon,n}
\left\lVert
\epsilon - \epsilon_{\theta_k}(x_n, n, y_{\mathrm{bg}}, y_{\mathrm{ar}}, y_{\mathrm{ext}})
\right\rVert_2^2
$$

解説:
最終的には標準的な diffusion のノイズ予測損失へ落ちている。

^sec03-3-3-32

### 3.4 Whole-Song Generation Algorithm

#### 第1文
sentence_id: sec03-3-4-01

> At the inference stage, we leverage the conditional probability (see Equation 3) to achieve whole-song generation by autoregressively inpainting the generated segments.

日本語訳:
推論時には、条件付き確率を用いて、生成済みセグメントを自己回帰的に inpainting しながら全曲生成を実現する。

解説:
学習済みの階層モデルを、実際の全曲生成アルゴリズムへ接続する一文である。

補足:
ここでの inpainting は、画像編集における「既知の部分を残しながら欠けた部分を自然に埋める」という操作を、音楽系列へ移したものである。この論文では、すでに生成された前半区間を固定し、それを条件として後半区間を生成する、という意味で使われている。したがって `autoregressively inpainting` とは、音を 1 つずつ出すのではなく、既知区間を足場にして次の時間区間をまとめて埋める処理を順次繰り返すことを指す。

^sec03-3-4-01

#### 第2文
sentence_id: sec03-3-4-02

> Inpainting is a commonly-used method in diffusion models for image editing, and is developed as a quasi-autoregressive method for sequential generation.

日本語訳:
Inpainting は image editing のために diffusion model で広く使われる手法であり、系列生成のための quasi-autoregressive 手法として発展してきた。

解説:
ここで image diffusion 由来の inpainting を、音楽の順次生成へ持ち込む理屈が説明される。

^sec03-3-4-02

#### 第3文
sentence_id: sec03-3-4-03

> In our algorithm, we use a hop length of hk := bk / 2 for inpainting, and the algorithm is shown in Algorithm 1.

日本語訳:
著者たちのアルゴリズムでは、$h_k := b_k / 2$ の hop length を用いて inpainting を行い、その全体手順を Algorithm 1 に示す。

数式:
$$
h_k := \frac{b_k}{2}
$$

解説:
window を半分ずつずらしながら塗り進める設計である。

補足:
ここで `b_k` は、レベル `k` の diffusion model が 1 回の生成で扱う window の幅、すなわち image width を表す。したがって `h_k` はその window を次にどれだけ横へずらすかを決める量であり、自然に `b_k` から計算される。著者たちが `h_k = b_k / 2` としているのは、window を半分だけ重ねるためである。こうすると、現在 window の前半を既知区間として固定し、後半だけを inpaint して生成できる。次の window では、その直前に生成した後半部分が前半の既知区間として再利用されるため、区間どうしが滑らかにつながりやすい。たとえば `b_k = 128` なら `h_k = 64` となり、`[t, t+128)` を見たあと、次は `[t+64, t+192)` に進んで、新しい後半 64 ステップぶんを生成することになる。

^sec03-3-4-03

#### 第4文
sentence_id: sec03-3-4-04

> Note that in training, we zero-pad X1 to 256 measures, so during inference, we derive the actual song length by finding the first all-zero entries of the generated X1.

日本語訳:
学習時には $X_1$ を 256 小節へ zero-pad しているため、推論時には生成された $X_1$ の最初の all-zero エントリを見つけることで実際の曲長を求める。

解説:
Form をまず生成し、そのゼロ終端から song length を逆算する仕組みになっている。

^sec03-3-4-04

#### 第5文
sentence_id: sec03-3-4-05

> This process is denoted by INFERSONGLENGTH(·).

日本語訳:
この過程を $INFERSONGLENGTH(\cdot)$ と表す。

解説:
Algorithm 1 内で使う補助手続きの名前がここで与えられる。

^sec03-3-4-05

#### 第6文
sentence_id: sec03-3-4-06

> Here, we use Xk_{t+hk:t+bk} ∼ pθ0(·|Xk_{t:t+hk}; X<k_{t:t+bk}, X≤k_{<t}, Zk_{t:t+bk}).

日本語訳:
ここで著者たちは、$X_k{}_{t+h_k:t+b_k} \sim p_{\theta_0}(\cdot \mid X_k{}_{t:t+h_k}; X_{<k,\, t:t+b_k}, X_{\le k,<t}, Z_k{}_{t:t+b_k})$ という表記を用いる。

数式:
$$
X_k{}_{t+h_k:t+b_k}
\sim
p_{\theta_0}
\!\left(
\cdot \mid X_k{}_{t:t+h_k};
X_{<k,\, t:t+b_k},
X_{\le k,<t},
Z_k{}_{t:t+b_k}
\right)
$$

解説:
前半区間を固定しながら後半区間を inpaint する分布を表している。

補足:
この式を構成する各要素の意味は次の通りである。

- $X_k$:
  現在の階層 $k$ に対応する音楽表現である。$k=2$ なら Reduced Lead Sheet、$k=3$ なら Lead Sheet、$k=4$ なら Accompaniment を指す。
- $X_k{}_{t+h_k:t+b_k}$:
  現在の window `[t, t+b_k)` のうち、これから生成したい後半部分である。
- `∼`:
  等号ではなく、「この分布からサンプルする」という意味を表す。
- $p_{\theta_0}(\cdot \mid \cdots)$:
  条件付き確率分布であり、与えられた条件のもとで後半区間がどのように生成されるかを表す。ここで $\theta$ は学習済みモデルのパラメータを表す。
- $\cdot$:
  分布の目的変数の位置を示すプレースホルダであり、ここでは実際に $X_k{}_{t+h_k:t+b_k}$ が入る。
- `|`:
  条件付き確率の「条件」を表し、「これらを与えたとき」という意味になる。
- $X_k{}_{t:t+h_k}$:
  現在 window の前半部分であり、すでに既知の区間として固定される。
- $X_{<k,\, t:t+b_k}$:
  現在より上位の階層を、同じ時間範囲 `[t, t+b_k)` で切り出したもの。background condition に対応し、上位の設計図の役割を果たす。
- $X_{\le k,<t}$:
  時刻 `t` より前に、現在 level までで既に生成されている内容である。autoregressive condition に対応し、過去文脈を与える。
- $Z_k{}_{t:t+b_k}$:
  同じ時間範囲に対応する external latent code である。external condition に対応し、追加の制御信号を与える。
- $t$:
  現在の window の開始位置である。
- $h_k$:
  hop length であり、window をどれだけずらすかを表す。ここでは $h_k = b_k/2$ である。
- $b_k$:
  レベル `k` の diffusion model が 1 回に扱う window 幅である。

したがって式全体は、「現在 window の前半 $X_k{}_{t:t+h_k}$ を固定し、上位構造 $X_{<k}$、過去文脈 $X_{\le k,<t}$、外部制御 $Z_k$ を条件として、後半 $X_k{}_{t+h_k:t+b_k}$ をサンプル生成する」という意味になる。

数式の展開:
`h_k = b_k / 2` を代入すると、この式は「長さ `b_k` の window `[t, t+b_k)` を前半と後半に二分し、前半を条件として後半を生成する」と読み替えられる。すなわち

$$
X_k{}_{t+b_k/2:t+b_k}
\sim
p_{\theta_0}
\!\left(
\cdot \mid X_k{}_{t:t+b_k/2};
X_{<k,\, t:t+b_k},
X_{\le k,<t},
Z_k{}_{t:t+b_k}
\right)
$$

であり、現在の長さ `b_k` の局所区間全体 `[t, t+b_k)` のうち、

- 前半 `X_k{}_{t:t+b_k/2}` は既知
- 後半 `X_k{}_{t+b_k/2:t+b_k}` は未知で、これを生成する

という構造になっている。

通常設定 `\gamma = \delta = 4` で stage 3 を例にすると、`b_3 = 128` steps、`h_3 = 64` steps なので、1 step を 16 分音符とみなせば 8 小節 window の前半 4 小節を条件に、後半 4 小節を生成する式になる。つまり

$$
X_3{}_{t+64:t+128}
\sim
p_{\theta_0}
\!\left(
\cdot \mid X_3{}_{t:t+64};
X_{<3,\, t:t+128},
X_{\le 3,<t},
Z_3{}_{t:t+128}
\right)
$$

と読める。ここで `X_3{}_{t:t+64}` は現在の 8 小節 Lead Sheet window の前半 4 小節、`X_3{}_{t+64:t+128}` はこれから埋めたい後半 4 小節、`X_{<3,\, t:t+128}` は同じ 8 小節に対応する Form と Reduced Lead Sheet、`X_{\le 3,<t}` はそれ以前に生成済みの内容、`Z_3{}_{t:t+128}` は必要に応じて与えられる外部制御である。

^sec03-3-4-06

#### 第7文
sentence_id: sec03-3-4-07

> to indicate the distribution of the second half of the sequence conditioned on the first half via inpainting, together with the background, autoregressive, and external conditions.

日本語訳:
これは、background、autoregressive、external 条件とともに、系列前半に条件づけられた後半部分の分布を inpainting によって表している。

解説:
Algorithm 1 の更新ステップが何を意味するかを言葉で説明した文である。

補足:
Algorithm 1 全体を言葉で言えば、まず最上位の `Form` を無条件生成し、そのゼロ終端から実際の曲長 `M` を推定する。次に下位 3 層、すなわち Reduced Lead Sheet、Lead Sheet、Accompaniment をこの順に生成する。各層では最初に先頭区間を生成し、その後は幅 `b_k` の window を hop 長 `h_k = b_k / 2` で半分ずつ重ねながら動かす。各更新では、現在 window の前半を既知として固定し、後半だけを inpainting で生成する。このとき参照される条件は、同じ時間範囲の上位層 `X_{<k}`、それ以前に生成済みの過去 `X_{\le k,<t}`、および必要なら外部制御 `Z_k` である。したがって Algorithm 1 は、上位から下位へと構造を具体化しつつ、各層の内部では half-overlap の autoregressive inpainting によって全曲を順次延長していく手順である。

^sec03-3-4-07

## 全体の流れ

1. まず、4 層の hierarchical music language を定義する。
2. 次に、それらを image-like / piano-roll tensor として表現する。
3. そのうえで、background・autoregressive・external の 3 条件を受ける cascaded diffusion model を学習する。
4. 最後に、autoregressive inpainting によって全曲を順次生成する。
