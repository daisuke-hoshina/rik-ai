---
paper_id: paper-2018-music-transformer
section_id: model
section_order: 3
title: Model
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 66
created: 2026-04-18
updated: 2026-04-18
---

# Model

## 精読

### Data Representation

#### 第1文
sentence_id: sec03-data-representation-01

> We take a language-modeling approach to training generative models for symbolic music.

日本語訳:
私たちは、記号音楽の生成モデルを学習するにあたり、言語モデリングのアプローチを採用する。

解説:
要点:
音楽生成を系列予測問題として扱う方針を示している。

論文全体での役割:
Data Representation 節の導入であり、論文全体の基本的なモデリング方針を提示する。

具体例・直感:
音符や演奏イベントを単語列のように並べ、次に来る要素を予測するイメージ。

^sec03-data-representation-01

#### 第2文
sentence_id: sec03-data-representation-02

> Hence we represent music as a sequence of discrete tokens, with the vocabulary determined by the dataset.

日本語訳:
したがって私たちは、音楽を離散トークンの列として表現し、その語彙はデータセットによって決まる。

解説:
要点:
音楽をデータセット依存の離散トークン列に変換する。

論文全体での役割:
採用するデータ表現の基本設計を明示する文。

具体例・直感:
自然言語で語彙表を決めるのと同様に、音楽でも使うイベントの種類を先に決める。

^sec03-data-representation-02

#### 第3文
sentence_id: sec03-data-representation-03

> Datasets in different genres call for different ways of serializing polyphonic music into a single stream and also discretizing time.

日本語訳:
異なるジャンルのデータセットでは、多声音楽を単一のストリームへ直列化する方法や、時間を離散化する方法も異なることが求められる。

解説:
要点:
データセットごとに適切な直列化方法と時間表現が異なる。

論文全体での役割:
一種類の表現では不十分であることを説明し、後続の具体例を導く。

具体例・直感:
合唱譜と自由なピアノ演奏では、同じ書き起こし方では情報をうまく残せない。

^sec03-data-representation-03

#### 第4文
sentence_id: sec03-data-representation-04

> The JSB Chorale dataset consists of four-part scored choral music, which can be represented as a matrix where rows correspond to voices and columns to time discretized to sixteenth notes.

日本語訳:
JSB Chorale データセットは四声体の楽譜化されたコラール音楽からなり、これは行が声部、列が16分音符に離散化された時間に対応する行列として表現できる。

解説:
要点:
JSB Chorale には声部×時間の行列表現が自然である。

論文全体での役割:
データセット固有の表現方法の最初の具体例。

具体例・直感:
ソプラノ、アルト、テナー、バスを縦に並べ、横に16分音符ごとの時刻を置いた表を考える。

^sec03-data-representation-04

#### 第5文
sentence_id: sec03-data-representation-05

> The matrix’s entries are integers that denote which pitch is being played.

日本語訳:
その行列の各要素は、どの音高が演奏されているかを示す整数である。

解説:
要点:
各セルには演奏中の音高を表す整数が入る。

論文全体での役割:
JSB Chorale の行列表現の中身を補足する。

具体例・直感:
各マスに MIDI ノート番号のような整数が入っていると考えればよい。

^sec03-data-representation-05

#### 第6文
sentence_id: sec03-data-representation-06

> This matrix can than be serialized in raster-scan fashion by first going down the rows and then moving right through the columns (see A.1 for more details).

日本語訳:
この行列は、まず行方向に下へ進み、その後列方向に右へ進むラスタスキャン方式で直列化できる（詳細は A.1 を参照）。

解説:
要点:
行列を一定の読み順で1本の列に変換できる。

論文全体での役割:
行列表現を言語モデル向けの系列へ落とし込む手順を示す。

具体例・直感:
1列目を上から下まで読み、次に2列目へ進むことで、表を一本のトークン列にする。

^sec03-data-representation-06

#### 第7文
sentence_id: sec03-data-representation-07

> Compared to JSB Chorale, the piano performance data in the Piano-e-Competition dataset includes expressive timing information at much finer granularity and more voices.

日本語訳:
JSB Chorale と比べると、Piano-e-Competition データセットのピアノ演奏データは、はるかに細かい粒度の表情的なタイミング情報と、より多くの声部を含んでいる。

解説:
要点:
ピアノ演奏データは合唱データより複雑で、時間分解能も高い。

論文全体での役割:
JSB Chorale とは別の符号化が必要な理由を与える対比。

具体例・直感:
生演奏では微妙なタイミングのずれや多数の同時発音があり、単純な格子状表現では足りない。

^sec03-data-representation-07

#### 第8文
sentence_id: sec03-data-representation-08

> For the Piano-e-Competition we therefore use the performance encoding proposed by Oore et al. (2018) which consists of a vocabulary of 128 NOTE_ON events, 128 NOTE_OFFs, 100 TIME_SHIFTs allowing for expressive timing at 10ms and 32 VELOCITY bins for expressive dynamics (see A.2 for more details).

