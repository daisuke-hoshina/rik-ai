---
paper_id: paper-2023-figaro-generating-symbolic-music-with-fine-grained-artistic-control
title: FIGARO: Generating symbolic music with fine-grained artistic control
created: 2026-04-18
updated: 2026-04-18
---

# 論文要約

## 何の問題を扱っているか

- 既存の symbolic music generation は生成品質こそ向上しているが、ユーザが期待どおりに出力を細かく操ることはまだ難しい。
- とくに、曲の途中で条件を変えながら制御する `fine-grained control` は、global conditioning より難しく、既存法は single-track や限定的な条件付けに留まりやすい。
- この論文は、`human-interpretable な条件で multi-track symbolic music を細かく制御しつつ、生成品質も落とさない` という問題を扱っている。

## 何が新規性か

- 楽曲から自動抽出した高位特徴列 `description` を条件に元の曲を再構成する、自己教師ありの `description-to-sequence learning` を提案している。
- 条件表現を 2 系統に分け、`expert description` で人が理解できる制御軸を与え、`learned description` で VQ-VAE 由来の高忠実度情報を補う設計が新しい。
- REMI を拡張した `REMI+` により、multi-track と multi-time-signature の symbolic music を扱えるようにしている。
- 要するに、`解釈可能な制御性` と `black-box な高忠実度表現` を併用して両立を狙った点が、この論文の中心的な新規性である。

## 方法の骨子

- 各楽曲を bar-wise に分割し、小節ごとに `time signature`, `chords`, `instruments`, `note density`, `mean pitch`, `mean velocity`, `mean duration` を抽出して expert description を作る。
- 別途、bar-level VQ-VAE を学習し、16 個の離散 latent codes を learned description として得る。
- 条件付き生成モデル本体は Transformer auto-encoder で、expert / learned / その両方を入力として REMI+ 形式の曲系列を再構成する。
- hybrid 版 FIGARO では、expert と learned の token embedding を加算して encoder に入れ、制御性と忠実度を両取りする。

## 実験・結果の要点

- LakhMIDI 上の style transfer では、hybrid FIGARO が主要指標で最良となり、`PPL 1.705`, `instrument F1 0.960`, `chord F1 0.593`, `time-signature accuracy 0.997` を報告している。
- `FIGARO (expert)` 単体でも強く、expert description が強い inductive bias として機能することが示される。
- OOD 条件の controllable generation では、description splicing や mixing に対しても比較的頑健で、hard cut のような不自然な継ぎ目を滑らかにできる例が報告されている。
- 主観評価では、real vs generated の比較で FIGARO の win rate は `39.3%` で、次点の Choi らの `33.2%` を上回った。
- 生成同士の比較でも baseline 群を有意に上回り、`制御性だけでなく sample quality でも強い` ことを主張している。

## 制約や限界

- FIGARO は厳密には完全な unconditional generator ではなく、生成には description という creative input が必要である。
- expert description は人間可読だが粗く、learned description は高忠実度だが解釈しにくいというトレードオフが残る。
- 著者自身も、melody conditioning がまだ十分に扱えていない点を今後の課題として挙げている。
- 実験は style transfer や description-conditioned generation が中心で、description 自体を自動生成する prior までは含まれていない。

## 自分なりの理解

- この論文の本質は、`どんな architecture を使うか` 以上に、`どの情報を人が触れる description space に置くか` を設計した点にある。
- expert description は controllability のための操作面で、learned description は fidelity のための補助情報として機能しており、役割分担がかなり明確である。
- したがって FIGARO は、単なる conditional Transformer というより、`創作支援のための条件空間をどう作るか` を示した論文として読むのがよい。
- 後続研究を見るうえでも、`解釈可能な制御軸 + 高忠実度潜在表現` という組み合わせは重要な設計パターンだと理解している。
