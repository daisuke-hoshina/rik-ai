---
paper_id: paper-2023-figaro-generating-symbolic-music-with-fine-grained-artistic-control
section_id: performance-evaluation
section_order: 5
title: Performance Evaluation
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 23
created: 2026-04-18
updated: 2026-04-18
---

# Performance Evaluation

## 精読

### Fluency

#### 第1文
sentence_id: sec05-fluency-01

> We use perplexity (PPL) as a way to measure fluency and to compare the likelihood of different models in addition to task-specific metrics.

日本語訳:
我々は、パープレキシティ（PPL）を、タスク固有の指標に加えて、流暢性を測定し、異なるモデル間の尤度を比較する手段として用いる。

解説:
要点:
この文は、モデル性能評価において、タスク指標だけではなく PPL を補助指標として使い、生成品質の比較基準を広げることを示している。

論文全体での役割:
Performance Evaluation の Fluency サブセクションにおいて、比較対象としての汎用的な品質指標を導入する役割。

具体例・直感:
たとえば同じテストでも、精度だけでなく『文章として自然か』『モデルはどの程度確信を持って出力しているか』を同時に見るための測り方を追加する、という設計。

^sec05-fluency-01

#### 第2文
sentence_id: sec05-fluency-02

> The perplexity measures the likelihood of sequences while normalizing over the sequence length, which makes it better suited to comparing sequences of different lengths than the negative log-likelihood.

日本語訳:
パープレキシティは系列長で正規化した確率を用いて系列の尤度を評価するため、負の対数尤度よりも長さの異なる系列同士を比較するのに適している。

解説:
要点:
長さに依存しない比較を行うため、PPL が NLL より有利であることを説明している。

論文全体での役割:
Fluency 指標の採用理由を正当化し、なぜタスク比較に PPL を使うかを理論的に支える位置づけ。

具体例・直感:
10語の文と100語の文を比べると、単純な合計対数尤度では長い文が不利になりやすいが、PPL は1語あたりの平均的な尤度のように扱うため長さ差の影響を抑えられる。

^sec05-fluency-02

### Description Fidelity

#### 第1文
sentence_id: sec05-description-fidelity-01

> We also quantitatively evaluate the fidelity of generated sequences to the given condition.

日本語訳:
さらに、生成された系列が与えられた条件にどれだけ忠実であるかについても、定量的に評価する。

解説:
要点:
条件付き生成性能を測るために、流暢性だけでなく「条件遵守」を別軸で数値化することを示している。

論文全体での役割:
Description Fidelity サブセクションの導入文として、評価軸を流暢性から条件忠実性へ拡張する転換点。

具体例・直感:
たとえば『明るい曲』などの指定からメロディを生成する場合、音楽的に綺麗でも条件に合っていなければ高スコアにはならないというチェックを設けるイメージ。

^sec05-description-fidelity-01

#### 第2文
sentence_id: sec05-description-fidelity-02

> Let x denote a test sample andF (x) its description.

日本語訳:
テストサンプルを $x$、その記述を $F(x)$ と表す。

解説:
要点:
条件忠実性評価で使う記号を定義し、後続の式や評価定義の基盤を作る。

論文全体での役割:
Description Fidelity で記法を整備し、定量評価式へ接続するための定義文。

具体例・直感:
各入力サンプルに対応する説明文を、$x \leftrightarrow F(x)$ という対応表として扱う、という土台づくり。

^sec05-description-fidelity-02

#### 第3文
sentence_id: sec05-description-fidelity-03

> Then we generate ˆx by sampling the model conditioned on F (x) and examine x and ˆx for similarity.

日本語訳:
次に、$F(x)$ を条件としてモデルから $\hat{x}$ をサンプリングで生成し、$x$ と $\hat{x}$ の類似性を比較する。

解説:
要点:
生成モデルを与えられた入力記述 $F(x)$ から再構成し、元の入力 $x$ との一致度を直接検証する評価手順を示している。

論文全体での役割:
説明忠実度（Description Fidelity）を測る実験手順の核心部分で、モデルが記述条件をどこまで保持できるかを示す。

具体例・直感:
実際に「説明書き」を同じ条件として、元のデータを再生成させ、答えと問題を見比べるような自己再構成テスト。近ければ条件理解が良い。

^sec05-description-fidelity-03