日本語訳:
そこで Piano-e-Competition については、Oore ら（2018）が提案した performance encoding を用いる。これは、128 個の NOTE_ON イベント、128 個の NOTE_OFF、10ms 単位で表情的なタイミングを表せる 100 個の TIME_SHIFT、そして表情的な強弱のための 32 個の VELOCITY ビンからなる語彙で構成される（詳細は A.2 を参照）。

解説:
要点:
ピアノ演奏にはイベントベースの表現を採用している。

論文全体での役割:
Piano-e-Competition 用の具体的なトークン設計を定義する。

具体例・直感:
演奏を「音を鳴らす」「止める」「少し時間を進める」「強さを変える」という命令列として記述する。

^sec03-data-representation-08

### Background : Self-Attention In Transformer

#### 第1文
sentence_id: sec03-background-self-attention-in-transformer-01

> The Transformer decoder is a autoregressive generative model that uses primarily self-attention mechanisms, and learned or sinusoidal position information.

日本語訳:
Transformer デコーダは、主として自己注意機構と、学習された位置情報または正弦波による位置情報を用いる自己回帰的な生成モデルである。

解説:
要点:
Transformer デコーダの基本構成要素を要約している。

論文全体での役割:
Self-Attention の背景説明の導入。

具体例・直感:
過去のトークンだけを見ながら次を予測し、その際に位置情報も明示的に加える。

^sec03-background-self-attention-in-transformer-01

#### 第2文
sentence_id: sec03-background-self-attention-in-transformer-02

> Each layer consists of a self-attention sub-layer followed by a feedforward sub-layer.

日本語訳:
各層は、自己注意サブ層の後にフィードフォワードサブ層が続く構成になっている。

解説:
要点:
Transformer 層の基本ブロック構造を示している。

論文全体での役割:
後続の数式説明に入る前の構造整理。

具体例・直感:
まず文脈を見て情報を集め、その後で各位置を個別に変換する二段構え。

^sec03-background-self-attention-in-transformer-02

#### 第3文
sentence_id: sec03-background-self-attention-in-transformer-03

> The attention layer first transforms a sequence ofLD-dimensional vectorsX = (x1,x 2,...,x L) into queriesQ =XW Q, keysK =XW K, and valuesV =XW V, whereW Q,W K, andW V are eachD×D square matrices.

日本語訳:
注意層はまず、L 個の D 次元ベクトルからなる系列 X = (x1, x2, ..., xL) を、queries Q = XWQ、keys K = XWK、values V = XWV に変換する。ここで WQ、WK、WV はそれぞれ D×D の正方行列である。

解説:
要点:
入力系列を Q・K・V に線形変換する手順を定義している。

論文全体での役割:
自己注意の計算を数式で定義する出発点。

具体例・直感:
同じ入力から「何を探すか」「何と照合するか」「何を取り出すか」の3種類の表現を作る。

^sec03-background-self-attention-in-transformer-03

#### 第4文
sentence_id: sec03-background-self-attention-in-transformer-04

> EachL×D query, key, and value matrix is then split intoH L×Dh parts or attention heads, indexed byh, and with dimensionDh = D H, which allow the model to focus on different parts of the history.

日本語訳:
各 L×D の query、key、value 行列は、その後 H 個の L×Dh の部分、すなわち h で添字付けされた attention head に分割される。ここで Dh = D/H であり、これによってモデルは履歴の異なる部分に注目できる。

解説:
要点:
多頭注意により複数の観点から履歴を参照できる。

論文全体での役割:
multi-head attention の仕組みを説明する文。

具体例・直感:
一人の観察者ではなく、複数の観察者が別々のパターンを見るイメージ。

^sec03-background-self-attention-in-transformer-04

#### 第5文
sentence_id: sec03-background-self-attention-in-transformer-05

> The scaled dot-product attention computes a sequence of vector outputs for each head as Z h = Attention(Qh,K h,V h) = Softmax (QhK h⊤ √Dh ) V h.

日本語訳:
スケーリング付きドット積注意は、各ヘッドについて、Zh = Attention(Qh, Kh, Vh) = Softmax(QhKh^T / sqrt(Dh)) Vh としてベクトル出力列を計算する。

解説:
要点:
query と key の類似度で value の重み付き和を計算する。

論文全体での役割:
自己注意の中核計算を与える数式。

具体例・直感:
いま必要な情報に近い過去ほど大きな重みを付けて、その内容を集約する。

^sec03-background-self-attention-in-transformer-05

#### 第6文
sentence_id: sec03-background-self-attention-in-transformer-06

> (1) The attention outputs for each head are concatenated and linearly transformed to get Z, aL byD dimensional matrix.

日本語訳:
各ヘッドの注意出力は連結され、さらに線形変換されて、L×D 次元の行列 Z を得る。

解説:
要点:
各ヘッドの結果を統合して最終的な注意出力に戻す。

論文全体での役割:
multi-head attention の出力統合を説明する。

具体例・直感:
複数の視点で得た情報をまとめて、元の表現次元に戻す処理。

^sec03-background-self-attention-in-transformer-06

#### 第7文
sentence_id: sec03-background-self-attention-in-transformer-07

> A upper triangular mask ensures that queries cannot attend to keys later in the sequence.

日本語訳:
上三角マスクにより、query は系列中でそれより後の key を参照できないようにされる。

解説:
要点:
未来の情報を見ない因果マスクを導入している。

