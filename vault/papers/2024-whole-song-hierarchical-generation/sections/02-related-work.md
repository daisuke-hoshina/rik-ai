---
paper_id: paper-2024-whole-song-hierarchical-generation
section_id: related-work
section_order: 2
title: Related Work
status: draft
coverage_status: pdf_aligned_manual
source_sentence_count: pending
source_session: 2026-04-15-02
created: 2026-04-16
updated: 2026-04-17
---

# Related Work

## 精読

### 導入文
sentence_id: sec02-intro

> In this section, we first review music structure in musicology in Section 2.1, followed by music structure modeling in deep music generation approaches in Section 2.2. Finally, in Section 2.3 we review the state-of-the-art deep generative methods relevant to the problem of whole-song generation.

日本語訳:
この節では、まず 2.1 節で音楽学における音楽構造を概観し、続いて 2.2 節で深層音楽生成アプローチにおける音楽構造モデリングを扱う。最後に 2.3 節で、全曲生成の問題に関連する最先端の深層生成手法をレビューする。

解説:
この導入文は、`Related Work` をどう読むべきかの地図を先に与えている。著者は、いきなり最近のモデル比較に入るのではなく、まず音楽学の理論、次に深層音楽生成の整理、最後に diffusion 系譜へ進む。つまりこの論文は、「音楽理論の延長として生成モデルを設計している」という立場を、関連研究の並べ方そのもので示している。

^sec02-intro

### 2.1 音楽学における音楽構造

この sub section では、音楽理論側で長く議論されてきた `compositional hierarchy` の系譜を整理している。

#### 第1文
sentence_id: sec02-2-1-01

> Traditional music theory focuses on the analysis of music structure in terms of counterpoint (Clementi et al., 2010), harmony (Schoenberg, 1983), forms (Koch, 1787), etc.

日本語訳:
伝統的な音楽理論は、対位法、和声、形式などの観点から音楽構造を分析することに焦点を当ててきた。

解説:
この文は、「音楽構造を考えること自体は新しくない」と確認している。対位法、和声、形式はいずれも、音楽を単なる音の並びではなく、関係のある構造として読むための枠組みである。著者はここで、自分たちの問題設定が深層学習ブームの中で突然生まれたものではなく、長い音楽理論の伝統に根差していると示している。

^sec02-2-1-01

#### 第2文
sentence_id: sec02-2-1-02

> In the early 20th century, a more comprehensive theory, Schenkerian analysis (Schenker, 1979), emerged with a focus on the generative procedure of music.

日本語訳:
20 世紀初頭には、より包括的な理論であるシェンカー分析が登場し、音楽の生成手続きそのものに焦点を当てた。

解説:
シェンカー分析がここで重要なのは、完成した表面だけを見るのではなく、「音楽がどう段階的に形作られるか」を考える理論だからである。この論文も、音楽を一気に出力するのではなく、段階を追って具体化していく発想を採っている。したがって、この文は単なる文献紹介ではなく、本論文の思想的な祖先を示している。

^sec02-2-1-02

#### 第3文
sentence_id: sec02-2-1-03

> The theory introduces a compositional hierarchy of music, aiming to show how a piece is composed from its background, the normal form of music, to its middle ground, where music form and rough music development are realized, and finally to the foreground, the actual composition.

日本語訳:
この理論は、音楽の compositional hierarchy を導入し、作品が背景層、すなわち音楽の基本形から、中間層、すなわち音楽形式や大まかな展開が実現される層を経て、最終的に前景、すなわち実際の作品へと構成される様子を示そうとする。

解説:
この文は、本論文が使う `compositional hierarchy` の意味を音楽学の文脈で説明している。背景、中景、前景という段階は、この論文の高位層から低位層へだんだん具体化していく設計とよく似ている。著者がやろうとしているのは、この理論的階層をそのまま深層生成で扱える言語へ翻訳することだと理解すると分かりやすい。

^sec02-2-1-03

#### 第4文
sentence_id: sec02-2-1-04

> Nowadays, compositional hierarchy is still prevalent in modern musicology.

日本語訳:
今日でも、compositional hierarchy は現代音楽学において広く用いられている。

