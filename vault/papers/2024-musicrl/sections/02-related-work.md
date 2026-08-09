---
paper_id: paper-2024-musicrl
section_id: related-work
section_order: 2
title: Related Work
status: draft
coverage_status: user_authored_note
source_sentence_count: unknown
created: 2026-04-19
updated: 2026-04-19
---

# Related Work

## 精読

了解です。**2. Related Work** を、**PDF の文を 1 文ずつ「短く」引用（`...` で省略）→ 丁寧に解説**する形で整理します。

## Music generation

1. > “earlier approches ... were limited ... high quality outputs ... or ... semantically consistent long audios ...”
   >
   > **解説：** 以前の音楽音声生成は、(a) **音質が十分でない**か、(b) **長い時間の意味的一貫性（曲としてのまとまり）**が弱い、どちらかの制約があった、という整理です。Jukebox 系は音質・表現は強いが長尺や制御が難しい、などの文脈を踏まえています。

2. > “recent research has achieved ... enjoyable listening experience.”
   >
   > **解説：** それが最近は改善し、「普通に聴ける」品質に到達した、という状況認識です。ここが「次に alignment をやる価値が出てきた」前提になります。

3. > “A first line of work casts ... categorical prediction ... discrete token space ... neural audio codec ...”
   >
   > **解説：** 1つ目の潮流は、音声コーデック（例: `SoundStream` 等）で音を**離散トークン**にして、**分類（categorical prediction）**として次トークン予測をする系です。`LLM` と同型の「音声版言語モデル」路線です。

4. > “trains a Transformer-based ... model for next token prediction ... or parallel token decoding ...”
   >
   > **解説：** その離散トークンに対して、Transformer で
   >
   > - **次トークン逐次生成（autoregressive）**
   > - もしくは **並列デコード（parallel token decoding）**
   >
   > を行う研究がある、と言っています。並列デコードは生成速度の改善、高速化の方向性です。

5. > “Combining ... with text-conditioning ... provides high-quality text-to-music models ...”
   >
   > **解説：** その生成バックボーンに、テキスト条件付け（text encoder や text-audio embedding）を加えることで、`MusicLM` / `MusicGen` のような高品質 T2M が実現できる、という流れの説明です。

6. > “A parallel line of work relies on diffusion models ... denoising of audio waveforms ... spectrograms ... or ... latent representations ...”
   >
   > **解説：** もう1つの潮流は diffusion で、波形やスペクトログラム、あるいは潜在表現を**ノイズ除去（denoising）**して音楽を生成する系です。離散トークン自己回帰とは別ルートです。

7. > “In both cases ... trained offline ... inference ... stochastic ... provides diversity but also uncertainty ...”
   >
   > **解説：** どちらの系も基本は「既存音源コレクションでオフライン学習」→推論は確率的（diffusion や温度サンプル）で、**多様性は出るが出力の確実性が落ちる**（text-adherence や quality がブレる）、という問題を指摘しています。

8. > “Previous work ... sampling many sequences, ranking them with a score function ... returning the best candidate.”
   >
   > **解説：** これへの対処として「候補を大量に生成 → スコア関数でランキング → 一番を返す」という **generate-and-rank** がある、と言っています。参照不要の音質推定器で順位付けするような発想です。

9. > “This considerably increases inference cost ... requires well-defined score functions.”
   >
   > **解説：** ただしこれは、(a) 生成回数が増えて**推論コストが跳ねる**、(b) そもそも**良いスコア関数が必要**、という欠点がある。ここが次の「RL でモデル自体を良くする」動機になります。

10. > “MusicRL addresses these limitations by finetuning ... with reinforcement learning ...”
    >
    > **解説：** そこで MusicRL は generate-and-rank ではなく、**RL でモデルを微調整**して「最初から良い出力が出やすい」方向に変える、という立場を宣言しています。

11. > “... reward functions derived from automatic metrics, small scale ... human ratings, and large scale user feedback.”
    >
    > **解説：** 報酬は 3 種を組み合わせます。
    >
    > - 自動指標（`text-adherence` など）
    > - 少数高品質の人手評価（quality の教師など）
    > - 大規模ユーザフィードバック（嗜好）
    >
    > という「段階・ハイブリッド」戦略です。

12. > “first ... benefits ... integrating feedback from hundreds of thousands of users.”
    >
    > **解説：** 新規性の強調です。**数十万ユーザ規模のフィードバック統合**で有効性を示した初の音楽生成システムだ、という主張です。

---

## RL-finetuning of music generation models

13. > “Most previous works ... designing handmade reward signals ... music theory ... or ... repetitions ...”
    >
    > **解説：** 既存の RL 微調整は、報酬を「手で作る」ことが多かった（音楽理論ルール、反復パターンなど）。ここで「手作り報酬の限界」に話を持っていっています。