論文全体での役割:
自己回帰生成を成立させる制約を説明する。

具体例・直感:
次を予測するときに答えを先読みしないよう、未来部分を隠している。

^sec03-background-self-attention-in-transformer-07

#### 第8文
sentence_id: sec03-background-self-attention-in-transformer-08

> For other details of the Transfomer model, such as residual connections and learning rates, the reader can refer Vaswani et al. (2017).

日本語訳:
残差接続や学習率など、Transformer モデルのその他の詳細については、読者は Vaswani ら（2017）を参照されたい。

解説:
要点:
標準的な Transformer の詳細は既存研究に委ねている。

論文全体での役割:
背景説明を簡潔にし、既知の要素を引用で済ませる文。

具体例・直感:
本論文の新規性ではない標準設定は元論文に従う、という整理。

^sec03-background-self-attention-in-transformer-08

#### 第9文
sentence_id: sec03-background-self-attention-in-transformer-09

> The feedforward (FF) sub-layer then takes the outputZ from the previous attention sub-layer, and performs two layers of point-wise dense layers on the depth D dimension, as shown in Equation 2.W1,W 2,b 1,b 2 are weights and biases of those two layers.

日本語訳:
次にフィードフォワード（FF）サブ層は、前の注意サブ層からの出力 Z を受け取り、式 2 に示すように、深さ D の次元に対して位置ごとに2層の全結合層を適用する。W1、W2、b1、b2 はそれら2層の重みとバイアスである。

解説:
要点:
注意出力に対して位置ごとの2層 MLP を適用する。

論文全体での役割:
FF サブ層の計算内容を説明する。

具体例・直感:
系列内の各位置を独立に、小さなニューラルネットでさらに変換する。

^sec03-background-self-attention-in-transformer-09

#### 第10文
sentence_id: sec03-background-self-attention-in-transformer-10

> FF(Z) = ReLU(ZW 1 +b1)W2 +b2 (2)

日本語訳:
FF(Z) = ReLU(ZW1 + b1)W2 + b2 である。

解説:
要点:
FF サブ層が線形変換・ReLU・線形変換から成ることを明示している。

論文全体での役割:
FF サブ層の数式定義。

具体例・直感:
基本的な二層 MLP を各位置に同じ形でかけている。

^sec03-background-self-attention-in-transformer-10

### Relative Positional Self-Attention

#### 第1文
sentence_id: sec03-relative-positional-self-attention-01

> As the Transformer model relies solely on positional sinusoids to represent timing information, Shaw et al. (2018) introduced relative position representations to allow attention to be informed by how far two positions are apart in a sequence.

日本語訳:
Transformer モデルはタイミング情報の表現を位置の正弦波のみに依存しているため、Shaw ら（2018）は、系列中の2つの位置がどれだけ離れているかを attention に反映できるよう、相対位置表現を導入した。

解説:
要点:
絶対位置だけでは不十分なので、相対距離を attention に組み込む。

論文全体での役割:
Relative Positional Self-Attention 節の導入と動機付け。

具体例・直感:
「何番目か」だけでなく、「今の位置から何個前・何個後か」も重要だという考え方。

^sec03-relative-positional-self-attention-01

#### 第2文
sentence_id: sec03-relative-positional-self-attention-02

> This involves learning a separate relative position embedding Er of shape (H,L,D h), which has an embedding for each possible pairwise distancer =jk−iq between a query and key in positioniq andjk respectively.

日本語訳:
これは、形状が (H, L, Dh) の別個の相対位置埋め込み Er を学習することを含み、そこには、それぞれ位置 iq と jk にある query と key の間の各ペアごとの距離 r = jk - iq に対する埋め込みが用意される。

解説:
要点:
相対距離ごとに専用の埋め込みを学習して attention に使う。

論文全体での役割:
相対位置表現の具体的なパラメータ化を説明する。

具体例・直感:
「3つ前」「1つ後」など距離ごとに意味の異なるベクトルを持たせるイメージ。

^sec03-relative-positional-self-attention-02

#### 第3文
sentence_id: sec03-relative-positional-self-attention-03

> The embeddings are ordered from distance −L + 1 to 0, and are learned separately for each head.

日本語訳:
埋め込みは距離 −L+1 から 0 までの順に並べられており、各ヘッドごとに別々に学習される。

解説:
要点:
相対位置埋め込みの並び順と、ヘッドごとに独立して学習することを述べている。

論文全体での役割:
相対位置埋め込みの基本設定を定義する文。

具体例・直感:
各ヘッドが「どれくらい前の位置を重視するか」という感覚を別々に持つイメージ。

^sec03-relative-positional-self-attention-03

#### 第4文
sentence_id: sec03-relative-positional-self-attention-04

> In Shaw et al. (2018), the relative embeddings interact with queries and give rise to aSrel, anL×L dimensional logits matrix which modulates the attention probabilities for each head as: RelativeAttention = Softmax (QK⊤ +Srel √Dh ) V.

日本語訳:
Shaw et al. (2018) では、相対埋め込みはクエリと相互作用して、各ヘッドの注意確率を調整する L×L 次元のロジット行列 Srel を生み、注意は RelativeAttention = Softmax((QK^T + Srel)/√Dh) V と計算される。

