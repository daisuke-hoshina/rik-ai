---
paper_id: paper-2022-museformer
section_id: related-work
section_order: 2
title: Related Work
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 19
created: 2026-04-18
updated: 2026-04-18
---

# Related Work

## 精読

### Symbolic Music Generation

#### 第1文
sentence_id: sec02-symbolic-music-generation-01

> Symbolic music generation aims to exploit machines to compose music scores automatically.

日本語訳:
記号的音楽生成は、機械を用いて楽譜を自動的に作曲させることを目的とする。

解説:
要点:
ここでの exploit machines は少しかたい言い方だが、意味としては「機械を活用する」である。また music scores は、音声波形ではなく、MIDI や楽譜のような記号表現の音楽を指している。

論文全体での役割:
この研究分野が、「音そのもの」よりも「音楽の記述列」を生成することに焦点があると定義している。

具体例・直感:
オーディオ生成ではなく、MIDI や譜面を機械に書かせる研究だと考えると分かりやすい。

^sec02-symbolic-music-generation-01

#### 第2文
sentence_id: sec02-symbolic-music-generation-02

> It has been attracting more and more people to work on it, and the solutions continuously evolve from rule-based models [1] to probabilistic models [17, 18, 2] to deep learning models [6–11].

日本語訳:
この分野にはますます多くの研究者が取り組むようになっており、その解法も、ルールベースモデルから確率モデル、さらに深層学習モデルへと発展してきた。

解説:
要点:
この文は分野の歴史を一文で圧縮している。rule-based models は人が決めた規則で作曲する方法、probabilistic models は音や和音の出現確率を学んで生成する方法、deep learning models は大量データから表現や規則を自動学習する方法である。

論文全体での役割:
音楽生成が、手作業の規則から統計的モデリング、さらに表現学習へ進化してきたと位置づけている。

具体例・直感:
手でルールを書く時代から、データから学ぶ時代へ移ってきたという整理である。

^sec02-symbolic-music-generation-02

#### 第3文
sentence_id: sec02-symbolic-music-generation-03

> In recent years, the Transformer-based models have achieved great success in many text generation tasks [4, 5], thus have also been increasingly applied in the similar music generation tasks.

日本語訳:
近年、Transformer 系モデルは多くのテキスト生成課題で大きな成功を収めており、そのため、類似した音楽生成課題にもますます適用されるようになっている。

解説:
要点:
ここでの論理は Introduction と同じで、音楽もテキストと同様にトークン列として表せるなら、テキスト生成で強かった Transformer を音楽にも使いたくなる、という流れである。ここでの similar music generation tasks は、「テキスト生成と似た性質を持つ音楽生成タスク」という意味である。

論文全体での役割:
音楽生成を系列生成問題として捉え、Transformer 導入の自然さを説明している。

具体例・直感:
単語列を扱う言語モデルの枠組みを、音符列にも持ち込むイメージである。

^sec02-symbolic-music-generation-03

#### 第4文
sentence_id: sec02-symbolic-music-generation-04

> Huang et al. [3] apply Transformer in symbolic music generation for the first time and show that it can achieve better performance compared to previous deep learning models such as recurrent neural networks.

日本語訳:
Huang ら [3] は、記号的音楽生成に Transformer を初めて適用し、それが RNN などの従来の深層学習モデルより良い性能を達成できることを示した。

解説:
要点:
ここで指しているのは Music Transformer である。著者はこれを、symbolic music generation における Transformer 利用の重要な出発点として扱っている。

論文全体での役割:
「Transformer を音楽に持ち込むこと自体はすでに有効だと分かっている」と整理している。

具体例・直感:
Museformer は Transformer 自体を否定するのではなく、その長系列・構造面の弱さを補う改良として位置づけられる。

^sec02-symbolic-music-generation-04

#### 第5文
sentence_id: sec02-symbolic-music-generation-05

> While Transformer shows promising results in music generation, the quadratic complexity of the attention mechanism limits its applications on the typically long music sequences.

日本語訳:
Transformer は音楽生成で有望な結果を示している一方で、attention 機構の二次計算量が、通常非常に長い音楽系列への適用を制限してしまう。

解説:
要点:
ここは Museformer の出発点の一つである。Transformer は強いが、そのままでは長い曲に不向きであり、特にフルソングや多楽器曲では系列長が非常に大きくなり、full attention のコストがボトルネックになる。

