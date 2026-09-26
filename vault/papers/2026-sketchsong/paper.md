---
id: paper-2026-sketchsong
title: SketchSong: Hierarchical Song Generation with Sketch Planning and Fine-Grained Multi-Track Modeling
authors:
  - Xiaoyue Duan
  - Nanxing Hu
  - Yutang Feng
  - Xudong Yan
  - Jiatao Chen
  - Jinchao Zhang
  - Jie Zhou
year: 2026
status: reading
tags:
  - paper
source_pdf: ./source.pdf
created: 2026-08-08
updated: 2026-08-13
url: https://arxiv.org/abs/2606.03169
---

# TL;DR

SketchSongは、5秒ごとの高水準な音楽表現を離散スケッチへ圧縮して全曲の展開を先に計画し、その計画に沿った混合音声をボーカル・ベース・ドラム・その他の4トラックへ詳細化することで、長期的な構成とアレンジの豊かさを分担して改善する階層型の全曲音声生成手法。

## なぜ読むのか

全曲音声生成において、曲全体のスケッチ計画と細粒度マルチトラックモデリングをどう組み合わせ、構成の一貫性とアレンジの豊かさを改善するかを理解するため

## 現在の理解

- SketchSongの中心は、時間方向とトラック方向を別の問題として扱う点にある。第一段のスケッチ計画が「曲がどう展開するか」を、第二段の4トラック化が「各パートをどう配置するか」を担当する。
- スケッチはMuQ-MuLan特徴を5秒窓で抽出し、RVQで離散化した低レート列である。細かな音そのものではなく、セクション、密度、エネルギー、スタイルなどの粗い推移を先に固定する設計と理解できる。
- 第二段はスケッチtokenを直接受け取らず、第一段の条件・混合音声位置に対応する隠れ状態を通じて、スケッチに基づく計画を間接的に受け継ぐ。
- 実験ではスケッチ単独が構成明瞭性と展開を、4トラック単独が楽器の豊かさを主に改善しており、著者の役割分担の仮説と整合する。ただし非ボーカル3トラックが同じaccompaniment codecを共有するため、生成器の改善が最終波形品質に十分反映されていない。

## 未解決論点

- [ ] 5秒ごとのMuQ-MuLanスケッチは、section・density・dynamic contourのどれをどの程度保持しているか _(added: 2026-08-08)_
- [ ] 第一段のsketch位置を捨てた隠れ状態conditioningでも、第二段へ計画情報が伝わることを直接測るablationはあるか _(added: 2026-08-08)_
- [ ] bass・drums・other専用codecと学習可能なmixerを用いた場合、multi-track単独のFAD悪化は解消するか _(added: 2026-08-08)_
- [ ] sketch差し替え制御はgenre類似度だけでなく、section境界やenergy contourも参照曲に追従するか _(added: 2026-08-08)_
- [ ] 100万曲コーパス、生成サンプル、評価prompt、モデルparameter数はどこまで公開されるか _(added: 2026-08-08)_
- [ ] sketchが保持する構造情報は何か _(added: 2026-08-08)_
- [ ] 専用multi-track codecでFADは改善するか _(added: 2026-08-08)_
- [ ] 制御性は多様な条件へ一般化するか _(added: 2026-08-08)_

## 関連ファイル

- [[summary]]
- [[questions]]
- [[insights]]
- [[tasks]]
- [[papers/2026-sketchsong/sections/00-abstract|Abstract]]
- [[papers/2026-sketchsong/sections/01-introduction|Introduction]]
- [[papers/2026-sketchsong/sections/02-related-work|Related Work]]
- [[papers/2026-sketchsong/sections/03-method|Method]]
- [[papers/2026-sketchsong/sections/04-experiments|Experiments]]
- [[papers/2026-sketchsong/sections/05-conclusion|Conclusion]]

## 次にやること

- [ ] Figure 2の系列順とhidden-state conditioningをMethodノート上で追う _(added: 2026-08-08)_
- [ ] Table 1・2をsketch効果／multi-track効果／Fullの3列で比較する _(added: 2026-08-08)_
- [ ] 2026-anchored-cyclic-generationおよび2024-whole-song-hierarchical-generationと比較する _(added: 2026-08-08)_
- [ ] 公開code・demo・supplementary materialの有無を確認する _(added: 2026-08-08)_
- [ ] Figure 2のデータフロー _(added: 2026-08-08)_
- [ ] Table 1・2のablation _(added: 2026-08-08)_
- [ ] Hi-ACGとの比較 _(added: 2026-08-08)_
