---
id: paper-2024-whole-song-hierarchical-generation
title: Whole-Song Hierarchical Generation
authors:
  - Unknown
year: 2024
status: reading
tags:
  - paper
source_pdf: ./source.pdf
created: 2026-04-15
updated: 2026-04-17
url: https://arxiv.org/abs/2405.09901
---

# TL;DR

ここに一言要約を書く。

## なぜ読むのか

ここに読む目的を書く。

## 現在の理解

ここに現時点での理解を書く。

## 未解決論点

- [ ] 各階層の具体的な記号表現は何か _(added: 2026-04-15)_
- [ ] 各 diffusion stage の入出力と条件付けはどう設計されているか _(added: 2026-04-15)_
- [ ] ベースライン比較と評価指標は何か _(added: 2026-04-15)_
- [ ] compositional hierarchy を論文中でどう具体化しているか _(added: 2026-04-15)_
- [ ] high-level language と low-level language の境界はどう定義されるか _(added: 2026-04-15)_
- [ ] pre-trained external representations は具体的に何を指すのか _(added: 2026-04-15)_
- [ ] low-level diffusion model に追加される autoregressive control はどう実装されているか _(added: 2026-04-15)_
- [ ] symbolic languages を multi-channel image として表現する理由は何か _(added: 2026-04-15)_
- [ ] 階層言語を manual annotation なしで自動抽出する手順は何か _(added: 2026-04-15)_
- [ ] この論文の 4 層階層は Schenkerian analysis の background middle ground foreground とどう対応づけられるか _(added: 2026-04-15)_
- [ ] implicit modeling と explicit modeling の役割分担は実装上どこで分かれるか _(added: 2026-04-15)_

## 関連ファイル

- [[summary]]
- [[papers/2024-whole-song-hierarchical-generation/sections/00-abstract|Abstract]]
- [[papers/2024-whole-song-hierarchical-generation/sections/01-introduction|Introduction]]
- [[papers/2024-whole-song-hierarchical-generation/sections/02-related-work|Related Work]]
- [[papers/2024-whole-song-hierarchical-generation/sections/03-methodology|Methodology]]
- [[papers/2024-whole-song-hierarchical-generation/sections/04-analysis|Analysis of Structural Music Generation]]
- [[papers/2024-whole-song-hierarchical-generation/sections/05-experiments|Experiments]]
- [[papers/2024-whole-song-hierarchical-generation/sections/06-conclusion|Conclusion]]
- [[questions]]
- [[insights]]
- [[tasks]]

## 次にやること

- [ ] 階層言語の詳細 _(added: 2026-04-15)_
- [ ] 学習設定とサンプリング手順 _(added: 2026-04-15)_
- [ ] 実験結果とアブレーション _(added: 2026-04-15)_
- [ ] 制御可能性の具体例 _(added: 2026-04-15)_
- [ ] Introduction と method section を読み進める _(added: 2026-04-15)_
- [ ] 4 層の hierarchical language と各生成スコープ 256 32 8 8 小節を図に整理する _(added: 2026-04-15)_
- [ ] Method を読む前に Schenkerian analysis background middle ground foreground と論文の 4 層を対応表で整理する _(added: 2026-04-15)_