#### 第4文
sentence_id: sec05-description-fidelity-04

> Metrics are computed as an empirical estimate over the test distribution.

日本語訳:
評価指標はテスト分布に基づく経験的推定として計算される。

解説:
要点:
指標値は理論上の期待値ではなく、テストデータ集合上でのサンプル平均として求めることを明示している。

論文全体での役割:
実験設定の再現性を担保するための計算定義であり、結果の汎化性能評価の根拠を与える。

具体例・直感:
実際のデータを複数引いて平均を取る、機械学習でいう「validation/test setでのスコア算出」と同じ考え方。

^sec05-description-fidelity-04

#### 第5文
sentence_id: sec05-description-fidelity-05

> More details and exact formulas are given in Appendix D.

日本語訳:
詳細な説明と厳密な式は付録Dに示す。

解説:
要点:
本文では要点のみ示し、厳密な数式定義は付録に切り出している。

論文全体での役割:
本文の可読性を保ちつつ、評価指標の厳密定義は後ろの補助情報として提供する導線を置いている。

具体例・直感:
本編は流れと結論を優先し、必要なら付録で式を展開する、論文でよく使う“本体と証明分離”の形式。

^sec05-description-fidelity-05

#### 第6文
sentence_id: sec05-description-fidelity-06

> Accuracy.

日本語訳:
精度。

解説:
要点:
評価に用いる指標として Accuracy（正答率）を採用することを示している。

論文全体での役割:
記述忠実度の評価指標群の1つを示し、後続でどの基準で比較するかの基盤を与える。

具体例・直感:
全体の中でモデルがどれだけ正しく生成できたかを、全体比率として見る最も素朴な成功率指標。

^sec05-description-fidelity-06

#### 第7文
sentence_id: sec05-description-fidelity-07

> We compute accuracy metrics for categorical values, namely for instruments, chords and time signature.

日本語訳:
楽器、和音、拍子記号といったカテゴリ値に対して精度指標を計算する。

解説:
要点:
離散的な属性（楽器・和音・拍子）については、生成結果の正確さを評価するために精度系指標を用いる。

論文全体での役割:
Description Fidelity の評価設計を示し、比較対象となる出力属性を明確化する。

具体例・直感:
楽器名やコード名などを正解ラベルと突き合わせ、どれだけ一致したかでモデルの説明再現性を測る。

^sec05-description-fidelity-07

#### 第8文
sentence_id: sec05-description-fidelity-08

> Instruments and chord are multi-label features for which we compute the mean F1 score.

日本語訳:
楽器と和音は複数同時に該当する可能性のあるラベルであり、これらには平均F1スコアを計算する。

解説:
要点:
一時点で複数の楽器/和音が成立しうるため、単純な正解率ではなく、適合率と再現率を両立評価するF1をラベル平均で使う。

論文全体での役割:
Description Fidelity の中で、カテゴリ属性ごとの適切な評価指標を選択する根拠を示している。

具体例・直感:
例えば1小節に「ピアノ」と「ストリングス」が同時に使われる場合、予測が両方当たることが重要であり、F1がそのバランスをよく表す。

^sec05-description-fidelity-08

#### 第9文
sentence_id: sec05-description-fidelity-09

> As there is only one time signature per bar, we compute the standard accuracy score.

日本語訳:
各小節には1種類の拍子しか存在しないため、標準的な精度スコアを計算する。

解説:
要点:
拍子記号は1小節あたり1値しか持たない単一ラベル問題なので、正解率で評価する。

論文全体での役割:
Description Fidelity の測定対象別に指標を最適化している点を補足する。

具体例・直感:
拍子はその小節で答えが一意なので、最も多く一致するかをそのまま割合で見るのが自然。

^sec05-description-fidelity-09

#### 第10文
sentence_id: sec05-description-fidelity-10

> Published as a conference paper at ICLR 2023 Macro Overlapping Area.

日本語訳:
この研究はICLR 2023でカンファレンス論文として発表された。

解説:
要点:
先行研究/関連成果の公的な発表情報（学会・年）を明示している。

論文全体での役割:
本文全体の信頼性・参照可能性を示すメタ情報で、実験結果の文脈を補完する。

具体例・直感:
どこで公開された研究かが分かると、再現実験や関連論文追跡の入口が明確になる。

^sec05-description-fidelity-10

