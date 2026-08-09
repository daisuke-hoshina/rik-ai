---
paper_id: paper-2024-musicrl
section_id: limitations-and-future-work
section_order: 7
title: Limitations and Future Work
status: draft
coverage_status: user_authored_note
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Limitations and Future Work

## 精読

## 7. Limitations and Future Work

この章は、著者たちが「何がまだ弱いのか」と「次に何をやるべきか」をかなり率直に書いている章です。`MusicRL` の結果を強く見せつつも、`population gap`、`on-policy data`、`dataset refinement / personalization` の 3 点を明確な課題として残しています。

### A) フィードバック提供者と評価者のズレ (`population gap`)

> “population gap … general users … selected raters”

**解説：**
最初の限界は、**誰の好みで学習し、誰の好みで良くなったと判断しているかが違う**ことです。

- 学習に使った preference data: 一般ユーザのトロフィー投票
- 最終的な qualitative evaluation: `selected raters`

この 2 集団は嗜好分布が一致するとは限りません。音楽は文化背景や経験差が大きいので、この `population gap` はかなり本質的です。`MusicRL-U` が一般ユーザには好まれても、選抜評価者の尺度では別の見え方をする可能性があります。

> “future work … directly measure … from the user’s perspective”

**解説：**
だから将来は、改善を **ユーザ視点で直接測る**べきだと著者たちは言っています。たとえば、改善版モデルを実際にデプロイして「前より良くなったか」を実ユーザに聞く、という方向です。

あなたの研究に引きつけると、研究室内の少人数評価だけで「嗜好整列できた」と言い切ると、同じ `population gap` の批判を受けやすいです。最初は少人数で良くても、最終的には **対象ユーザに近い集団で評価する**設計が強い、という示唆になります。

### B) `on-policy` データではない

> “collected user preferences on a different version of MusicLM compared to the one used for RL finetuning”

**解説：**
2 つ目の限界は、**嗜好データを集めたモデルと、実際に RL 微調整したモデルが同じではない**ことです。これは RL 文脈でいう `off-policy` なデータを使っている、という意味です。

- preference data は、ある時点の `MusicLM` から生成された候補に対するユーザ投票
- RL finetuning の対象は、`3.1` で説明した別構成・別版の `MusicLM`

すると、学習が進んで生成分布が変わっているのに、reward model は **古い分布上の preference** を学んでいることになります。このズレが大きくなると、reward hacking や外挿失敗が起こりやすくなります。

> “iteratively collect on-policy data … update the model”

**解説：**
改善案は、**今のモデルが生成したサンプルに対して preference を集め直す**ことです。つまり、

1. 現在のモデルで生成する
2. その出力に対する preference を集める
3. reward model を更新する
4. policy も更新する

という循環にする。これが `on-policy` に近いループです。

> “continuously deployed … collect new feedback while improving the user experience”

**解説：**
最終的な理想像は、改善版を継続的にデプロイし、**使われながら新しい feedback を集めてまた改善する**ループです。単発の offline dataset で終わるのではなく、運用と学習がつながった状態を目指しています。

あなたの `SSM` 報酬や嗜好 reward model にそのまま読み替えると、生成分布が変わるほど **昔の比較データだけでは不十分**になりやすいです。特に `C -> B -> A` の `A` に近づくほど、`on-policy` な再収集ループの重要性は上がります。

### C) ユーザ嗜好データセットの精製とパーソナライズ

> “refining … large user interaction dataset”

**解説：**
3 つ目は、大規模 user interaction dataset の **質を上げる方向**です。量は多いものの、ユーザ投票にはどうしてもノイズが入ります。

> “retain examples where users express a confident and clear preference … reduce noise”

**解説：**
著者たちは、「ユーザがはっきりと好みを表明している例だけを残す」と、dataset quality を上げられる可能性があると述べています。

論文本文は抽象的ですが、一般には次のような精製が考えられます。

- 両候補をちゃんと聴いた比較だけを残す
- 選択が明確で迷いが少ない例を残す
- 一貫した選択傾向を持つユーザのデータを重めに扱う

つまり、**大きいが noisy な dataset** を、そのまま全部使うのではなく、**小さくても relevant な dataset** へ圧縮していく方向です。

> “robust reward models on smaller, but highly relevant datasets … personalization … specific users”

**解説：**
その先にあるのが **personalization** です。全ユーザ平均の好みを学ぶだけでなく、特定ユーザや特定クラスタに合わせた reward model を作れれば、より個別化した音楽生成へ進めます。

あなたの研究に引きつけると、`SSM` の構造指標でも好みは割れそうです。

- 反復が強い曲が好きな人
- 展開の多い曲が好きな人
- `AABA` のような明快な形式が好きな人

のように、構造嗜好は十分に個人差を持ちます。だから、`SSM` 指標と嗜好データを組み合わせる研究は、自然に personalization へ発展できます。

## あなたの研究に引きつけた Takeaway

この章の主張を、あなたの `SSM reward -> preference alignment` 計画に翻訳すると、要点は 3 つです。

1. **評価者と学習者の嗜好分布を区別する**
   誰の好みに合わせ、誰の判断で「良くなった」と言うのかを明記する必要がある。
2. **分布が変わるならデータも更新する**
   RL で生成分布が変わるほど、古い preference dataset だけでは reward model がずれやすい。
3. **少量高品質データと personalization は強い次テーマ**
   noisy な大規模データを精製し、構造嗜好まで含めて個別化する方向には十分研究価値がある。

## 全体の流れ

- この章は、`MusicRL` の限界を `population gap`、`off-policy preference data`、`dataset refinement / personalization` の 3 点に整理している。
- 学習に使った一般ユーザと、評価に使った `selected raters` が違うことは、音楽のように主観性が強い領域では大きな問題になる。
- preference data を集めたモデルと RL の対象モデルが違うため、将来は `on-policy` な再収集ループが重要だと示唆している。
- 巨大な user dataset をそのまま使うのではなく、明確な preference を持つ高品質データへ精製し、最終的には personalization へ進むのが将来方向として描かれている。
