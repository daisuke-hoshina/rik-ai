---
paper_id: paper-2024-direct-preference-optimization-with-an-offset
section_id: related-work
section_order: 8
title: Related Work
status: complete
coverage_status: complete
source_sentence_count: 19
created: 2026-04-19
updated: 2026-04-19
---

# Related Work

**8 Related Work** は短いですが、この論文が
* 何と比べて新しいのか
* どの系譜の上にあるのか
* DPO のどの弱点を狙っているのか
を整理する大事な節です。
この節の構成は、
1. **RLHF の代替としての contrastive / ranking 系**
2. **DPO とその派生**
3. **その中での ODPO の位置づけ**
という流れです。

## 精読

### 8.1 関連研究の全体像

#### 第1文
sentence_id: sec08-01
> **“In this section, we review alternative methods to RLHF for aligning language models to human preferences.”**

**和訳**
この節では、言語モデルを人間の好みに合わせるための、RLHF の代替手法を概観する。

**解説**
この一文は、この節の目的そのものです。著者はここで、「ODPO は何もないところから突然出てきた方法ではなく、**RLHF をもっと簡単に、あるいは別の形で実現しようとする流れ**の中にある」と位置づけています。

ここで大事なのは、“RLHF の代替” と言っても、目標は同じだということです。つつまり、どの方法も基本的には **「人間が好む出力を出すようにモデルを変えたい」** という同じ問題に取り組んでいます。違うのは、そのために reward model を作るか、RL を使うか、pairwise ranking をどう扱うか、margin を使うかといった実装・定式化の部分です。

^sec08-01


### Sequence-Level Contrastive Methods

#### 第2-7文
sentence_id: sec08-02
> **“Sequence-Level Contrastive Methods.”**

sentence_id: sec08-03
> **“The intuition that is shared by these methods is simple: they encourage the language model $\pi_\theta$ to assign more probability mass to the preferred response compared to the dispreferred response(s).”**

sentence_id: sec08-04
> **“Zhao et al. (SLIC; 2023) employ a rank calibration loss that requires $\log \pi_\theta(y_w \mid x)$ to be greater than $\log \pi_\theta(y_l \mid x)$, by an offset $\delta$.”**

sentence_id: sec08-05
> **“Importantly, in their formulation $\delta$ is a hyperparameter and does not depend on the responses $y_w, y_l$.”**

sentence_id: sec08-06
> **“Similarly, Yuan et al. (RRHF; 2023) uses a ranking loss without the offset.”**

sentence_id: sec08-07
> **“While intuitive, the objective that contrastive losses are optimizing for, and its connection to the RLHF objective (maximizing the expected reward) is unclear.”**

**和訳**
Sequence-Level Contrastive Methods。これらの手法に共通する直感は単純である。すなわち、言語モデル $\pi_\theta$ が、好まれない応答よりも好まれる応答に、より多くの確率質量を割り当てるように促すことである。Zhao らの SLIC (2023) は、$\log \pi_\theta(y_w \mid x)$ が $\log \pi_\theta(y_l \mid x)$ より、ある offset $\delta$ だけ大きいことを要求する rank calibration loss を用いる。重要なのは、彼らの定式化では $\delta$ はハイパーパラメータであり、応答 $y_w, y_l$ には依存しないことである。同様に、Yuan らの RRHF (2023) は、offset を持たない ranking loss を用いる。これらの contrastive loss は直感的ではあるが、それらが最適化している目的が何なのか、また RLHF の目的（期待報酬最大化）とどうつながるのかは明確ではない。

**解説**
ここで著者はまず、DPO より少し広い family として **contrastive / ranking 系** の手法をまとめています。“sequence-level” というのは、トークン単位ではなく **応答全体（sequence 全体）** を比較対象にしている、という意味です。直感はとても分かりやすくて、 winner の文全体の確率を上げ、 loser の文全体の確率を下げる、つまり「このペアでは A より B が良いのだから、モデルも B を出しやすくしろ」という発想です。

中でも SLIC は winner が loser より「固定値 $\delta$ だけ差をつけて上であれ」という発想です。ODPO にかなり近いですが、**SLIC と ODPO の本質的な違い** はここにあります。SLIC の margin $\delta$ は **固定値** であり、ペアの強さは見ません。ODPO はペアの強さに応じて適応的に変化します（pair-specific margin）。また RRHF は SLIC よりさらにシンプルで固定 margin すらない順序だけの ranking loss です。

著者的には、これらは intuitive であるものの、**RLHF の本来の目的である expected reward maximization** とどのような関係にあるのかがはっきりしない、という部分を弱点・批判点としています。

^sec08-02
^sec08-03
^sec08-04
^sec08-05
^sec08-06
^sec08-07


### DPO and Variants

#### 第8-16文
sentence_id: sec08-08
> **“DPO and Variants.”**

sentence_id: sec08-09
> **“DPO proposes an alternative method to optimize the regularized expected rewards without using RL algorithms.”**

sentence_id: sec08-10
> **“Importantly, DPO shares the objective with conventional methods for RLHF (Stiennon et al., 2020), but the optimization is done without training a separate reward model nor using RL algorithms.”**

sentence_id: sec08-11
> **“Since the introduction of DPO, several follow-up studies attempted to improve DPO along different dimensions.”**

sentence_id: sec08-12
> **“To prevent DPO from overfitting to the preference dataset, Azar et al. (2023) introduce Identity Preference Optimization (IPO).”**

