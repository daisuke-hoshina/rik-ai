---
paper_id: paper-2023-self-similarity-based-and-novelty-based-loss-for-music-structure-analysis
created: 2026-04-19
updated: 2026-04-19
---

# Questions

## Open

- [ ] `\alpha=0.5` が効く本質は、`SSM-loss` が表現学習を安定化しているからか、それとも `novelty-loss` が境界抽出を task-specific にしているからか。 _(added: 2026-04-19)_
- [ ] verse A / verse B を別ラベルとして binary `SSM` に落とす設計は、反復の「近さ」を捨てすぎていないか。 _(added: 2026-04-19)_
- [ ] finer temporal resolution にしたとき、`T^2` の `SSM` 計算コストと kernel サイズをどう設計し直すべきか。 _(added: 2026-04-19)_

## Investigating

## Resolved

## Deferred
