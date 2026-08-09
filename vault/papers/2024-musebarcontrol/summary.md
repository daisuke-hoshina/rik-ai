---
paper_id: paper-2024-musebarcontrol
title: MuseBarControl: Enhancing Fine-Grained Control in Symbolic Music Generation through Pre-Training and Counterfactual Loss
created: 2026-04-18
updated: 2026-04-18
---

# 論文要約

## 何の問題を扱っているか

- 既存の symbolic music generation model は、曲全体のテンポやスタイルのような `global control` はできても、各小節レベルの細粒度制御は弱い。
- 特に、既存の foundation model に bar-level control prompt を後付けしても、素朴な fine-tuning だけでは prompt が十分に使われず、生成結果が条件に従わない。
- この論文は、その問題を `pretrained symbolic music model への後付け細粒度制御` という観点から扱っている。

## 何が新規性か

- MuseCoco を土台に、`global + bar-level attribute prompt` を入力できる形へ拡張したうえで、bar-level controllability を改善する学習設計を提案している。
- 新規性の中心は 2 つで、`PA (Pre-Adaptation via an Auxiliary Task)` により prompt-music alignment を学ばせ、`CF (Counterfactual Loss)` により prompt を無視する shortcut を防ぐ点である。
- 著者の位置づけとしては、既存 foundation model に基づく fine-grained bar-level control を本格的に扱った最初期の研究である。

## 方法の骨子

- 入力を `global attribute tokens + 各 bar の attribute tokens + [SEP] + music tokens` に拡張し、bar-level chord などの局所属性を prefix として与える。
- まず素朴な baseline として、bar-level prompt 条件付きで通常の teacher-forcing を行う `BFT (Bar-level Fine-Tuning)` を定義する。
- その上で `PA` では、prompt を一部壊した `(X')` を作り、各 bar の prompt 側 hidden state から `match / unmatch` を二値分類させる。
- `CF` では、ある bar の prompt を counterfactual に変更したとき、その bar の token の NLL が十分に悪化するよう margin loss を課す。
- 推論時には、小節ごとに最大 `K` 回サンプリングし、条件に合う bar を採用する `bar-by-bar retry decoding` を使う。

## 実験・結果の要点

- 実験は POP909 の `16-bar clip` を使った `bar-level chord control` の case study で行われる。
- 主結果は、単純な `BFT` の chord accuracy `65.27%` に対し、`MuseBarControl` が `78.33%` を達成し、`13.06` ポイント改善したことである。
- ablation では、`PA` 単独で `72.22%`、`CF` 単独で `71.15%` となり、両者を併用したときが最良だった。
- subjective musicality は `MuseCoco 40.63%`、`MuseBarControl 43.75%` で、大きな品質低下は見られないという主張である。
- 推論時の `K` を増やすと controllability はさらに改善するが、計算コストは増える。

## 制約や限界

- 著者自身が明示している limitation は、`attribute-to-music` であり自然言語 UI ではないこと、そして chord 以外の多様な control signal をまだ扱っていないことである。
- 実質的には、実験が `16-bar clip の chord control` に限られていること、推論時の `K-sampling` に性能が依存していること、類似和音の誤りや `broken chord` 偏重のような style bias が残ることも課題である。
- したがって、bar-level control を完全に解いた論文というより、`local bar-level control が可能であることを示した intervention paper` と見るのが妥当である。

## 自分なりの理解

- この論文の本質は chord そのものではなく、`新しい細粒度 prompt を foundation model にどう使わせるか` という学習 recipe にある。
- 自分の研究との関係でいちばん重要なのは、`prompt-side supervision` と `counterfactual pressure` の発想であり、これは prefix-only conditioning の弱さを考えるうえで非常に示唆的である。
- ただし MuseBarControl は `local / short-horizon bar-level control` の研究であり、自分が扱っている `long-horizon full-schedule transmission` とは同一ではない。
- 次に借りるべきなのは PA / CF の表面的な移植ではなく、`late musical content` に向けた prompt-side supervision と counterfactual objective への再設計だと理解している。
