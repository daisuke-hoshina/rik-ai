---
paper_id: paper-2026-anchored-cyclic-generation
title: Anchored Cyclic Generation: A Novel Paradigm for Long-Sequence Symbolic Music Generation
created: 2026-08-04
updated: 2026-08-04
---

# 論文要約

## 何の問題を扱っているか

- 自己回帰による長系列の記号音楽生成では、各反復のずれが次の入力へ伝播し、局所的な流暢さと曲全体の構造的一貫性が崩れやすい。
- イベントベース表現は音が複雑になるほど系列が長くなり、計算量と重要トークン欠落の問題も大きくなる。

## 何が新規性か

- Anchored Cyclic Generation（ACG）を提案し、直前までに実際に生成されたブロックを再埋め込みしたアンカー特徴で、次ブロックの意味特徴を予測する。
- Hi-ACGでは、曲全体の粗い骨格を作るSketch Loopと、各スケッチブロックを詳細化するRefinement Loopを分離し、global-to-localに生成する。
- ピアノロールの $d \times t$ パッチを1トークンにするpiano tokenを設計し、長さを音価イベント数ではなく演奏時間にほぼ比例させる。

## 方法の骨子

- Piano Token: $D \times T$ の二値ピアノロールを $d \times t$ のパッチに分け、語彙数 $2^{d t}$ の離散トークンへ圧縮する。実験では $d=2, t=4$。
- ACG: semantic prediction modelが条件と過去のアンカーから現在ブロックの意味特徴 $z_t$ を予測し、semantic reconstruction modelが固定長のpiano token列へ復元する。
- 復元したブロックをre-embedding layerでアンカー特徴 $a_t$ に戻し、過去アンカー列へ連結して次の意味予測に使う。3要素はend-to-endで共同学習する。
- 計算量は通常の $O(L^2)$ に対し、$O(L_{sem}^2)+L_{sem} O(L_{rec}^2)$ と整理され、ブロック分解によって長系列ほど計算を軽くする。
- Hi-ACG: Sketch Loopが小節ごとに2回サンプリングした粗い曲全体を生成し、別学習のRefinement Loopが各スケッチブロックを詳細な音楽へ展開して時系列順に結合する。

## 実験・結果の要点

- MuseScore 14万曲で30 epoch事前学習し、POP909でfine-tuning。比較対象はMusic Transformer、BPE Transformer、Cascaded-Diff。
- 100サンプルの特徴比較では、ACGは従来自己回帰法より予測特徴と正解意味特徴のコサイン距離を平均34.7%低減した。
- 2分の無条件生成ではFullモデルがPitch 2.43 / Rhythm 1.03 / Harmony 0.90 / Melody 0.47となり、GTの2.20 / 1.06 / 0.90 / 0.50に概ね近い。2分の条件付き生成でも2.19 / 1.27 / 0.91 / 0.43で、比較法よりGTに近い傾向を示す。
- 音楽教育経験のある79人によるblind MOSでは、FullがOverall 3.02 / Smoothness 3.10 / Richness 3.11。生成系で最良で、最強baselineのCascaded-Diff（2.91 / 2.97 / 2.94）を上回るが、GT（3.31 / 3.58 / 3.52）には届かない。
- Sketch Loopとsemantic predictionを除くと主観評価が最も悪化し、両要素の組み合わせが長尺の滑らかさと豊かさに寄与する。

## 制約や限界

- 著者自身が、生成中の細粒度制御の不足、patch圧縮による微妙なタイミング情報の損失、ピアノ単一トラック中心である点を挙げている。
- 34.7%は100サンプルの潜在特徴コサイン距離であり、これ単独では音楽品質や大域構造を直接保証しない。
- 客観評価はpitch/rhythm entropy、調内音率、大跳躍率という統計的proxyが中心で、楽曲形式や主題回帰そのものを直接測ってはいない。
- PDF本文ではdataset split、主観評価に用いた生成サンプル数、コード公開先を確認できず、再現性とbaseline比較の厳密さは追加確認が必要。

## 自分なりの理解

- ACGの本質は、過去を長いtoken列のまま参照することではなく、各ブロックを「意味予測→局所token復元→実生成内容の再埋め込み」という閉ループにして、次の予測を短い意味系列上で行う点にある。
- Hi-ACGはこの閉ループをさらに階層化し、全曲の時間軸と粗い構造をSketch Loopで先に固定してから、Refinement Loopに局所表現を担当させる。
- したがってMuseformerのような過去構造へのattention設計とは異なり、Hi-ACGは生成単位と生成順序そのものを分解する方法と理解できる。
- 一方、自己生成したブロックを「confirmed content」として固定するため、誤りを訂正するというより、局所的なドリフトを抑えて一貫した方向へ進ませる設計である。誤ったアンカーを固定する場合の頑健性は重要な未解決点。