解説:
この文は、階層的な見方が古典理論の遺物ではないことを示している。著者は、自分たちの設計が「昔の理論を無理に持ってきたもの」ではなく、今でも有効な考え方に基づいていると主張したい。つまり、理論的背景の正当性をここで補強している。

^sec02-2-1-04

#### 第5文
sentence_id: sec02-2-1-05

> Notable developments include Tagg (1982), a general compositional hierarchy for pop music, and Generative Theory of Tonal Music (GTTM) (Lerdahl & Jackendoff, 1996), a theory focusing on the definition and analysis of formal musical syntax.

日本語訳:
重要な発展としては、ポップ音楽のための一般的な compositional hierarchy を扱う Tagg (1982) や、形式的な音楽統語論の定義と分析に焦点を当てる Generative Theory of Tonal Music (GTTM) がある。

解説:
この文は、本論文の対象と理論背景をさらに絞り込んでいる。Tagg はポップ音楽に固有の構造理解へつながり、GTTM は音楽を統語的・形式的に扱う視点を与える。つまり著者は、ポップスという実践的対象と、形式化しやすい理論枠組みの両方を下敷きにしている。

^sec02-2-1-05

#### 第6文
sentence_id: sec02-2-1-06

> From a computational perspective, these studies provide more formal music features and computer-friendly generative processes (Hamanaka et al., 2015; 2016).

日本語訳:
計算的な観点から見ると、これらの研究は、より形式的な音楽特徴や、コンピュータで扱いやすい生成過程を提供している。

解説:
ここで初めて、音楽学の理論が計算モデルにどう役立つかが明示される。理論があることで、どんな特徴量を切り出せばよいか、どの段階で何を生成すればよいかを設計しやすくなる。著者はこの文によって、「音楽理論は飾りではなく、実装可能なヒントを与える」と言っている。

^sec02-2-1-06

#### 第7文
sentence_id: sec02-2-1-07

> The focus of this paper is to further leverage the compositional hierarchy of music to develop a fully computable language and to model it with deep neural networks.

日本語訳:
本論文の焦点は、この compositional hierarchy をさらに活用して、完全に計算可能な言語を構築し、それを深層ニューラルネットワークでモデル化することにある。

解説:
2.1 節の締めとして、この論文の立ち位置がはっきりする。著者は音楽学の概念を紹介して終わるのではなく、それを `fully computable language` に落とし込みたいと言っている。つまり、この論文の新規性は「理論を知っていること」ではなく、「理論を機械が扱える表現へ変換したこと」にある。

^sec02-2-1-07

### 2.2 深層音楽生成における音楽構造モデリング

この sub section では、深層音楽生成の既存研究を `implicit` と `explicit` という 2 つの整理軸で捉え直している。

#### 第1文
sentence_id: sec02-2-2-01

> Recent advances in deep generative models have greatly improved music generation quality, primarily by more effective modeling of the local musical structure in two ways: implicit and explicit.

日本語訳:
近年の深層生成モデルの進歩は、主として局所的な音楽構造をより効果的にモデル化することによって、音楽生成品質を大きく向上させてきた。その方法は大きく implicit と explicit の 2 つに分けられる。

解説:
この文は、深層音楽生成研究を整理するための新しい軸を提示している。重要なのは、多くの成功が「局所構造」の改善に支えられていると著者が見ている点である。つまり本論文は、その成功を認めた上で、「ではフレーズや全曲レベルではどうするのか」という次の問題へ進もうとしている。

^sec02-2-2-01

#### 第2文
sentence_id: sec02-2-2-02

> Implicit approaches, exemplified by models such as Music Transformer (Huang et al., 2019), MuseBERT (Wang & Xia, 2021), and Jukebox (Dhariwal et al., 2020), learn structures by predicting and filling musical events, often revealing context dependencies via attention weights.

日本語訳:
Music Transformer、MuseBERT、Jukebox のようなモデルに代表される implicit なアプローチは、音楽イベントを予測したり補完したりすることで構造を学習し、しばしば attention weight を通して文脈依存性を明らかにする。

解説:
`implicit` とは、構造ラベルを最初から明示せず、予測タスクを通じてモデルが暗黙に構造を学ぶ方法である。あとから attention を見ると「この部分がサビを参照していそうだ」と読める場合はあるが、最初から人が編集しやすい形で構造を定義しているわけではない。つまり implicit は強力だが、構造の意味づけが後付けになりやすい。