14. > “Jaques et al. (2017) uses a set of rules ... (e.g., stay in key ... avoid excessively repeating notes) ...”
    >
    > **解説：** 具体例として、調性を保つ・モチーフを繰り返す・同音連打を避ける等のルールを報酬にする手法を挙げています。要するに「人が思う良い作曲ルール」を点数化する発想です。

15. > “... in combination with a KL regularization term.”
    >
    > **解説：** さらに KL 正則化で「元モデルから逸脱しすぎない（暴走しない）」ようにしている、という点です。RLHF でもよくある安全装置の原型です。

16. > “These approaches have several limitations ... incomplete or contradictory ... balance ... imperfect approximation ...”
    >
    > **解説：** ルールベース報酬の弱点は次の通りです。
    >
    > - ルールが網羅的でない / 矛盾する
    > - 複数報酬の重み付け調整が難しい
    > - そもそも音楽理論は人間の好みの近似に過ぎない
    >
    > つまり、**最適化すると「ルールには合うが好まれない」** が起きやすい、という批判です。

17. > “Jiang et al. (2020) finetune ... with four reward models learned from data ... and rule-based reward ...”
    >
    > **解説：** 別アプローチとして、データから学習した複数の報酬モデルと単純ルール（過剰反復に `-1` など）で伴奏生成を RL 微調整した例を紹介しています。

18. > “Each reward model corresponds to ... probability of a chunk ... given a context ...”
    >
    > **解説：** 報酬モデルは「文脈が与えられたときに、次のチャンクがどれくらい自然に起こりやすいか（確率）」を学習していて、自然さの代理になっています。

19. > “These rewards are learned with a masked language model ... loss on a music dataset.”
    >
    > **解説：** その確率モデルは BERT 型の masked LM 損失で学習する、という具体です。つまり「音楽版言語モデル」を報酬として使う発想です。

20. > “Yet, such methods only apply to restricted musical domains ... or symbolic generation.”
    >
    > **解説：** ただし多くは「単旋律ピアノ」など領域が限定されがち、または記号（`MIDI` 等）中心で、**生音（raw audio）でジャンル横断**は難しかった、と位置づけています。

21. > “In contrast ... MusicRL learns human preferences from its own raw audio generations.”
    >
    > **解説：** ここが差分です。MusicRL は「自分が生成した生音」に対する人間の好みから学ぶ。記号系・限定ドメインではなく、音声生成のまま嗜好を取り込む、と言っています。

22. > “This allows for improving ... across ... genres and styles ... lo-fi hip-hop ... orchestral ... modal jazz.”
    >
    > **解説：** その結果、特定領域に閉じず、幅広いジャンルで改善できる可能性がある、という主張です。

---

## RL from human feedback

23. > “RLHF ... became a critical step ... conversational models ... Bard ... GPT-4 ...”
    >
    > **解説：** RLHF は対話モデルで重要工程になった、という一般的背景（`Bard` / `GPT-4` 等）を示しています。音楽にも「同じ alignment が必要」という流れです。

24. > “RLHF has first been applied ... Atari games ... before being used widely ...”
    >
    > **解説：** 歴史的には Atari で人間好みを学ぶ研究から始まり、その後 NLP などへ広がった、という系譜を説明しています。

25. > “... in natural language tasks ... or in image generation ...”
    >
    > **解説：** NLP（要約・対話など）だけでなく画像生成にも人間嗜好を使う研究がある、という守備範囲の提示です。

26. > “Wallace et al. (2023) uses ... DPO ... to finetune a diffusion model on human preference data.”
    >
    > **解説：** 画像側では PPO 等の RL だけでなく、**DPO** のような直接最適化で嗜好データに合わせる例もある、という紹介です。「嗜好で整列する」手法の多様性を示しています。

27. > “To the best of our knowledge, we are the first to apply RLHF to music generation models.”
    >
    > **解説：** まとめとして「音楽生成への RLHF 適用は初」と主張して `Related Work` を締めています。

## 全体の流れ

- `Music generation` では、離散トークン自己回帰系と diffusion 系という 2 つの大きな潮流を整理し、どちらも stochastic decoding による不確実性を抱えること、その場しのぎとしての `generate-and-rank` は推論コストが高いことを述べています。
- `RL-finetuning of music generation models` では、従来の手作り reward や限定ドメインの報酬学習には限界があり、raw audio のまま人間嗜好を学ぶ MusicRL がそこから離れていることを強調しています。
- `RL from human feedback` では、RLHF が言語や画像で重要になってきた流れを踏まえて、MusicRL をその音楽版の最初の本格例として位置づけています。
