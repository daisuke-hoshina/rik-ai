---
paper_id: paper-2023-musecoco-generating-symbolic-music-from-text
created: 2026-04-18
updated: 2026-04-18
---

# Questions

## Open

- [ ] 疑問を追加する

## Investigating

## Resolved

- [x] GPT-4 は MIDI を入力できないのに、なぜ MuseCoco の比較対象になるのか
  この比較の論点は `text -> symbolic music` ができるかどうかであり、MIDI 入力能力ではない。GPT-4 は ABC notation で symbolic music を出力し、それを MIDI に変換して比較されているため、汎用 LLM ベースラインとしては妥当である。ただし評価規模や実行形態の点で、完全に対称な比較ではなく、強い実用ベースラインとの比較として読むのが自然である。

## Deferred