解説:
要点:
相対位置情報は、注意確率の前段でロジット Srel として加算される。

論文全体での役割:
先行研究の相対位置付き自己注意の仕組みを説明する文。

具体例・直感:
通常の内容ベースのスコア QK^T に、「距離に応じた加点・減点」を足すイメージ。

^sec03-relative-positional-self-attention-04

#### 第5文
sentence_id: sec03-relative-positional-self-attention-05

> (3) We dropped head indices for clarity.

日本語訳:
式(3)では、説明をわかりやすくするためにヘッドの添字を省略した。

解説:
要点:
記法を簡潔にするため、ヘッド方向の添字を省略している。

論文全体での役割:
数式表記に関する注記。

具体例・直感:
本当はヘッドごとに別の量だが、式を読みやすくするためにまとめて書いている。

^sec03-relative-positional-self-attention-05

#### 第6文
sentence_id: sec03-relative-positional-self-attention-06

> Our work uses the same approach to infuse relative distance information in the attention computation, while significantly improving upon the memory footprint for computingSrel.

日本語訳:
本研究でも、注意計算に相対距離情報を組み込むという点では同じアプローチを用いるが、Srel の計算に必要なメモリ使用量を大幅に改善している。

解説:
要点:
発想自体は先行研究と同じだが、計算効率とくにメモリ効率を改善したことが主張。

論文全体での役割:
本論文の貢献を先行研究との対比で示す文。

具体例・直感:
考え方はそのままで、実装だけをかなり省メモリにした。

^sec03-relative-positional-self-attention-06

#### 第7文
sentence_id: sec03-relative-positional-self-attention-07

> For each head, Shaw et al. (2018) instantiate an intermediate tensorR of shape (L,L,D h), containing the embeddings that correspond to the relative distances between all keys and queries.

日本語訳:
Shaw et al. (2018) では各ヘッドについて、すべてのキーとクエリの相対距離に対応する埋め込みを含む、形状 (L, L, Dh) の中間テンソル R を生成する。

解説:
要点:
先行手法は、全トークン対の相対距離埋め込みを明示的に並べた大きなテンソル R を作る。

論文全体での役割:
先行手法のメモリ消費の原因を具体化する文。

具体例・直感:
全ての位置ペアについて距離情報を表にした巨大な三次元配列を作るイメージ。

^sec03-relative-positional-self-attention-07

#### 第8文
sentence_id: sec03-relative-positional-self-attention-08

> Q is then reshaped to an (L, 1,D h) tensor, andSrel = QR⊤.2 This incurs a total space complexity ofO(L2D), restricting its application to long sequences.

日本語訳:
その後、Q は (L, 1, Dh) のテンソルに整形され、Srel = QR^T と計算される。これにより全体の空間計算量は O(L^2D) となり、長い系列への適用が制限される。

解説:
要点:
R を使った計算は長さ L に対して二次のメモリを要し、長系列では扱いにくい。

論文全体での役割:
先行手法のボトルネックを明示する文。

具体例・直感:
系列が長くなるほど必要メモリが急増し、すぐに GPU に載らなくなる。

^sec03-relative-positional-self-attention-08

### Memory Efficient Implementation Of Relative Position-Based Attention

#### 第1文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-01

> We improve the implementation of relative attention by reducing its intermediate memory requirement fromO(L2D) toO(LD), with example lengths shown in Table 1.

日本語訳:
我々は相対注意の実装を改良し、その中間メモリ使用量を O(L^2D) から O(LD) に削減する。具体的な系列長の例は表1に示す。

解説:
要点:
中間メモリを二次から一次に下げたことが中心的な改善点。

論文全体での役割:
この節の主結果を端的に述べる導入文。

具体例・直感:
巨大な中間表を作らずに済むようにして、長い系列でも回せるようにした。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-01

#### 第2文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-02

> We observe that all of the terms we need from QR⊤ are already available if we directly multiply Q withEr, the relative position embedding.

日本語訳:
我々は、QR^T から必要な項は、相対位置埋め込み Er と Q を直接掛け合わせればすでに得られることに着目する。

解説:
要点:
巨大な R を明示的に作らなくても、必要な値は Er への直接計算で得られる。

論文全体での役割:
新しい実装の核心となる観察を述べる文。

具体例・直感:
完成済みの大きな表を作る代わりに、元の部品から必要な値だけ直接計算する発想。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-02

#### 第3文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-03

> After we compute QEr⊤, its (iq,r ) entry contains the dot product of the query in positioniq with the embedding of relative distance r.

日本語訳:
QEr^T を計算すると、その (iq, r) 成分には、位置 iq のクエリと相対距離 r の埋め込みとの内積が入る。

解説:
要点:
QEr^T の各要素が何を意味するかを定義している。

論文全体での役割:
新しい中間行列の意味づけを与える文。

具体例・直感:
行はクエリ位置、列は距離で、各マスはその組み合わせの相性スコア。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-03

#### 第4文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-04

> However, each relative logit (iq,j k) in the matrixSrel from Equation 3 should be the dot product of the query in positioniq and the embedding of the relative distancejk−iq, to match up with the indexing inQK⊤.

