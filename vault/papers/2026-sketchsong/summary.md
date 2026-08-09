---
paper_id: paper-2026-sketchsong
title: SketchSong: Hierarchical Song Generation with Sketch Planning and Fine-Grained Multi-Track Modeling
created: 2026-08-08
updated: 2026-08-08
---

# 論文要約

## 何の問題を扱っているか

- 全曲音声生成では、局所的に自然な音を作るだけでなく、セクション遷移、エネルギー変化、楽器編成を曲全体で一貫させる必要がある。
- 従来モデルは、高水準なアレンジ計画と密な音声token生成を同時に担うため、長期的な構成が弱くなりやすい。
- vocalとaccompaniment程度の粗い分離では、bass、drums、その他楽器の異なる役割と相互作用を十分にモデル化できない。

## 何が新規性か

- MuQ-MuLan特徴を5秒ごとに抽出し、RVQで離散化したsong-level sketch tokenを、条件と詳細音声tokenの間に置く。
- 第一段で「条件→sketch→mixed audio」を生成し、第二段でmixed audioをvocal・bass・drums・other instrumentsの4トラックへ詳細化する。
- 第二段へ第一段の隠れ状態を渡すことで、スケッチに基づく全体計画をトラック別生成にも伝える。
- 予測スケッチだけでなく、参照曲から抽出したスケッチを差し替える制御インターフェースも示す。

## 方法の骨子

- Sketch token: 非重複5秒窓、0.2 HzでMuQ-MuLan特徴を抽出し、4層RVQ、codebook size 4096、embedding次元512で離散化する。
- 第一段Phase 1: 条件 $\mathbf{c}$ からsketch $\mathbf{s}$ を予測し、sketch cross-entropy $\mathcal{L}_{\mathrm{sk}}$ だけで学習する。
- 第一段Phase 2: 予測sketchを介したmixed audio $\mathbf{x}_{\mathrm{mix}}$ の生成を、$\mathcal{L}_{\mathrm{mix}}+\lambda_{\mathrm{sk}}\mathcal{L}_{\mathrm{sk}}$ で学習する。
- 第二段: 第一段を凍結し、条件・mixed audioに対応する第一段隠れ状態と4トラックtoken文脈を結合して、4本のtrack-specific headから各token分布を予測する。
- 波形復元はLeVoのMuCodec系pipelineを再利用する。vocalはvocal codec、bass・drums・otherは共通のaccompaniment codecで復号する。

## 実験・結果の要点

- 学習データは約100万曲・約5.4万時間。第一段と第二段はいずれも64基のNVIDIA A100でscratchから学習し、第一段は各phase 100k steps、第二段は50k steps。
- 同一条件で再学習したLeVoに対し、FullのSketchSongはFADを3.73→3.06、MuQ-Tを0.29→0.32、PERを32.3→27.8へ改善した。
- MOSではoverall qualityが3.60→3.68、instrumental richnessが3.56→3.84へ改善した。
- sketch planning単独はsong structure clarity 3.88、arrangement development 3.90でFullの3.84、3.87をわずかに上回り、時間方向の構成改善に強い。
- multi-track単独はinstrumental richnessを3.56→3.78へ改善したが、FADは3.73→3.82へ悪化した。著者は共有codecと各streamを単純に $1/3$ 振幅で再mixする点を主因候補としている。
- Fullモデルは両者のtrade-offを取り、MOS overall quality 3.68とinstrumental richness 3.84で最良となった。

## 制約や限界

- SketchSong自身にはlyrics alignment、text-prompt alignment、reward-based aesthetic optimizationなどの追加post-trainingがなく、post-trained公開モデルとの比較条件は完全には揃っていない。
- bass・drums・other専用codecがなく、3トラックが同じaccompaniment decoderを共有するため、細粒度生成の利点が最終波形で損なわれる。
- スケッチは5秒解像度のMuQ-MuLan特徴なので、音符・拍・コード単位の明示的構造ではなく、何を計画しているかの解釈性には限界がある。
- 制御性のcase studyは同じhip-hop promptにballad／rockの参照スケッチを差し替えた例が中心で、広い条件への一般化は未確認。
- 学習コーパスは約100万曲とされるが公開性が不明で、64基A100を用いるため再現コストも高い。

## 自分なりの理解

- この研究は、全曲生成を「時間的な設計図」と「同時刻に鳴るパートの編成」という直交する2軸へ分解したものと捉えられる。
- スケッチは完成音声の短い版ではなく、詳細生成より先に予測される低帯域の意思決定列であり、モデル内部のplanning tokenであると同時にユーザーが差し替え可能なcontrol surfaceでもある。
- 第二段がsketch位置の隠れ状態を直接使わず、条件・mixed audio位置に埋め込まれた第一段表現を使う点が重要である。計画は明示tokenのコピーではなく、第一段が生成したmixed representationを通じて伝播する。
- 現状のボトルネックは言語モデルよりcodec／remixing側に見える。multi-track modelingの真価を測るには、専用codecを揃えた比較が必要である。