#### 第11文
sentence_id: sec05-description-fidelity-11

> Previous work has used the overlapping area (OA) metric to quantify similarity between two musical sequences for a given feature (Choi et al., 2020; Wu & Yang, 2021).

日本語訳:
これまでの研究では，ある音楽列の特定特徴に対して2つの音楽列間の類似性を定量化する指標として，重なり領域（OA: Overlapping Area）が用いられてきた（Choi ら，2020；Wu と Yang，2021）。

解説:
要点:
既存研究は、音楽系列の記述類似度を評価するためにOAを標準的な比較指標として採用している。

論文全体での役割:
Description Fidelity の評価指標の既存基準を示し，後で提案手法を比較するための出発点を作っている。

具体例・直感:
2つの分布（特徴の頻度分布）がどれだけ重なるかで「似ているか」を測るので，言い換えれば「同じ特徴がどれだけ同頻度で現れるか」を見る方法です。

^sec05-description-fidelity-11

#### 第12文
sentence_id: sec05-description-fidelity-12

> However, we find that the standard OA metric fails to take the order of the sequences into account, as feature histograms are computed over the entire sequence.

日本語訳:
しかし，標準的なOA指標は，特徴ヒストグラムが系列全体に対して計算されるため，系列の順序を考慮しないという問題があることを我々は確認した。

解説:
要点:
OAは時間方向の順序情報を捨てるため，並び替えた系列でも同じ値になり得るという欠点がある。

論文全体での役割:
この節の問題設定を提示し，提案するMOAの必要性を正当化する。

具体例・直感:
音楽では「音符の並び」が意味を持つのに，OAは袋詰め（bag-of-features）みたいに総体の分布だけを見るため，順番の違いを見逃します。

^sec05-description-fidelity-12

#### 第13文
sentence_id: sec05-description-fidelity-13

> For example, a sequence has maximal overlapping area with itself in reverse order, even though the resulting sequences will sound completely different.

日本語訳:
例えば，ある系列は逆順にした場合でも重なり領域が最大になるが，得られる音列は聴感上まったく異なって聞こえる。

解説:
要点:
順序を無視したOAでは，逆順など本質的に別物の列でも高類似と判定され得ることを具体例で示している。

論文全体での役割:
OAの欠点を定量的主張だけでなく音楽的観点で反例として明確化し，読者に問題を直感的に理解させる。

具体例・直感:
メロディを前から読んだものと後ろから読んだものが同じ音の割合でも，曲としてはまったく違うため，順序情報が必須だと示す例です。

^sec05-description-fidelity-13

#### 第14文
sentence_id: sec05-description-fidelity-14

> To alleviate this limitation, we propose the macro overlapping area (MOA), which partition-wise computes the overlap in the distributions of a given feature, taking sequential order into account.

日本語訳:
この制約を緩和するために，我々はマクロ重なり領域（MOA）を提案する。これは，ある特徴に対する分布の重なりを，連続する区間ごとに計算することで系列の順序を反映する。

解説:
要点:
順序を反映した新しい類似度指標としてMOAを導入し，OAの弱点を補う計算方法を示している。

論文全体での役割:
評価方法の改良提案として本節の中心的技術を提示し，後続の定量実験で用いる指標の定義へつなげる。

具体例・直感:
楽曲を時間方向にいくつかの区間に切り，対応する区間同士で分布の重なりを比べてから全体化するイメージです。順番が違うと対応区間の重なりが崩れるため，より妥当な違い検出が可能になります。

^sec05-description-fidelity-14

#### 第15文
sentence_id: sec05-description-fidelity-15

> We use the MOA metric to compute similarity in pitch, velocity and duration between ground truth and reconstruction.

日本語訳:
我々は MOA 指標を用いて、正解データ（ground truth）と再構成結果との間で、ピッチ・ベロシティ・持続時間の一致度を計算する。

解説:
要点:
MOA は音楽的特徴（高さ・音量・長さ）ごとの再構成精度をまとめて評価するための類似度指標である。

論文全体での役割:
この節で提示する記述忠実度評価の中核指標として、再生成結果が元データをどれだけ再現できたかを数量化する。

具体例・直感:
例えば、同じメロディだが音符の長さや強さが少しずれているだけでも MOA が下がるため、音の内容だけでなく演奏表現の一致も同時に見るイメージ。

