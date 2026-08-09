---
paper_id: paper-2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis
section_id: conclusion
section_order: 4
title: Conclusion
status: draft
coverage_status: manual_outline
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Conclusion

## 精読

- 結論では、`SSM` を再現する embedding 学習と、推定 `SSM` から novelty score を出す kernel 学習を組み合わせた、シンプルな deep-learning based MSA 手法だとまとめている。
- relative feature learning のために Self-Attention を入れたことが、単なる実装上の変更ではなく、MSA の task 仮説に基づく設計であると再確認している。
- 結果面では、`HR3F` で SA-Pop や SA-IA の一部設定では既存 SOTA を上回り、RWC-Pop-AIST では同等、SA-Two では劣るという位置づけ。
- 強みは、約 `500K` パラメータと軽量でありながら、`SSM` や novelty という task semantics に直結した基準で学習している点。
- 今後の課題は finer temporal resolution への対応で、これにより `HR0.5F` の改善を狙うとしている。

## 全体の流れ

- Conclusion は「何を提案したか」「relative feature learning をなぜ入れたか」「どこで勝ち負けしたか」「今後どこを伸ばすか」を一段落で回収している。
- この論文では結論でも一貫して、`semantic alignment` と `lightweight` の両立が価値として強調されている。