^sec02-2-2-02

#### 第3文
sentence_id: sec02-2-2-03

> Explicit approaches leverage domain knowledge to define music features or extract interpretable music representations, allowing the learning of structures like measure-level pitch contour and accompaniment (Yang et al., 2019; Wang et al., 2020b; Dai et al., 2021; Zhao et al., 2023).

日本語訳:
一方、explicit なアプローチは、ドメイン知識を利用して音楽特徴を定義したり、解釈可能な音楽表現を抽出したりすることで、小節レベルのピッチ輪郭や伴奏のような構造を学習可能にする。

解説:
`explicit` は、人が意味を説明できる構造や特徴を最初から表現に埋め込む方法である。こちらは制御しやすく、何を学んでいるかも理解しやすい反面、設計者側に音楽知識が必要になる。著者がこの整理を入れているのは、次の文で「自分たちは両方の良さを取りにいく」と言うためである。

^sec02-2-2-03

#### 第4文
sentence_id: sec02-2-2-04

> This study aims to combine both explicit and implicit approaches and further model phrase and whole-song structures.

日本語訳:
本研究は、explicit と implicit の両方のアプローチを組み合わせ、さらにフレーズ構造と全曲構造までモデル化することを目指す。

解説:
この文は、著者の戦略を短くまとめている。階層言語の定義は explicit 側の強みを使い、diffusion model による生成は implicit 側の強みを使う、という役割分担で読むと分かりやすい。さらに対象をフレーズや全曲まで広げることで、既存研究が主に得意としていた局所構造より先へ進もうとしている。

^sec02-2-2-04

#### 第5文
sentence_id: sec02-2-2-05

> The explicit modeling lies in our definition of a computational hierarchical music language, and the implicit modeling of the structure lies in the cascaded diffusion models.

日本語訳:
explicit なモデリングは、著者たちが定義する計算可能な階層的音楽言語にあり、implicit な構造モデリングは、cascaded diffusion model 側にある。

解説:
この文は、論文全体の設計図を理解するうえで特に重要である。人間が意味のある層構造を用意し、その上でモデルが各層の統計的パターンを学習する、という分業になっている。つまり本論文の新しさは、表現設計と学習モデルのどちらか片方ではなく、その組み合わせ方にある。

^sec02-2-2-05

### 2.3 全曲生成に関連する深層生成手法

この sub section では、特に diffusion 系の生成手法と cascaded / multi-scale な発想が、本論文の提案にどうつながるかを整理している。

#### 第1文
sentence_id: sec02-2-3-01

> Diffusion models, after their success in image and audio domains, have very recently been applied to music generation (Mittal et al., 2021; Li & Sung, 2023; Min et al., 2023).

日本語訳:
diffusion model は、画像や音声領域での成功を経て、ごく最近になって音楽生成にも適用されるようになってきた。

解説:
この文は、diffusion model を使うこと自体の自然さを説明している。音楽生成ではまだ新しい流れだが、画像や音声での成功があるため、単なる思いつきではなく有望な延長線上の選択だと分かる。著者はここで、「なぜ diffusion を採るのか」という基本的な納得感を作っている。

^sec02-2-3-01

#### 第2文
sentence_id: sec02-2-3-02

> Besides high sample quality, diffusion models naturally lead to coherent local structures with the innate inpainting method Lugmayr et al. (2022), i.e., by generating music segments conditioned on surrounding contexts.

日本語訳:
diffusion model は高いサンプル品質だけでなく、もともと備わる inpainting 的な方法により、周辺文脈を条件として音楽断片を生成することで、局所構造の一貫性も自然に実現しやすい。

解説:
この文は、diffusion が音楽に向いている理由をもう一段具体化している。`inpainting` はもともと画像で「欠けた部分を、周囲の絵柄に合うように埋める」操作を指す。音楽でいえば、「前の数小節」と「後ろの数小節」を見ながら、その間の欠けた小節を自然につなぐように生成するイメージである。