^sec05-description-fidelity-15

#### 第16文
sentence_id: sec05-description-fidelity-16

> The exact definition of our MOA metric is given in Appendix D.

日本語訳:
MOA 指標の厳密な定義は付録 D に示す。

解説:
要点:
MOA の数式的定義は本文では省き、付録 D に委ねている。

論文全体での役割:
本文では直感的な説明に注力し、詳細定義は付録に整理することで、読みやすさと再現可能性を両立している。

具体例・直感:
「実装や厳密な式が必要な場合は付録参照」として、本文は評価方針の説明中心にしている。

^sec05-description-fidelity-16

#### 第17文
sentence_id: sec05-description-fidelity-17

> Normalized Root-Mean-Square Error.We compute the normalized RMSE (NRMSE) for bar-wise note density.

日本語訳:
正規化平方根平均二乗誤差（NRMSE）を用いる。小節単位のノート密度に対して正規化 RMSE（NRMSE）を計算する。

解説:
要点:
音符密度の一致度は、単純な RMSE ではなく正規化された RMSE で評価する。

論文全体での役割:
記述忠実度を別観点（密度分布）から補完する補助指標として、この節で導入される。

具体例・直感:
各小節のノート数や密度を比べ、どれだけ似ているかを誤差として測るが、全体のスケール差を除去して比較しやすくしている。

^sec05-description-fidelity-17

#### 第18文
sentence_id: sec05-description-fidelity-18

> This helps compare similarity accross different feature magnitudes.

日本語訳:
これは、異なる特徴量の大きさの違いをまたいで類似度を比較するのに役立つ。

解説:
要点:
NRMSE は尺度の異なる特徴間で公平に比較できるようにするために使われる。

論文全体での役割:
MOA など複数指標を併用する際の整合性を担保し、解釈可能な比較を可能にする。

具体例・直感:
音量は 0〜127 など大きなレンジ、密度は別のレンジでも、正規化すれば“どの特徴も同じ軸で比較できる”ようになる。

^sec05-description-fidelity-18

#### 第19文
sentence_id: sec05-description-fidelity-19

> Cosine Similarity.

日本語訳:
余弦類似度。

解説:
要点:
説明の類似度を測るための指標として余弦類似度を用いることを示している。

論文全体での役割:
この節の評価指標の導入として、生成音楽と参照との近さを数量化する基本尺度を提示する。

具体例・直感:
二つの特徴ベクトルの向きがどれだけ同じかを見る尺度で、同じ方向なら値が高く、0なら無関連、-1なら反対方向になる。

^sec05-description-fidelity-19

#### 第20文
sentence_id: sec05-description-fidelity-20

> We also evaluate chroma and grooving similarity as a way to quantify similarity in sound and rhythm as proposed by Wu & Yang (2021).

日本語訳:
また、Wu と Yang（2021）が提案した方法に従い、音色とリズムの類似性を定量化するために、クロマ類似度とグルーヴィング類似度も評価する。

解説:
要点:
音の高さ情報だけでなく、音色（色）とリズム感の類似も併せて測定する。

論文全体での役割:
説明忠実度の評価を拡張し、生成結果の音質的・リズム的類似性を網羅的に評価する基盤を作る。

具体例・直感:
メロディが似ていても、楽器音色やノリが違えば聴感は異なるため、色や躍動感の両面を別指標で比べる。

^sec05-description-fidelity-20

#### 第21文
sentence_id: sec05-description-fidelity-21

> We compute bar-wise cosine similarity for the chroma vectors (Fujishima, 1999) and grooving vectors (Dixon et al., 2004).

日本語訳:
クロマベクトル（Fujishima, 1999）とグルーヴィングベクトル（Dixon et al., 2004）について、小節単位の余弦類似度を計算する。

解説:
要点:
曲を小節ごとに分割した特徴ベクトル同士で余弦類似度を算出し、局所的な一致度を評価する。

論文全体での役割:
音色・リズム評価を実装する具体手順として、どの単位（小節）で何を比較するかを定義する。

具体例・直感:
各小節で「その小節の音の内容」と「拍の揺れ」を数値化してベクトル化し、生成譜と正解譜の角度を比較する。値が高いほど、同じ小節で似た音響・グルーヴを再現している。

^sec05-description-fidelity-21

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