論文全体での役割:
Transformer の有効性を認めた上で、そのままでは長い音楽には重すぎると指摘している。

具体例・直感:
良いモデルではあるが、長い曲全体にそのまま適用すると計算が重すぎる、という問題である。

^sec02-symbolic-music-generation-05

#### 第6文
sentence_id: sec02-symbolic-music-generation-06

> To resolve this problem, researchers on symbolic music generation come up with different solutions.

日本語訳:
この問題を解決するために、記号的音楽生成の研究者たちはさまざまな解決策を考案してきた。

解説:
要点:
ここから著者は、既存の対処法を二つ挙げる。したがって 2.1 節は単なる歴史紹介ではなく、既存の解決方向を整理する導入でもある。

論文全体での役割:
既存研究の解法パターンを紹介するための入口になっている。

具体例・直感:
「長い音楽を扱うために、みんな何を工夫してきたか」をここから並べ始める。

^sec02-symbolic-music-generation-06

#### 第7文
sentence_id: sec02-symbolic-music-generation-07

> One popular solution is to design a new representation method to represent musical information in fewer tokens, such as compound word [19] and OctupleMIDI [20].

日本語訳:
一つの一般的な解決策は、音楽情報をより少ないトークン数で表せるような新しい表現法を設計することであり、たとえば compound word [19] や OctupleMIDI [20] がある。

解説:
要点:
これは表現の圧縮である。モデルを変える前に、そもそも入力列を短くしてしまおう、という発想であり、音高・長さ・位置・楽器などをバラバラに持つのではなく、あるまとまりに圧縮して、1 イベントあたりのトークン数を減らす。

論文全体での役割:
長系列問題への一つ目の既存解法として、表現側の工夫を整理している。

具体例・直感:
複数の属性を一つに束ねて、列全体を短くするアプローチである。

^sec02-symbolic-music-generation-07

#### 第8文
sentence_id: sec02-symbolic-music-generation-08

> While this solution indeed decreases the lengths of music sequences to a certain extent, full-song music sequences are still too long for Transformer to handle.

日本語訳:
この解決策はたしかに音楽系列の長さをある程度は短くするが、フルソングの音楽系列はそれでもなお Transformer にとって長すぎる。

解説:
要点:
ここが重要である。表現圧縮は効くが根本解決ではなく、たとえば 15,000 トークンが 8,000 トークンになっても依然として長い、という感覚である。

論文全体での役割:
表現側の工夫だけでは足りない、という判断を示している。

具体例・直感:
少し短くしても、フルソング長ではまだ重いままである。

^sec02-symbolic-music-generation-08

#### 第9文
sentence_id: sec02-symbolic-music-generation-09

> Another solution is to use a long-sequence Transformer variant as the backbone.

日本語訳:
もう一つの解決策は、長系列対応の Transformer 変種をバックボーンとして用いることである。

解説:
要点:
こちらは表現ではなく、モデル側を長系列向けに変えるアプローチである。ここでいう backbone は、システムの中核となる基盤モデルという意味である。

論文全体での役割:
長系列問題への二つ目の既存解法として、モデル側の工夫を整理している。

具体例・直感:
音楽用 Transformer を一から作る代わりに、すでにある long-sequence Transformer を核として使う発想である。

^sec02-symbolic-music-generation-09

#### 第10文
sentence_id: sec02-symbolic-music-generation-10

> For example, Huang and Yang [21] use Transformer-XL [13], and Hsiao et al. [19] use Linear Transformer [15].

日本語訳:
たとえば、Huang and Yang [21] は Transformer-XL [13] を用い、Hsiao ら [19] は Linear Transformer [15] を用いている。

解説:
要点:
ここでは実例を示している。Pop Music Transformer は Transformer-XL を採用し、Compound Word Transformer は Linear Transformer を採用している、という位置づけである。

論文全体での役割:
音楽生成研究でも、NLP 由来の長系列モデルを借りてくる流れがすでにあることを示している。

具体例・直感:
長い入力を扱える既存の Transformer 変種を、そのまま音楽にも持ち込んでいる。

^sec02-symbolic-music-generation-10

#### 第11文
sentence_id: sec02-symbolic-music-generation-11

> Although these models can process long sequences, they are initially designed for NLP tasks and cannot well model the music structures.

日本語訳:
これらのモデルは長い系列を処理できるものの、もともとは NLP タスク向けに設計されたものであり、音楽構造をうまくモデリングできない。

