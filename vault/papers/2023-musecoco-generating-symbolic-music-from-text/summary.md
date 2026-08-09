---
paper_id: paper-2023-musecoco-generating-symbolic-music-from-text
title: MuseCoco: Generating symbolic music from text
created: 2026-04-18
updated: 2026-04-18
---

# 論文要約

## 何の問題を扱っているか

- テキストから音楽を生成する研究は直感的な入力を提供できる一方、音声生成は後編集が難しく、既存の symbolic text-to-music も自然な入力文や多面的な制御に弱い。
- 特に `paired text-music data` が少ないため、自然言語入力と高い制御性を両立する symbolic music generation は難しい。
- この論文は、自然言語から編集可能な symbolic music を高精度に生成しつつ、テンポ・キー・感情・楽器など複数属性を明示的に制御する問題を扱っている。

## 何が新規性か

- テキストから直接音楽を出すのではなく、`text-to-attribute` と `attribute-to-music` に分ける二段階設計を採用している。
- 音楽属性を中間表現にすることで、自然言語の扱いやすさと属性レベルの明示的制御を両立している。
- `attribute-to-music` は symbolic music から属性を抽出して自己教師あり学習し、`text-to-attribute` はテンプレートと ChatGPT を使った合成データで学習するため、paired text-music data への依存を大きく下げている。
- 属性条件の与え方として prefix token を採用し、未指定属性を `NA` で扱えるようにして、部分条件でも生成しやすくしている。

## 方法の骨子

- 第 1 段階では、BERT-large に複数の classification head を付けて、入力文から `instrument`、`genre`、`emotion`、`tempo`、`key` などの属性値を予測する。
- 第 2 段階では、予測または手入力した属性値を prefix token として音楽トークン列の先頭に付け、Linear Transformer により symbolic music を生成する。
- 学習時には一部属性をランダムに `NA` へ置き換え、全属性入力だけでなく一部属性のみ指定する実運用にも適応させている。
- text-to-attribute 用データは、属性テンプレート作成、属性組み合わせのバランスサンプリング、テンプレート連結、ChatGPT による自然文への整形、値の埋め込み、という流れで構成している。

## 実験・結果の要点

- 複数の MIDI データセットから 16-bar clip を抽出して学習し、`ASA` と音楽経験者による `musicality`、`controllability`、`overall` の主観評価で性能を測定している。
- 主比較では MuseCoco が `musicality 4.06`、`controllability 4.15`、`overall 4.13`、`ASA 77.59%` を示し、GPT-4 や BART-base を上回っている。
- `text-to-attribute` 段階は各属性で 99% 超の精度を示し、複数 classification head と ChatGPT による text refinement が有効だった。
- `attribute-to-music` 段階は平均属性制御精度 `80.42%` を達成し、Prefix Control は Embedding や Conditional LayerNorm より良かった。
- モデルを `203M` から `1.2B` へ拡張すると、objective attribute control accuracy は `83.63%` から `87.15%` に向上した。

## 制約や限界

- 現状の主対象は 16-bar 程度の短い symbolic music であり、長系列モデリングやフルソング生成は十分に扱っていない。
- 属性集合は tempo、key、genre、emotion などの一部に限られており、より豊かな音楽表現を支えるには属性の拡張が必要である。
- 追加テキストによる対話的な再生成や段階的な編集支援は今後の課題として残っている。
- 著作権や所有権といった生成 AI 全般に関わる論点も未解決である。

## 自分なりの理解

- MuseCoco の本質は、「自然言語そのものを直接音楽へ写す」のではなく、「自然言語を音楽属性へ分解してから生成する」点にある。
- この設計によって、少ない paired text-music data でも大規模な symbolic music コーパスを活用でき、制御性も上げやすくなっている。
- 後続研究の MuseBarControl は、この MuseCoco の `attribute-to-music` 基盤を引き継ぎつつ、global attribute control を bar-level control へ細粒化した研究として理解できる。
- したがって MuseCoco は、symbolic music generation における「text と controllable generation をつなぐ基盤モデル」として読むのが自然である。
