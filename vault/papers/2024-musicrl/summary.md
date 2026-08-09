---
paper_id: paper-2024-musicrl
title: MusicRL: Aligning Music Generation to Human Preferences
created: 2026-04-19
updated: 2026-04-19
---

# 論文要約

## 何の問題を扱っているか

- 既存の text-to-music モデルは高品質化してきた一方で、次トークン予測だけでは「聴いて心地よいか」「プロンプトにどれだけ沿っているか」を人間の感覚に合わせて直接最適化しにくい。
- 同じキャプションでも複数のもっともらしい音楽がありうるため、音楽生成の良し悪しは本質的に主観的で、固定ラベルや自動指標だけでは十分に捉えにくい。
- そこで本論文は、事前学習済み MusicLM を人間の選好に整合させるには、デプロイ後の human feedback をどう reward 化し、どう RLHF に組み込むべきかを扱う。

## 何が新規性か

- `MusicRL` を、人間のフィードバックでファインチューニングされた最初の音楽生成システムとして提示している。
- `text adherence` と `audio quality` の reward を個別に設計するだけでなく、実ユーザから集めた 300,000 件の pairwise preference を用いて user-preference reward model を学習している。
- proxy reward による改善 (`MusicRL-R`) と user preference による RLHF (`MusicRL-U`) を順に組み合わせた `MusicRL-RU` が最良となることを示し、人間の好みは adherence / quality だけでは説明し切れないと分析している。

## 方法の骨子

- 離散 audio token を自己回帰生成する pretrained `MusicLM` を出発点にする。
- `MuLan` 埋め込みに基づく text-adherence reward と、選抜した評価者の判断を使って作った quality reward を設計し、これらを sequence-level reward として RL 微調整したモデルを `MusicRL-R` とする。
- Web インタフェース経由で収集した prompt-audio ペアに対する 300,000 件の pairwise preference から Bradley-Terry 型の user-preference reward model を学習し、これで RLHF したモデルを `MusicRL-U` とする。
- さらに、quality / adherence で土台を整えてから user preference reward で追加学習する sequential な組み合わせモデル `MusicRL-RU` を構成する。

## 実験・結果の要点

- quality reward のみで学習すると quality score は `3.5 MOS -> 4.6 MOS` まで上がり、combined reward の `MusicRL-R` でも quality は `3.5 -> 4.4`、`MuLan` score は `0.58 -> 0.71` まで改善する。
- 人手による side-by-side 評価では `MusicRL-R` と `MusicRL-U` のどちらも baseline の `MusicLM` より好まれ、両者を組み合わせた `MusicRL-RU` が総合的に最も好まれる。
- reward model の ablation では、text token を落としても精度低下は小さい一方、audio を短く切り詰めると精度が大きく下がる。これは user preference が単純な text adherence や音質だけではなく、より広い musicality に依存していることを示唆する。

## 制約や限界

- フィードバックを与える一般ユーザと、最終評価を行う選抜 raters のあいだに population gap がある。
- user preference data は、実際に RL 微調整したモデルそのものではなく別バージョンの MusicLM 上で収集されており、完全な on-policy 収集ではない。
- user-preference reward を過度に最適化すると `MuLan` score が下がる場面があり、reward hacking 的な挙動や dataset noise への注意が必要である。

## 自分なりの理解

- この論文は、`musicality` を明示的な自動指標で定義し切るのではなく、人間の pairwise comparison から学習される潜在的な目的として扱っている。
- 音楽生成における RLHF の役割は、単に「より良い音を出す」ことではなく、`text adherence`、音質、そしてそれらでは回収できない主観的な好みのギャップを埋めることだと理解すると読みやすい。
