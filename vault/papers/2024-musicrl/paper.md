---
id: paper-2024-musicrl
title: MusicRL: Aligning Music Generation to Human Preferences
authors:
  - Geoffrey Cideron
  - Sertan Girgin
  - Mauro Verzetti
  - Damien Vincent
  - Matej Kastelic
  - Zalán Borsos
  - Brian McWilliams
  - Victor Ungureanu
  - Olivier Bachem
  - Olivier Pietquin
  - Matthieu Geist
  - Léonard Hussenot
  - Neil Zeghidour
  - Andrea Agostinelli
year: 2024
status: reading
tags:
  - paper
source_pdf: ./source.pdf
created: 2026-04-19
updated: 2026-04-19
url: https://arxiv.org/abs/2402.04229
---

# TL;DR

`MusicLM` を出発点に、`text adherence` と音質の reward による RL 微調整 (`MusicRL-R`) と、300,000 件の user preference から学習した reward による RLHF (`MusicRL-U`) を組み合わせ、最終的に `MusicRL-RU` が人手評価で最良になることを示した論文。

## なぜ読むのか

音楽生成で `musicality` を自動指標だけで捉えきれないとき、human feedback をどのように reward 化し、既存生成モデルの後段最適化に組み込むかを把握するために読む。

## 現在の理解

著者らは、text-to-music の良さを `text adherence`、音質、`musicality` に分けて考え、前二者の proxy reward だけでは最後の部分を十分説明できないと見ている。そこで、まず `MuLan` と quality reward で土台を整え、その後に大規模な pairwise preference から学んだ reward model で RLHF する二段構えを採っている。

ポイントは、user preference を quality や adherence の単なる合成ではなく、別の情報源として扱っていることにある。最終モデル `MusicRL-RU` が最良で、ablation でも人間の好みは text adherence と音質だけでは説明し切れないことが示される。

## 未解決論点

- [ ] user preference reward が text token を落としても大きく悪化しないのは、評価者が主に audio-side の musicality を見ているからか、それとも caption 自体の情報量が限定的だからか _(added: 2026-04-19)_

## 関連ファイル

- [[summary]]
- [[questions]]
- [[insights]]
- [[tasks]]
- [[papers/2024-musicrl/sections/00-abstract|Abstract]]
- [[papers/2024-musicrl/sections/01-introduction|Introduction]]
- [[papers/2024-musicrl/sections/02-related-work|Related Work]]
- [[papers/2024-musicrl/sections/03-method|Method]]
- [[papers/2024-musicrl/sections/04-experimental-setup|Experimental Setup]]
- [[papers/2024-musicrl/sections/05-results|Results]]
- [[papers/2024-musicrl/sections/06-understanding-human-feedback-through-the-lens-of-the-reward-model|Understanding Human Feedback Through the Lens of the Reward Model]]
- [[papers/2024-musicrl/sections/07-limitations-and-future-work|Limitations and Future Work]]
- [[papers/2024-musicrl/sections/08-conclusion|Conclusion]]

## 次にやること

- [ ] 03-method と 05-results を読み、user preference reward model が何を見ているかを整理する _(added: 2026-04-19)_
