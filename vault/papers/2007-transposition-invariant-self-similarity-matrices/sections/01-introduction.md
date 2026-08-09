---
paper_id: paper-2007-transposition-invariant-self-similarity-matrices
section_id: introduction
section_order: 1
title: Introduction
status: draft
coverage_status: source_manual_rewrite
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Introduction

## 精読

Introduction では、まず通常の self-similarity matrix が何を見せてくれるかを確認し、そのうえで「移調された反復は見えにくい」という弱点を具体例付きで説明しています。つまり、この節の役割は新手法そのものを定義することではなく、**なぜ transposition-invariant な比較が必要なのか** を読者に納得させることです。

著者は導入例として、Beethoven のピアノソナタ Op. 31 No. 2 “Tempest” 第1楽章を取り上げます。曲全体の大まかな形式は $A_1A_2BA_3C$ で、$A_1$ が提示部、$A_2$ がその反復、$B$ が展開部、$A_3$ が再現部、$C$ がコーダに対応します。ここで重要なのは、$A_1$ と $A_2$ はほぼ同じ内容なので通常の self-similarity matrix でも対応が見えやすい一方、$A_3$ は意味的には $A_1$ に対応していても、構造やキーが部分的に変わっているため、単純比較では捉えにくいという点です。

さらに著者は、$A_1 = R_1S_1T_1U_1$、$A_2 = R_2S_2T_2U_2$、$A_3 = R_3X_3S_3T'_3U_3$ のように部分構造を分けて説明します。特に $U_3$ は $U_1$ の移調版として現れるので、人間の音楽的理解では「同じ second theme の再現」と読めますが、通常の self-similarity matrix ではその対応が弱く出ます。ここで著者が言いたいのは、**音楽的には同じ役割を持つ区間でも、キーがずれると通常の特徴比較では別物に見えやすい** ということです。

Introduction の後半では、Figure 1(a) の通常の self-similarity matrix が $A_1$ と $A_2$ のような明示的な反復や、いくつかの $R$・$S$ パートの対応は見せてくれる一方、移調を伴う反復まではうまく表現できないことを指摘します。つまり、従来の SSM は「同じキーでの繰り返し」には強いが、「移調された再現」には弱いという整理です。

最後に著者は、この問題を解決するために Section 2 で transposition-invariant self-similarity matrix を導入し、Section 3 でそれを audio structure analysis に使う流れを予告します。したがってこの節は、単なる背景説明ではなく、**論文全体の問題設定、失敗例、そして次節で出てくる解法の必要性をまとめて提示する導入部** になっています。

## 全体の流れ

- 通常の self-similarity matrix が見せてくれる反復構造と、その限界を Beethoven の具体例で説明している。
- 重要な問題意識は、「意味的には同じ区間でも、移調されると通常の比較では対応が見えにくい」という点にある。
- Section 2 で新しい行列を定義し、Section 3 で structure analysis に使う、という論文全体の見取り図を与える節でもある。
