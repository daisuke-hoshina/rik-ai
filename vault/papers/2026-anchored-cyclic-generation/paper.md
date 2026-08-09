---
id: paper-2026-anchored-cyclic-generation
title: Anchored Cyclic Generation: A Novel Paradigm for Long-Sequence Symbolic Music Generation
authors:
  - Boyu Cao
  - Lekai Qian
  - Dehan Li
  - Haoyu Gu
  - Mingda Xu
  - Qi Liu
year: 2026
status: reading
tags:
  - paper
source_pdf: ./source.pdf
created: 2026-08-04
updated: 2026-08-06
url: https://aclanthology.org/2026.findings-acl.1574/
---

# TL;DR

Hi-ACGは、生成済みブロックを再埋め込みした「アンカー特徴」で次の生成を導くACGと、全体スケッチから局所詳細へ進む2段階生成を組み合わせ、長いピアノ曲での誤差蓄積と構造崩れを抑える手法。

## なぜ読むのか

長系列の記号音楽生成における自己回帰誤差の蓄積を、ACG と Hi-ACG がどのように抑え、全体構造と局所的な音楽性を両立するかを理解するため

## 現在の理解

- ACGの本質は、過去を長いtoken列のまま参照することではなく、各ブロックを「意味予測→局所token復元→実生成内容の再埋め込み」という閉ループにして、次の予測を短い意味系列上で行う点にある。
- Hi-ACGはこの閉ループをさらに階層化し、全曲の時間軸と粗い構造をSketch Loopで先に固定してから、Refinement Loopに局所表現を担当させる。
- したがってMuseformerのような過去構造へのattention設計とは異なり、Hi-ACGは生成単位と生成順序そのものを分解する方法と理解できる。
- 一方、自己生成したブロックを「confirmed content」として固定するため、誤りを訂正するというより、局所的なドリフトを抑えて一貫した方向へ進ませる設計である。誤ったアンカーを固定する場合の頑健性は重要な未解決点。

## 未解決論点

- [ ] 誤った生成ブロックをconfirmed anchorとして固定しても誤差が再増幅しない条件は何か _(added: 2026-08-04)_
- [ ] 大域構造の改善を自己類似行列・反復構造・section boundaryで直接測っても優位性は維持されるか _(added: 2026-08-04)_
- [ ] MuseScoreとPOP909のsplit・評価サンプル数・baselineのparameter countと推論コストはどう揃えたか _(added: 2026-08-04)_

## 関連ファイル

- [[summary]]
- [[questions]]
- [[insights]]
- [[tasks]]
- [[papers/2026-anchored-cyclic-generation/sections/00-abstract|Abstract]]
- [[papers/2026-anchored-cyclic-generation/sections/01-introduction|Introduction]]
- [[papers/2026-anchored-cyclic-generation/sections/02-related-work|Related Work]]
- [[papers/2026-anchored-cyclic-generation/sections/03-method|Method]]
- [[papers/2026-anchored-cyclic-generation/sections/04-experiment|Experiment]]
- [[papers/2026-anchored-cyclic-generation/sections/05-conclusion|Conclusion]]

## 次にやること

- [ ] Figure 2とFigure 4を追いながらACGとHi-ACGのデータフローを再確認する _(added: 2026-08-04)_
- [ ] Appendix BとCの安定化直観・計算量証明を精査する _(added: 2026-08-04)_
- [ ] 客観指標が長期構造をどこまで測るかを既存のSSM系評価と比較する _(added: 2026-08-04)_
