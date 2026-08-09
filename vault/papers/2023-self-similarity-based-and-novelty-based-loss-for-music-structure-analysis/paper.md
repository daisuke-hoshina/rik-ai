---
id: paper-2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis
title: Self-Similarity-Based and Novelty-based Loss for Music Structure Analysis
authors:
  - Geoffroy Peeters
year: 2023
status: reading
tags:
  - paper
source_pdf: ./source.pdf
created: 2026-04-19
updated: 2026-04-19
---

# TL;DR

自己類似行列 `SSM` と novelty score をそのまま教師信号にし、特徴量と境界検出 kernel を同時学習することで、音楽構造解析の境界検出をより task-aligned に学習しようとする論文。

## なぜ読むのか

- 古典的な MIR の `SSM -> novelty` pipeline を、どこまで end-to-end に学習可能な目的関数へ落とし込めるか確認するため。
- Self-Attention を使った `relative-to-a-track` な特徴学習が、構造解析のような曲依存タスクでどう効くかを押さえるため。

## 現在の理解

この論文は、音楽構造解析のうち特に boundary detection に焦点を当て、`(1) 推定 SSM が ground-truth SSM を再現するように embedding を学習する` 段階と、`(2) その推定 SSM から novelty score を出す kernel を学習する` 段階を一つのモデルの中で同時最適化している。結果として、RWC-Pop-AIST では既存法と同等、SA-Pop や SA-IA の一部設定では上回る一方、SA-Two では劣る。弱点は 0.5 秒 hop に由来する時間分解能で、HR0.5F が伸びにくい。

## 未解決論点

- [ ] `\alpha=0.5` の joint optimization が効く本質は、SSM 側の表現学習と novelty 側の境界検出のどちらに強くあるのか。
- [ ] verse A / verse B のような「近いが同一ではない」ラベルを binary SSM で潰してしまう近似は、どれくらい性能上のボトルネックなのか。
- [ ] finer temporal resolution にすると性能は伸びそうだが、`T^2` スケールの SSM 計算量をどう抑えるべきか。

## 関連ファイル

- [[summary]]
- [[questions]]
- [[insights]]
- [[tasks]]
- [[papers/2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis/sections/00-abstract|Abstract]]
- [[papers/2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis/sections/01-introduction|Introduction]]
- [[papers/2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis/sections/02-proposal|Proposal]]
- [[papers/2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis/sections/03-evaluation|Evaluation]]
- [[papers/2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis/sections/04-conclusion|Conclusion]]
- [[papers/2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis/sections/05-references|References]]

## 次にやること

- [ ] `Proposal` section を式込みで詳しく読み、`SSM-loss` と `novelty-loss` の役割分担を明確化する。
- [ ] 著者公開コードを確認し、kernel 初期化と ground-truth 生成の詳細を note に戻す。
- [ ] McCallum 2019 / Wang 2021 / Buisson 2022 / Salamon 2021 との比較メモを作る。