日本語訳:
しかし、式(3)の行列 Srel における各相対ロジット (iq, jk) は、QK^T の添字付けと対応させるため、位置 iq のクエリと相対距離 jk−iq の埋め込みとの内積でなければならない。

解説:
要点:
QEr^T の添字は距離ベースだが、最終的な Srel はキー位置ベースで並んでいなければならない。

論文全体での役割:
なぜそのままでは使えず、追加の変換が必要かを説明する文。

具体例・直感:
今の表は「何個離れているか」で並んでいるが、欲しい表は「どのキー位置か」で並んでいる。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-04

#### 第5文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-05

> We therefore need to “skew” QEr⊤ so as to move the relative logits to their correct positions, as illustrated in Figure 1 and detailed in the next section.

日本語訳:
したがって、相対ロジットを正しい位置へ移すために、QEr^T に「skew」を施す必要がある。これは図1に示され、次節で詳しく説明される。

解説:
要点:
距離添字の表を位置添字の表へ並べ替える skew 操作が必要。

論文全体での役割:
次のアルゴリズム説明へつなぐ橋渡しの文。

具体例・直感:
表を少しずつずらして、距離ベースの列を正しいキー位置に対応させる操作。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-05

#### 第6文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-06

> The time complexity for both methods areO(L2D), while in practice our method is 6x faster at length 650.

日本語訳:
両手法の時間計算量はともに O(L^2D) だが、実際には系列長 650 で我々の手法は 6 倍高速である。

解説:
要点:
漸近的な時間計算量は同じでも、実装上は大きく高速化される。

論文全体での役割:
理論計算量と実測性能の違いを補足する文。

具体例・直感:
オーダーは同じでも、無駄な大きいテンソルを作らないぶん実際の処理はかなり速い。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-06

#### 第7文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-07

> Figure 1: Relative global attention: the bottom row describes our memory-efficient “skewing” algorithm, which does not require instantiating R (top row, which is O(L2D)).

日本語訳:
図1: 相対グローバル注意。下段は、R を生成する必要がない我々の省メモリな「skewing」アルゴリズムを示している。上段は R を生成する O(L^2D) の方法である。

解説:
要点:
図1は従来法と提案法を、R の有無とメモリ効率の観点から対比している。

論文全体での役割:
図の要点をまとめるキャプション。

具体例・直感:
上は巨大テンソルを作る正攻法、下は作らずにずらして済ませる方法。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-07

#### 第8文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-08

> Gray indicates masked or padded positions.

日本語訳:
灰色は、マスクされた位置またはパディングされた位置を示す。

解説:
要点:
図中の灰色部分の意味を説明している。

論文全体での役割:
図の凡例。

具体例・直感:
計算対象外の場所を灰色で塗っている。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-08

#### 第9文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-09

> Each color corresponds to a different relative distance.

日本語訳:
各色は異なる相対距離に対応している。

解説:
要点:
図の色分けが相対距離の違いを表す。

論文全体での役割:
図の凡例。

具体例・直感:
同じ色なら、クエリから見て同じだけ離れた位置関係を意味する。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-09

#### 第10文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-10

> 2We assume that the batch size is 1 here.

日本語訳:
ここではバッチサイズを 1 と仮定している。

解説:
要点:
ここまでの式展開は単一系列の場合を前提にしている。

論文全体での役割:
導出条件を明確にする脚注。

具体例・直感:
まずは1本の系列だけで説明して、記法を簡単にしている。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-10

#### 第11文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-11

> With a batch size of B, Q would be reshaped to (L, B, Dh) and Srel would be computed with a batch matrix–matrix product.

日本語訳:
バッチサイズが B の場合、Q は (L, B, Dh) に整形され、Srel はバッチ行列積によって計算される。

解説:
要点:
議論はバッチ処理にも素直に一般化できる。

論文全体での役割:
単一系列の説明を一般のバッチ設定へ拡張する補足。

具体例・直感:
1本ずつではなく、B 本まとめて同じ計算を並列実行するだけ。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-11

#### 第12文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-12

> Table 1: Comparing the overall relative memory complexity (intermediate relative embeddings (R or Er) + relative logitsSrel), the maximal training lengths that can fit in a GPU with 16GB memory assumingDh = 64, and the memory usage per layer per head (in MB).

日本語訳:
表1は、全体の相対メモリ計算量（中間の相対埋め込み R または Er と相対ロジット Srel の和）、Dh = 64 を仮定したときに 16GB の GPU に収まる最大の学習系列長、および各層・各ヘッドあたりのメモリ使用量（MB）を比較している。

解説:
要点:
表1が比較している指標を定義している。

論文全体での役割:
表の読み方を与えるキャプション。

具体例・直感:
何を比べた表なのかを先に整理している。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-12

#### 第13文
sentence_id: sec03-memory-efficient-implementation-of-relative-position-based-attention-13

> Implementation Relative memory Maximal L L = 650 L = 2048 L = 3500 Shaw et al. (2018) O(L2D +L2) 650 108 + 1.7 1100 + 16 3100 + 49 Ours O(LD +L2) 3500 0.17 + 1.7 0.52 + 16 0.90 + 49

