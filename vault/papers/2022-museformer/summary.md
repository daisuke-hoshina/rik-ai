---
paper_id: paper-2022-museformer
title: Museformer: Transformer with Fine- and Coarse-Grained Attention for Music Generation
created: 2026-04-18
updated: 2026-04-18
---

# 論文要約

## 何の問題を扱っているか

- symbolic music generation において、長い音楽系列を効率よく扱いつつ、反復や再現のような音楽構造も保って生成する問題を扱っている。

## 何が新規性か

- structure-related bars には fine-grained attention、それ以外の bars には summary token を介した coarse-grained attention を使う FC-Attention を提案している。
- さらに、どの bars を structure-related とみなすかを、bar-pair similarity statistics から決めている点が新しい。

## 方法の骨子

- 各 bar の後ろに summary token を挿入し、まず各 bar を要約する summarization step を行う。
- その後、各 token は structure-related bars の生トークン、current bar 内の過去トークン、その他の bars の summary token を参照して文脈表現を更新する。

## 実験・結果の要点

- LMD 上で Museformer は PPL、SE、人間評価のすべてで比較モデルを上回り、とくに long-term structure で大きな差を示した。
- complexity analysis では、full attention 対応版より 3 倍以上長い系列を扱えることを示している。

## 制約や限界

- Museformer は structure-friendly ではあるが manual control を受けないため、期待どおりの構造を毎回保証する controllable model ではない。
- musicality や creativity は依然として人間の音楽に遠い。

## 自分なりの理解

- Museformer の本質は「構造条件を与えること」ではなく、「generation 中にどの過去 content に再アクセスしやすくするかを設計すること」にある。
- 自分の prefix-only SEC conditioning の結果と合わせて見ると、次の一歩は objective を少し変えることより、schedule や schedule-relevant past content への re-access path を architecture に持たせることだと理解できる。