たとえば、直前では同じリズム型の伴奏が続き、直後ではコードが G に着地しているとする。このときモデルは、間の小節を完全に自由生成するのではなく、拍感、和声の流れ、メロディの輪郭、伴奏パターンが前後と矛盾しないよう補完する。こうすると、小節ごとに独立して作る場合よりも、フレーズの接続や局所的な一貫性を保ちやすい。著者は、diffusion の強みを「きれいに生成できること」だけでなく、「周辺文脈を見ながら自然につなげられること」にも見ている。

^sec02-2-3-02

#### 第3文
sentence_id: sec02-2-3-03

> As for long-term structures, we recently saw the design of cascaded diffusion modeling in Moussai Schneider et al. (2023), which generates high-fidelity audios using multi-scale sampling.

日本語訳:
長期構造に関しては、最近 Moussai において cascaded diffusion modeling が提案されており、これは multi-scale sampling を用いて高忠実度の音声を生成する。

解説:
ここでは、自分たちの `cascaded diffusion` という選択に直接つながる先行研究が示されている。ポイントは `multi-scale` で、粗いスケールから細かいスケールへ順に生成する考え方である。この論文も同じ発想を採るが、対象を音声ではなく記号音楽へ移している。

^sec02-2-3-03

#### 第4文
sentence_id: sec02-2-3-04

> In this study, our focus is on symbolic music and we adopt the idea of multi-scale generation with cascaded models.

日本語訳:
本研究では、対象を symbolic music に置きつつ、cascaded model による multi-scale generation の考え方を採用する。

解説:
この文は、先行研究との共通点と差分を一度に示している。共通点は multi-scale な生成思想を使うこと、差分は対象が symbolic music であることだ。つまり著者は、既存の diffusion の強みを借りつつ、自分たちが解きたい全曲の記号音楽生成へ合わせて組み直している。

^sec02-2-3-04

#### 第5文
sentence_id: sec02-2-3-05

> Additionally, we integrate the cascaded process with the proposed hierarchical music language, so that each layer of the diffusion model focuses on a certain interpretable aspect of music composition.

日本語訳:
さらに、著者たちはこの cascaded process を提案する hierarchical music language と統合し、それによって diffusion model の各層が、音楽構成のうち特定の解釈可能な側面に集中するようにしている。

解説:
ここが 2.3 節の核心である。単なる多段 diffusion であれば、各段が何を担当しているかは曖昧になりがちだが、この論文では階層言語がその役割をはっきり与えている。言い換えると、「何段あるか」だけでなく、「各段が音楽のどの意味を持つか」まで設計されている点が独自性である。

^sec02-2-3-05

#### 第6文
sentence_id: sec02-2-3-06

> In particular, all levels of music languages are defined as image-like representations.

日本語訳:
特に、音楽言語のすべてのレベルは image-like representation として定義される。

解説:
この文は、表現設計とモデル選択がどうつながっているかを再確認している。各層を画像のように表現することで、画像向け diffusion の枠組みを素直に使える。つまり、この論文では「階層言語を定義すること」と「画像 diffusion を適用可能にすること」が同じ設計の中で結びついている。

^sec02-2-3-06

#### 第7文
sentence_id: sec02-2-3-07

> Inspired by sketch- and stroke-based image synthesis Cheng et al. (2023), we model hierarchical music generation by regarding high-level and low-level music languages as the background and foreground “strokes”, respectively.

日本語訳:
sketch ベースおよび stroke ベースの画像合成に着想を得て、著者たちは高位の音楽言語と低位の音楽言語を、それぞれ背景と前景の「ストローク」とみなすことで、階層的音楽生成をモデル化する。

解説:
この文は、読者が直感的に理解しやすい比喩を与えてくれる。高位層は絵の大まかな構図や下書きに近く、低位層は細部の描き込みに近い。つまり著者は、音楽生成を「最初から完成絵を出す」問題ではなく、「大まかな設計から細部へ描き進める」問題として捉えている。

^sec02-2-3-07

## 全体の流れ

1. まず、音楽学では昔から compositional hierarchy が重要概念だったと整理する。
2. 次に、深層音楽生成の既存研究を implicit / explicit の 2 方向に分ける。
3. そのうえで、本論文は explicit な階層言語と implicit な cascaded diffusion を組み合わせる立場だと示す。
4. 最後に、diffusion と multi-scale cascaded modeling の先行研究を踏まえつつ、それを symbolic music と hierarchical language に結びつけるのが本論文の独自性だと位置づける。