日本語訳:
実装ごとの比較では、Shaw et al. (2018) は相対メモリが O(L^2D + L^2) で、16GB GPU で扱える最大系列長は 650 である。一方、提案法は O(LD + L^2) で、最大系列長は 3500 まで伸びる。各層・各ヘッドのメモリ使用量は、L=650 で 108+1.7MB 対 0.17+1.7MB、L=2048 で 1100+16MB 対 0.52+16MB、L=3500 で 3100+49MB 対 0.90+49MB である。

解説:
要点:
提案法は相対埋め込み部分のメモリを劇的に減らし、扱える系列長を大きく伸ばしている。

論文全体での役割:
省メモリ性の定量的な根拠を示す表の本体。

具体例・直感:
ボトルネックだった相対埋め込みの巨大メモリがほぼ消え、長系列が現実的になる。

^sec03-memory-efficient-implementation-of-relative-position-based-attention-13

### The “ Skewing ” Procedure

#### 第1文
sentence_id: sec03-the-skewing-procedure-01

> Hence, we propose a “skewing” procedure to transform an absolute-by-relative (iq,r ) indexed matrix into an absolute-by-absolute (iq,j k) indexed matrix.

日本語訳:
そこで我々は、(iq, r) で添字付けされた「絶対位置×相対距離」行列を、(iq, jk) で添字付けされた「絶対位置×絶対位置」行列へ変換する「skewing」手続きを提案する。

解説:
要点:
skewing とは、距離基準の表現を実際の位置基準の表現へ変換する手続きである。

論文全体での役割:
skewing アルゴリズムそのものを導入する文。

具体例・直感:
「どれだけ離れているか」で並んだ表を、「どの位置を見るか」で並んだ表に組み替える操作。

^sec03-the-skewing-procedure-01

#### 第2文
sentence_id: sec03-the-skewing-procedure-02

> The row indices iq stay the same while the columns indices are shifted according to the following equation:jk =r− (L− 1) +iq.

日本語訳:
行インデックス i_q はそのままにし、列インデックスは次式に従ってシフトする: j_k = r - (L - 1) + i_q。

解説:
要点:
相対位置 r を絶対位置 j_k に写像する式を与えている。

論文全体での役割:
skewing の添字変換の中心式。

具体例・直感:
行は固定し、列だけを横にずらして相対位置表を通常の attention 行列の座標系に合わせる。

^sec03-the-skewing-procedure-02

#### 第3文
sentence_id: sec03-the-skewing-procedure-03

> For example in Figure 1 the upper right green dot in position (0, 2) ofQEr⊤ after skewing has a column index of 2− (3− 1) + 0 = 0, resulting in a position of (0, 0) inSrel.

日本語訳:
例えば図1では、skewing 後の QE_r^T の位置 (0, 2) にある右上の緑点は、列インデックスが 2 - (3 - 1) + 0 = 0 となるため、S_rel では (0, 0) の位置になる。

解説:
要点:
式を具体例に当てはめて、位置がどう移るかを示している。

論文全体での役割:
抽象的な添字変換を図の点で説明する補足。

具体例・直感:
右上の点が左へ詰められ、相対位置ベースの座標から絶対位置ベースの座標へ移る。

^sec03-the-skewing-procedure-03

#### 第4文
sentence_id: sec03-the-skewing-procedure-04

> We outline the steps illustrated in Figure 1 below.

日本語訳:
以下では、図1に示した手順の概要を述べる。

解説:
要点:
これから skewing 手順を段階的に説明する。

論文全体での役割:
手順列挙への導入。

具体例・直感:
図だけでは追いにくい処理を、操作順に言葉で整理している。

^sec03-the-skewing-procedure-04

#### 第5文
sentence_id: sec03-the-skewing-procedure-05

> 1.

日本語訳:
1.

解説:
要点:
手順1の開始を示す。

論文全体での役割:
列挙番号。

具体例・直感:
ここから最初の操作に入る。

^sec03-the-skewing-procedure-05

#### 第6文
sentence_id: sec03-the-skewing-procedure-06

> Pad a dummy column vector of lengthL before the leftmost column.

日本語訳:
最も左の列の前に、長さ L のダミーの列ベクトルをパディングする。

解説:
要点:
後の reshape で位置合わせしやすいように余白を入れる。

論文全体での役割:
skewing 手順の第1段階。

具体例・直感:
先頭に1列分の空きを足して、ずらし操作の土台を作る。

^sec03-the-skewing-procedure-06

#### 第7文
sentence_id: sec03-the-skewing-procedure-07

> 2.

日本語訳:
2.

解説:
要点:
手順2の開始を示す。

論文全体での役割:
列挙番号。

具体例・直感:
次の操作に進む合図である。

^sec03-the-skewing-procedure-07

#### 第8文
sentence_id: sec03-the-skewing-procedure-08

> Reshape the matrix to have shape(L+1,L ).

日本語訳:
行列を形状 (L + 1, L) になるように reshape する。

解説:
要点:
要素の並びを保ったまま、見かけ上の配列形状を変える。

論文全体での役割:
skewing 手順の第2段階。

具体例・直感:
行列の切り方を変えて、対角方向の情報が縦にそろうようにする。