sentence_id: sec08-13
> **“IPO replaces the unbounded function of preference probabilities in DPO loss formulation with the bounded identity function.”**

sentence_id: sec08-14
> **“Ethayarajh et al. (2023) propose a method called Kahneman-Tversky Optimisation (KTO) that dispenses the need for paired preference data altogether.”**

sentence_id: sec08-15
> **“KTO’s loss function relies on unpaired examples that are labeled either as ‘good’ or ‘bad’.”**

sentence_id: sec08-16
> **“Zhou et al. (2024) suggest another variant of DPO specifically for multi-objective alignment.”**

**和訳**
DPO とその派生。DPO は、RL アルゴリズムを使わずに、正則化付き expected reward を最適化する代替法を提案する。重要なのは、DPO は従来の RLHF 手法と目的自体は共有しているが、その最適化は別個の reward model を学習したり RL アルゴリズムを使ったりせずに行われる、ということである。DPO の登場以来、いくつかの follow-up 研究が、異なる観点から DPO の改良を試みている。DPO が preference dataset に overfit するのを防ぐために、Azar ら (2023) は Identity Preference Optimization (IPO) を導入した。IPO は、DPO loss における preference probabilities の unbounded な関数を、bounded な identity function に置き換える。Ethayarajh ら (2023) は、paired preference data 自体を不要にする Kahneman-Tversky Optimisation (KTO) という手法を提案している。KTO の loss function は、‘good’ または ‘bad’ とラベル付けされた unpaired examples に依存する。Zhou ら (2024) は、multi-objective alignment に特化した別の DPO variant を提案している。

**解説**
ここで著者は、contrastive methods から DPO 系に話を移します。DPO は RL を使わずとも、**目的関数レベルでは RLHF と同じ方向を向いている（正則化付き expected reward の最適化）**、というのが売りです。つまり contrastive methods は intuitive だが RLHF objective との関係が曖昧、DPO は関係が明確という整理です。そして ODPO は、この DPO の路線を継承した上で拡張する方法だ、という位置づけになります。

DPO の派生として 3 つの代表例が挙げられています。
* **IPO**: DPO が pairwise preference データに引っ張られすぎるという **overfitting** に対処する（loss の形を操作する）。
* **KTO**: ペアデータ自体の用意が大変であるため、単に「good」「bad」といった **unpaired examples** で学習できるようにする。
* **Zhou et al.**: 多目的（helpfulness / harmlessness / honesty 等）のアラインメントに特化。

これらの関連研究を見ることで、ODPO が目指す「ペアの選好の強さを考慮する」という方向性が過去にまだ取り組まれていなかったユニークな部分であることがわかります。

^sec08-08
^sec08-09
^sec08-10
^sec08-11
^sec08-12
^sec08-13
^sec08-14
^sec08-15
^sec08-16


### Our Approach

#### 第17-19文
sentence_id: sec08-17
> **“Our Approach.”**

sentence_id: sec08-18
> **“ODPO attempts to solve another shortcoming of DPO, which is to treat every preference pair equally and not take into account the extent to which the two responses differ from each other.”**

sentence_id: sec08-19
> **“ODPO’s loss requires the estimated reward for the preferred response to be larger than the dispreferred response by an offset that depends on the difference between the quality of the responses.”**

**和訳**
我々のアプローチ。ODPO は、DPO の別の短所を解決しようとする。それは、DPO がすべての preference pair を等しく扱い、2 つの応答がどの程度異なっているかを考慮していない、という短所である。ODPO の loss は、preferred response の estimated reward が dispreferred response より大きいことを要求するが、その差は、両応答の品質差に依存する offset を持つ。

**解説**
これが related work 節における ODPO の核心的な位置づけです。著者はここで、ODPO の貢献をはっきり言っています。ODPO が狙うのは「overfitting 対策」でも、「paired data 不要化」でも、「multi-objective 化」でもなく、**「ペアごとの強さの違いを使うこと」** です。具体的には、
* **DPO**: winner が loser より上ならよい
* **ODPO**: winner が loser より **品質差に依存する offset** だけ上でなければならない
という違いになります。

^sec08-17
^sec08-18
^sec08-19


## 8節全体のまとめ

この Related Work は短いですが、論文の立ち位置をかなり明確にしています。
まず contrastive/ranking 系の手法として SLiC と RRHF を挙げ、winner を loser より上げるという直感は共有しているが、RLHF の expected reward objective との理論的なつながりは明確でないと整理します。次に DPO とその派生として IPO、KTO、multi-objective DPO を挙げ、DPO は RLHF と同じ目的を RL なしで最適化する点が重要だと強調します。最後に ODPO は、その DPO の別の弱点、すなわち **すべての preference pair を同等に扱うこと** を問題にし、**品質差に依存する offset** を導入する方法として位置づけられています。

## この節で押さえるべき比較表現

かなり要約すると、著者の頭の中では次のような整理です。
* **RRHF**: 順序だけ、offset なし
* **SLiC**: 固定 offset あり
* **DPO**: RLHF objective に grounded な pairwise optimization
* **IPO/KTO/多目的 DPO**: DPO の別方向の拡張
* **ODPO**: DPO に **pair-specific offset** を入れた拡張

次は最後の **9 Conclusion** に進むと、著者が最終的に何を claim しているかと、limitations をどう自覚しているかがきれいに見えます。