解説:
要点:
これが 2.1 節の一番大事な結論である。長さに対応できることと、音楽らしい構造を扱えることは別であり、既存 long-sequence Transformer は、どの小節どうしが対応しているかを音楽的にうまく扱えない。

論文全体での役割:
長さの問題は少し解決しても、構造の問題は残る、という核心を述べている。

具体例・直感:
長い列は読めても、曲の再現や反復をうまく作れるとは限らない。

^sec02-symbolic-music-generation-11

#### 第12文
sentence_id: sec02-symbolic-music-generation-12

> We will introduce and discuss more about the long-sequence Transformers in the following section.

日本語訳:
長系列 Transformer については、次の節でさらに紹介し議論する。

解説:
要点:
これは節の橋渡しである。2.1 では「音楽生成研究では何が試されてきたか」を簡単に述べ、次の 2.2 で「long-sequence Transformer にはどんな種類があるか」を整理する。

論文全体での役割:
2.1 から 2.2 への流れを自然につないでいる。

具体例・直感:
ここで音楽側の話を一旦まとめ、次でモデル側の分類へ進む。

^sec02-symbolic-music-generation-12

### Long-Sequence Transformers

#### 第1文
sentence_id: sec02-long-sequence-transformers-01

> Many Transformer variants have been proposed to tackle long-sequence tasks [12], which in general can be categorized into the following types.

日本語訳:
長系列タスクに対処するために多くの Transformer 変種が提案されており、一般には次のようなタイプに分類できる。

解説:
要点:
ここから著者は、long-sequence Transformer を俯瞰的に整理する。これは Museformer の立ち位置を明確にするための分類である。

論文全体での役割:
既存 long-sequence Transformer の全体像を示す入口になっている。

具体例・直感:
既存法はだいたいこの型に入る、そして Museformer はその弱点を埋める、と言うための準備である。

^sec02-long-sequence-transformers-01

#### 第2文
sentence_id: sec02-long-sequence-transformers-02

> 1) Recurrent Transformer, which encodes sequences chunk by chunk [13, 22, 23]. 2) Sparse attention, which sparsifies the attention layout with either predefined patterns [14, 24, 25, 16, 26], or with content-based patterns [27–31]. 3) Linearized attention, which replaces the exponent of the inner product of features with the multiplication of feature maps [15, 32–34]. 4) Compression-based attention, which reduces the number of queries or key-value pairs by compressing the contextual representations [35–37].

日本語訳:
1）Recurrent Transformer：系列をチャンクごとに符号化するもの [13, 22, 23]。2）Sparse attention：あらかじめ決めたパターン [14, 24, 25, 16, 26] または内容依存のパターン [27–31] によって attention 配置を疎にするもの。3）Linearized attention：特徴の内積の指数計算を特徴写像の積で置き換えるもの [15, 32–34]。4）Compression-based attention：文脈表現を圧縮することで、query や key-value の数を減らすもの [35–37]。

解説:
要点:
この一文は長いが、long-sequence Transformer の主要 4 系統をまとめている。Recurrent Transformer は長い系列を小分けにし前のチャンクの情報を引き継ぐ方式で、代表が Transformer-XL である。Sparse attention は全ペアを見ず一部だけ attention を張る方式である。Linearized attention は attention の計算式そのものを近似して計算量を落とす。Compression-based attention は過去をそのまま全部持たず、圧縮した要約表現を参照する。

論文全体での役割:
既存法が「一部だけ見る」「全体を近似する」「全体を圧縮する」といった方向に分かれることを整理している。

具体例・直感:
長系列を扱う方法は、分割する、疎に見る、式を近似する、要約する、のどれかに寄っていると理解できる。

^sec02-long-sequence-transformers-02

#### 第3文
sentence_id: sec02-long-sequence-transformers-03

> In addition, some models also try to combine multiple techniques, such as Compressive Transformer [22] that combines recurrent and compression-based methods, Poolingformer [36] and Transformer-LS [38] that combine sparse attention and compression-based methods.

日本語訳:
さらに、複数の技法を組み合わせようとするモデルもあり、たとえば Compressive Transformer [22] は recurrent と compression-based を組み合わせ、Poolingformer [36] や Transformer-LS [38] は sparse attention と compression-based を組み合わせている。

解説:
要点:
著者は、既存研究が単純な一系統だけではないことも認めている。つまり long-sequence Transformer の世界では、すでにハイブリッド化が進んでいるということだ。