^sec03-the-skewing-procedure-08

#### 第9文
sentence_id: sec03-the-skewing-procedure-09

> (This step assumes NumPy-style row-major ordering.) 3.

日本語訳:
（このステップでは NumPy 方式の行優先順序を仮定する。） 3.

解説:
要点:
reshape の解釈がメモリ順序に依存することを注意し、次の手順3へつなげている。

論文全体での役割:
実装上の注意と次段階への接続。

具体例・直感:
同じ reshape でも要素の並び順の規約が違うと結果が変わる。

^sec03-the-skewing-procedure-09

#### 第10文
sentence_id: sec03-the-skewing-procedure-10

> Slice that matrix to retain only the last l rows and all the columns, resulting in a (L,L ) matrix again, but now absolute-by-absolute indexed, which is theSrel that we need.

日本語訳:
その行列から最後の L 行と全ての列だけを切り出す。すると再び形状 (L, L) の行列になるが、今度は絶対位置どうしで添字付けされており、これが必要な S_rel である。

解説:
要点:
最後の slice によって、目的の absolute-by-absolute な相対位置スコア行列を得る。

論文全体での役割:
global の skewing 手順の締めくくり。

具体例・直感:
不要な余白を落とすと、通常の attention 行列と同じ座標系に整う。

^sec03-the-skewing-procedure-10

### Relative Local Attention

#### 第1文
sentence_id: sec03-relative-local-attention-01

> For very long sequences, the quadratic memory requirement of even baseline Transformer is imprac- tical.

日本語訳:
非常に長い系列では、ベースラインの Transformer でさえ二次的なメモリ要求量は実用的ではない。

解説:
要点:
長系列では通常の self-attention のメモリコストが大きすぎる。

論文全体での役割:
local attention 導入の動機。

具体例・直感:
系列長が2倍になると必要メモリは約4倍になり、すぐ限界に達する。

^sec03-relative-local-attention-01

#### 第2文
sentence_id: sec03-relative-local-attention-02

> Local attention has been used for example in Wikipedia and image generation (Liu et al., 2018; Parmar et al., 2018) by chunking the input sequence into non-overlapping blocks.

日本語訳:
ローカル attention は、例えば Wikipedia や画像生成において、入力系列を重ならないブロックに分割することで用いられてきた（Liu et al., 2018; Parmar et al., 2018）。

解説:
要点:
local attention は既存研究で実際に使われている。

論文全体での役割:
関連研究を踏まえた背景説明。

具体例・直感:
全文を見る代わりに近くの塊だけを見ることで計算量を抑える発想である。

^sec03-relative-local-attention-02

#### 第3文
sentence_id: sec03-relative-local-attention-03

> Each block then attends to itself and the one before, as shown by the smaller thumbnail on the top right corner of Figure 2.

日本語訳:
各ブロックは、そのブロック自身と1つ前のブロックに注意を向ける。これは図2右上の小さな図で示されている。

解説:
要点:
local attention の参照範囲を具体化している。

論文全体での役割:
ブロック化された attention パターンの説明。

具体例・直感:
今の窓と直前の窓だけを見る sliding window に近い。

^sec03-relative-local-attention-03

#### 第4文
sentence_id: sec03-relative-local-attention-04

> To extend relative attention to the local case, we first note that the right block has the same configura- tion as in the global case (see Figure 1) but much smaller: ( L M )2 (whereM is the number of blocks, andN be the resulting block length) as opposed to L2.

日本語訳:
relative attention をローカルの場合に拡張するために、まず右側のブロックはグローバルの場合（図1参照）と同じ構成だが、はるかに小さく、L^2 ではなく N^2 = (L/M)^2 の規模であることに注意する（M はブロック数、N は得られるブロック長）。

解説:
要点:
右ブロックでは、global の仕組みを小さなブロック単位でそのまま使える。

論文全体での役割:
global から local への拡張の基本観察。

具体例・直感:
全長 L の問題を、長さ N の小さな問題に分けて解くイメージである。

^sec03-relative-local-attention-04

#### 第5文
sentence_id: sec03-relative-local-attention-05

> The left block is unmasked with relative indices running from-1 (top right) to-2N + 1 (bottom left).

日本語訳:
左側のブロックはマスクされておらず、相対インデックスは右上の -1 から左下の -2N + 1 まで走る。

解説:
要点:
左ブロックで必要になる相対距離の範囲を定めている。

論文全体での役割:
local 相対位置埋め込みの index 範囲の説明。

具体例・直感:
前のブロックまで見るので、負の距離をより広く表現する必要がある。

^sec03-relative-local-attention-05

#### 第6文
sentence_id: sec03-relative-local-attention-06

> Hence, the learnedEr for the local case has shape (2N− 1,N ).

日本語訳:
したがって、ローカルの場合に学習される E_r の形状は (2N - 1, N) になる。

解説:
要点:
必要な相対距離の範囲から埋め込み行列のサイズが決まる。

論文全体での役割:
local 用パラメータ形状の結論。

具体例・直感:
距離の候補が増えるぶん、E_r の行数も増える。

^sec03-relative-local-attention-06

#### 第7文
sentence_id: sec03-relative-local-attention-07

