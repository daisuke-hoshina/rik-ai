---
paper_id: paper-2026-sketchsong
created: 2026-08-08
updated: 2026-08-08
---

# Insights

## Insights

- Sketch planningとmulti-track modelingは、同じ階層化でも前者が時間方向、後者がパート方向を分解しており、改善する主観指標も分かれている。 _(added: 2026-08-08)_
- Sketch tokenは中間表現であるだけでなく、参照曲由来の列へ差し替えられるため、内部planningと外部controlを同じ表現で兼ねている。 _(added: 2026-08-08)_
- 第二段にsketch tokenを直接渡さなくても、第一段のsketch-conditioned hidden stateを介して計画を伝播できる設計になっている。 _(added: 2026-08-08)_
- multi-track単独のFAD悪化は、生成表現の細分化だけでは十分でなく、track-specific codecとmixingまでend-to-endで揃える必要があることを示唆する。 _(added: 2026-08-08)_

- 時間方向の計画とトラック方向の編成を直交分解している _(added: 2026-08-08)_

- decoderとremixingがmulti-track品質のボトルネックになっている _(added: 2026-08-08)_