論文全体での役割:
既存 long-sequence Transformer の発展形として、複合型手法の流れも押さえている。

具体例・直感:
一つの工夫だけでは足りないので、分割・疎化・圧縮を組み合わせる発想がすでにある。

^sec02-long-sequence-transformers-03

#### 第4文
sentence_id: sec02-long-sequence-transformers-04

> Existing works on music generation directly adopt some of those long-sequence Transformers to process long music sequences, but it is suboptimal due to the unique structures of music.

日本語訳:
音楽生成の既存研究では、それらの長系列 Transformer の一部をそのまま採用して長い音楽系列を処理しているが、音楽固有の構造のために、それは最適とは言えない。

解説:
要点:
ここで著者は再び、単なる転用への不満をはっきり述べている。音楽には音楽特有の構造があるので、NLP 用 long-sequence Transformer をそのまま持ち込むだけでは不十分だという主張である。

論文全体での役割:
長さだけでなく、構造に合わせた設計が必要だという論点に議論を戻している。

具体例・直感:
文章向けの道具を音楽にそのまま当てても、音楽らしい反復や戻りには合いにくい。

^sec02-long-sequence-transformers-04

#### 第5文
sentence_id: sec02-long-sequence-transformers-05

> In general, music has many repeating or similar pieces, many of which are distant from each other, and the distance is measured by time units such as bar or beat instead of the number of tokens.

日本語訳:
一般に音楽には繰り返しや類似する部分が多く存在し、その多くは互いに離れている。そしてその距離は、トークン数ではなく、小節や拍といった時間単位で測られる。

解説:
要点:
これはとても重要な観点である。NLP では「何トークン前か」が自然な距離概念になりやすいが、音楽で重要なのはしばしば 4 小節前、8 小節前、16 小節前のような距離である。つまり音楽の構造的距離は、token distance より bar / beat distance の方が本質的だ。

論文全体での役割:
Museformer が bar 単位で attention を設計する理由を下支えしている。

具体例・直感:
音楽では「何トークン前」より「何小節前」が重要なことが多い。

^sec02-long-sequence-transformers-05

#### 第6文
sentence_id: sec02-long-sequence-transformers-06

> Therefore, the receptive fields of the existing recurrent Transformers or sparse attention methods cannot cover the many ranges of structure-related content.

日本語訳:
したがって、既存の recurrent Transformer や sparse attention 法の受容野では、構造に関連する内容が存在する多くの範囲をカバーできない。

解説:
要点:
receptive field は、「ある現在位置に影響を与えられる入力範囲」と考えると分かりやすい。局所窓や直近メモリだけでは、今の小節に重要な 8 小節前、16 小節前、32 小節前などが視野に入らないことがある。

論文全体での役割:
既存の recurrent / sparse 系が、音楽構造の要となる遠距離反復に弱いと結論づけている。

具体例・直感:
短距離の依存関係には強くても、遠く離れた再現や繰り返しには弱い。

^sec02-long-sequence-transformers-06

#### 第7文
sentence_id: sec02-long-sequence-transformers-07

> Although the linearized or compression-based attention can cover the whole sequence, they do not precisely capture the correlation between each pair of tokens and may have shortcomings in generating repeating or similar music pieces.

日本語訳:
一方で、linearized attention や compression-based attention は系列全体をカバーできるものの、各トークン対の相関を精密には捉えられず、繰り返しや類似した音楽断片の生成には弱点を持つ可能性がある。

解説:
要点:
こちらは逆方向の批判である。全体を見られても、近似や圧縮のせいで、「どの部分がどの部分に対応しているか」を鋭く捉えられないことがある。音楽の反復構造では、似ている部分、再現される部分、少し変形された対応部分をきめ細かく捉える必要がある。

論文全体での役割:
単なる全体カバーでは足りず、精密な局所対応も必要だという結論を導いている。

具体例・直感:
広くは見えるが、細かな対応付けが甘いので、同じメロディの再現や微妙な変形を外しやすい。

^sec02-long-sequence-transformers-07

## 全体の流れ

- 2.1 の要点: symbolic music generation ではすでに Transformer が有効であり、長系列問題への対策として表現圧縮と long-sequence Transformer の導入が試されてきた。
- 2.2 の要点: long-sequence Transformer には主要な系統がいくつかあるが、音楽では bar / beat 単位の距離や遠距離反復が重要なので、そのままでは十分でない。
- この節の結論: 既存法は長さには工夫しているが、音楽構造に最適化されていない。