> Similar to the global case, we first computeQEr⊤ and then use the following procedure to skew it to have the same indexing asQK⊤, as illustrated in Figure 2.

日本語訳:
グローバルの場合と同様に、まず QE_r^T を計算し、その後、図2に示すように、QK^T と同じ添字付けになるよう次の手順で skew する。

解説:
要点:
local でも先に相対位置スコアを計算し、その後 skewing で整列させる。

論文全体での役割:
local 版 skewing 手順の導入。

具体例・直感:
相対距離ベースで作った表を、通常の attention スコア表と同じ座標系に並べ替える。

^sec03-relative-local-attention-07

#### 第8文
sentence_id: sec03-relative-local-attention-08

> 1.

日本語訳:
1.

解説:
要点:
手順1の開始を示す。

論文全体での役割:
列挙番号。

具体例・直感:
local 版の最初の操作に入る。

^sec03-relative-local-attention-08

#### 第9文
sentence_id: sec03-relative-local-attention-09

> Pad a dummy column vector of lengthN after the rightmost column.

日本語訳:
最も右の列の後ろに、長さ N のダミーの列ベクトルをパディングする。

解説:
要点:
local 版では右側に余白を足して整列を始める。

論文全体での役割:
local skewing 手順の第1段階。

具体例・直感:
global 版と似ているが、余白を入れる位置が左右で異なる。

^sec03-relative-local-attention-09

#### 第10文
sentence_id: sec03-relative-local-attention-10

> 2.

日本語訳:
2.

解説:
要点:
手順2の開始を示す。

論文全体での役割:
列挙番号。

具体例・直感:
次の変形操作へ進む合図である。

^sec03-relative-local-attention-10

#### 第11文
sentence_id: sec03-relative-local-attention-11

> Flatten the matrix and then pad with a dummy row of lengthN− 1.

日本語訳:
行列を平坦化し、その後、長さ N - 1 のダミー行でパディングする。

解説:
要点:
要素列を1次元化してから余白を加え、次の並べ替えに備える。

論文全体での役割:
local skewing 手順の第2段階。

具体例・直感:
いったん一直線に並べてから空白を足すことで、狙った斜めのずれを作りやすくする。

^sec03-relative-local-attention-11

#### 第12文
sentence_id: sec03-relative-local-attention-12

> 3.

日本語訳:
3.

解説:
要点:
手順の第3段階を示しています。

論文全体での役割:
相対局所注意の変形手順を順番に整理するための番号です。

具体例・直感:
料理のレシピでいう『手順3』のような目印です。

^sec03-relative-local-attention-12

#### 第13文
sentence_id: sec03-relative-local-attention-13

> Reshape the matrix to have shape (N + 1, 2N− 1).

日本語訳:
その行列を、形状が (N + 1, 2N - 1) になるように変形する。

解説:
要点:
行列の並びを組み替え、相対位置の情報を後で取り出しやすい形にします。

論文全体での役割:
skewing 手順の途中段階として、目的の配置に近づける操作です。

具体例・直感:
対角線上に散らばっている値を、あとで四角く切り出しやすいように並べ替えるイメージです。

^sec03-relative-local-attention-13

#### 第14文
sentence_id: sec03-relative-local-attention-14

> 4.

日本語訳:
4.

解説:
要点:
手順の第4段階を示しています。

論文全体での役割:
変形手順の次の操作へ進むための番号です。

具体例・直感:
レシピの『手順4』に対応するだけのラベルです。

^sec03-relative-local-attention-14

#### 第15文
sentence_id: sec03-relative-local-attention-15

> Slice that matrix to retain only the firstN rows and lastN columns, resulting in a (N,N ) matrix.

日本語訳:
その行列を切り出して、最初の N 行と最後の N 列だけを残し、結果として (N, N) 行列を得る。

解説:
要点:
不要な部分を捨てて、最終的な相対位置スコアの正方行列を作ります。

論文全体での役割:
skewing 手順の仕上げとして、必要な配置だけを取り出す操作です。

具体例・直感:
少し大きめの表を作ってから、欲しい正方形の部分だけを切り抜く感じです。

^sec03-relative-local-attention-15

#### 第16文
sentence_id: sec03-relative-local-attention-16

> Figure 2: Relative local attention: the thumbnail on the right shows the desired configuration forSrel.

日本語訳:
図2：相対局所注意。右側のサムネイルは、S_rel に対して望ましい配置を示している。

解説:
要点:
図が、最終的に S_rel をどのように並べたいかを視覚的に示しています。

論文全体での役割:
本文で述べた変形の目標状態を図で補足する説明です。

具体例・直感:
『完成形はこの並びです』という見取り図を示していると考えると分かりやすいです。

^sec03-relative-local-attention-16

#### 第17文
sentence_id: sec03-relative-local-attention-17

> The “skewing” procedure is shown from left to right.

日本語訳:
「skewing」の手順は、左から右へ示されている。

解説:
要点:
図は左から右の順に読めば、変形の流れを追えます。

論文全体での役割:
図の読み方を指定し、処理の段階を理解しやすくしています。

具体例・直感:
コマ送りの図解を左から順に追うと、行列がどう変わるか見えるということです。

^sec03-relative-local-attention-17

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
