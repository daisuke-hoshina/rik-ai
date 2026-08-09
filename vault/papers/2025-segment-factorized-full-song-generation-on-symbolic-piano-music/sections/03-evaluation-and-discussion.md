---
paper_id: paper-2025-segment-factorized-full-song-generation-on-symbolic-piano-music
section_id: evaluation-and-discussion
section_order: 3
title: Evaluation and Discussion
status: complete
coverage_status: complete
source_sentence_count: 23
created: 2026-04-18
updated: 2026-04-18
---

# Evaluation and Discussion

## 精読

### 第1文
sentence_id: sec03-01

> We compare our model against two baselines: a flat model and WholeSong.

日本語訳:
- 我々のモデルは、flat model と WholeSong という 2 つのベースラインと比較される。

解説:
要点:
- 比較対象は、構造条件なしの単純ベースラインと、構造を扱う既存の強い先行法の 2 系統である。
- SFS が見たいのは、「構造条件を入れない単純モデルより良いか」と「既存の構造志向モデルより良いか」の両方である。

論文全体での役割:
- この文は、実験節の比較軸を最初に定義している。

具体例・直感:
- あなたの研究でいう、単純生成系と構造志向の強い先行法の両方を置く構図に近い。

^sec03-01

### 第2文
sentence_id: sec03-02

> The flat model is a GPT-like Transformer trained on 8-bar fragments, which can be regarded as an ablation of our model without structural conditioning.

日本語訳:
- flat model は 8 小節断片で学習された GPT 風 Transformer であり、構造条件付けを取り除いた我々のモデルのアブレーションとみなせる。

解説:
要点:
- flat model は短い 8-bar fragment を学習した、構造条件なしの自己回帰 Transformer である。
- 著者自身が `our model without structural conditioning` の ablation と位置づけている。
- したがって、このモデルは「構造条件がないと何が失われるか」を見るためのベースラインである。

論文全体での役割:
- この文は、flat model が何を欠いた比較対象なのかを明示している。

具体例・直感:
- 局所的な流暢さは出せても、長期構造や plan adherence は別問題だ、という構図に対応する。

^sec03-02

### 第3文
sentence_id: sec03-03

> For a fair comparison, we only use the last 3 levels of Wang’s model for inference because the form is a given condition.

日本語訳:
- 公平な比較のため、form が与えられた条件であることから、Wang らのモデルでは推論時に最後の 3 段だけを用いる。

解説:
要点:
- WholeSong は多段階フレームワークだが、この論文では form はすでに与えられている。
- そのため、WholeSong 側でも form を生成する段階は使わず、条件を揃えて比較している。
- 著者は WholeSong を不要に不利にしない形で比較している。

論文全体での役割:
- この文は、WholeSong との比較が公平であることを説明している。

具体例・直感:
- SFS も WholeSong も「構造は与えられる」設定で揃えたうえで比較しているということだ。

^sec03-03

### 第4文
sentence_id: sec03-04

> Also, we modify the inference code of WholeSong to support seed conditioning by fixing the given seed segment throughout the diffusion process across all three levels of generation.

日本語訳:
- さらに、WholeSong でも seed conditioning をサポートするため、与えられた seed segment を 3 段階すべての diffusion 過程で固定するように推論コードを修正した。

解説:
要点:
- SFS は seed conditioning を使うため、WholeSong 側も seed-aware に調整している。
- これにより、SFS にだけ有利な比較になるのを避けている。
- かなり誠実な比較設計だといえる。

論文全体での役割:
- この文は、WholeSong への seed 条件付けが比較の前提として揃えられていることを示している。

具体例・直感:
- 相手の弱い実装と比べて勝つのではなく、相手にも必要条件を与えた上で競わせている。

^sec03-04

### 第5文
sentence_id: sec03-05

> All models are trained on our in-house dataset, consisting of 32,090 pop piano performances for training and 3,615 for testing.

日本語訳:
- すべてのモデルは、学習用 32,090 曲、評価用 3,615 曲からなる社内の pop piano performance データセットで学習されている。

解説:
要点:
- データセット条件は全モデルで共通である。
- したがって、比較結果はデータ差よりもモデル差として解釈しやすい。

論文全体での役割:
- この文は、実験比較のデータ条件を与えている。

具体例・直感:
- Appendix B にも同じ数字が出ており、データセットの規模感と統一性を確認できる。

^sec03-05

### 第6文
sentence_id: sec03-06

> For objective evaluation, we sample 45 songs from the test set.

日本語訳:
- 客観評価のために、テストセットから 45 曲をサンプルする。

解説:
要点:
- objective evaluation はテスト全体ではなく 45 曲のサンプルで行われる。
- これは論文内の客観比較用セットという位置づけである。

論文全体での役割:
- この文は、客観評価の対象規模を明示している。

具体例・直感:
- 規模としては大きすぎず小さすぎず、構造指標の比較用サンプルセットとして使われている。

^sec03-06

### 第7文
sentence_id: sec03-07

> Using their structural specifications, we condition both our model and WholeSong to generate corresponding songs.

日本語訳:
- その 45 曲の構造仕様を用いて、我々のモデルと WholeSong の両方に対応する楽曲を生成させる。

解説:
要点:
- SFS と WholeSong は同じ structural specifications を条件として受け取る。
- つまり objective evaluation では、両モデルとも同一構造条件のもとで比較される。

論文全体での役割:
- この文は、構造条件が両モデルで揃えられていることを示している。

具体例・直感:
- あなたの研究でいう、同一 SEC schedule を両モデルに与えて比較する構図に近い。

^sec03-07

### 第8文
sentence_id: sec03-08

> The flat model instead simply generates unconditional pieces of the same length.

日本語訳:
- flat model は、その代わりに同じ長さの無条件生成楽曲を単純に生成する。

解説:
要点:
- flat model は構造条件を持たないため、同じ長さだけを揃えて無条件生成させている。
- したがって構造指標では不利になるのが自然である。

論文全体での役割:
- この文は、flat model が構造条件比較の対象としてどのように使われるかを明確にしている。

具体例・直感:
- 同じ form を守れるかではなく、「構造条件なしでどこまでいけるか」を見る役割だといえる。

^sec03-08

### 第9文
sentence_id: sec03-09

> We then compute the average Structureness Indicator (SI) (Wu and Yang, 2020) at short (2–8 bars), mid (8–16 bars), and long (16+ bars) ranges, which reflects the ability of a model to maintain structural consistency.

日本語訳:
- その後、短距離（2–8 小節）、中距離（8–16 小節）、長距離（16+ 小節）における平均 Structureness Indicator（SI）を計算し、モデルが構造的一貫性を保つ能力を評価する。

解説:
要点:
- SI は、繰り返しや構造的一貫性がどの程度現れているかを見る指標である。
- 短・中・長距離に分けることで、近距離の反復から真の長期構造までを分けて観察できる。
- とくに long SI は、長期構造維持の観点で重要である。

論文全体での役割:
- この文は、objective evaluation の中心指標を定義している。

具体例・直感:
- あなたの研究でいう、SSM 由来の構造評価を距離帯ごとに見る感覚にかなり近い。

^sec03-09

### 第10文
sentence_id: sec03-10

> For subjective evaluation, we generate 16 samples with our model and WholeSong, conditioned on seed segments and structures from the test set.

日本語訳:
- 主観評価のために、我々のモデルと WholeSong について、テストセット由来の seed segment と structure を条件とする 16 サンプルを生成する。

解説:
要点:
- subjective evaluation では、seed と structure の両方を条件にしたサンプルが使われる。
- つまり参加者は、seed から曲全体へどう展開されているかを聴いて判断することになる。

論文全体での役割:
- この文は、主観評価が seed-aware な比較であることを示している。

具体例・直感:
- 「この短い種から、どれが自然に全曲へ育っているか」を耳で見る設計である。

^sec03-10

### 第11文
sentence_id: sec03-11

> The flat model again produces unconditioned sequences.

日本語訳:
- flat model はここでも無条件系列を生成する。

解説:
要点:
- 主観評価でも flat model は seed や structure 条件を持たない。
- そのため、seed との対応という観点では不利になる。

論文全体での役割:
- この文は、主観評価における flat model の役割を補足している。

具体例・直感:
- ここでも flat model は「条件なしでどれだけそれらしく聞こえるか」を見る対象である。

^sec03-11

### 第12文
sentence_id: sec03-12

> We then conduct a user study in which each participant listens to the seed, followed by generations from the models and the original song.

日本語訳:
- その後のユーザスタディでは、各参加者がまず seed を聞き、その後に各モデルの生成と元の楽曲を聞く。

解説:
要点:
- 参加者は seed を先に聞いた上で、生成結果と実データを比較する。
- Appendix E にあるように、評価対象はシャッフルされて提示される。

論文全体での役割:
- この文は、主観評価の聴取プロトコルを説明している。

具体例・直感:
- 参加者は「この seed からどの曲が自然に育っているか」を人間の耳で判断することになる。

^sec03-12

### 第13文
sentence_id: sec03-13

> Participants rate each piece on a 1–5 scale along two aspects: Overall quality (O) and Adherence to seed (A).

日本語訳:
- 参加者は各楽曲を、Overall quality（O）と Adherence to seed（A）の 2 観点について 1〜5 の尺度で評価する。

解説:
要点:
- `Overall quality` は曲全体としての良さを測る。
- `Adherence to seed` は与えられた seed にどれだけ沿っているかを測る。
- SFS は structure だけでなく theme / seed 継承も売りにしているため、seed adherence が主観評価に明示的に入っている。

論文全体での役割:
- この文は、user study の評価項目を定義している。

具体例・直感:
- あなたの研究でいう KPI-2 そのものではないが、「条件に沿っているか」を人間知覚で見る評価に近い。

^sec03-13

### 第14文
sentence_id: sec03-14

> We collect responses from 44 participants and report the mean scores.

日本語訳:
- 44 人の参加者から回答を集め、その平均スコアを報告する。

解説:
要点:
- 参加者数は 44 人で、主観評価として最低限の説得力を持つ規模である。
- Appendix E では、参加者の経験差も補足されている。

論文全体での役割:
- この文は、user study の規模を示している。

具体例・直感:
- 極端に小さすぎるわけではなく、論文としての主観評価の体裁は整っている。

^sec03-14

### 第15文
sentence_id: sec03-15

> Results of both evaluations are shown in Table 1.

日本語訳:
- 両方の評価結果を Table 1 に示す。

解説:
要点:
- Table 1 には speed、SI の短中長距離、Overall quality、Adherence to seed がまとまっている。
- 数値は次のとおりである。
- `SFS`: speed 2.03 beat/sec, SI2-8 0.3286, SI8-16 0.2264, SI16+ 0.1109, O 3.14, A 3.59。
- `WholeSong`: speed 0.197 beat/sec, SI2-8 0.3234, SI8-16 0.2262, SI16+ 0.0860, O 3.02, A 3.16。
- `Flat`: speed 5.68 beat/sec, SI2-8 0.3426, SI8-16 0.1990, SI16+ 0.0409, O 3.36, A 2.34。
- `Dataset`: SI2-8 0.4398, SI8-16 0.3827, SI16+ 0.3300, O 4.00, A 4.07。

論文全体での役割:
- この文は、結果解釈の入口として実際の数値を提示している。

具体例・直感:
- ここから、SFS がどこで勝ち、どこで負け、どの限界が残るかが読める。

^sec03-15

### 第16文
sentence_id: sec03-16

> Compared to WholeSong, our model achieves stronger adherence to the seed and slightly higher scores in both overall quality and structureness.

日本語訳:
- WholeSong と比べると、我々のモデルは seed への追従性が高く、overall quality と structureness でもわずかに高いスコアを示す。

解説:
要点:
- `Adherence to seed` は 3.59 vs 3.16 で SFS が上である。
- `Overall quality` も 3.14 vs 3.02 とわずかに SFS が上である。
- `Structureness` でも特に long-range SI が 0.1109 vs 0.0860 と SFS が明確に高い。
- short と mid の差は小さいが、long-range で差が出るのは長期構造研究として意味が大きい。

論文全体での役割:
- この文は、WholeSong に対する SFS の主要な勝ち筋を要約している。

具体例・直感:
- SFS の利点は短距離の流暢さより、より長いスパンで構造を保てるところに出ていると読める。

^sec03-16

### 第17文
sentence_id: sec03-17

> However, a substantial gap remains relative to real data, highlighting the need for further improvement in full-song generation.

日本語訳:
- しかし、実データに比べると依然として大きな差が残っており、フルソング生成にはさらなる改善が必要である。

解説:
要点:
- SFS が WholeSong に勝ったとしても、実データとの差はなお大きい。
- たとえば long SI は SFS が 0.1109 に対し Dataset は 0.3300 であり、かなり隔たりがある。
- 「既存法より良くなった」ことと「人間の楽曲に近い full-song generation ができた」ことは別である。

論文全体での役割:
- この文は、結果を過大評価せず、full-song generation の未解決性を認めている。

具体例・直感:
- KPI や構造指標が少し改善しても、人間らしい長期構造に達したとは限らない、という示唆である。

^sec03-17

### 第18文
sentence_id: sec03-18

> We suspect that the higher overall quality reported for the flat model arises from its fluency, which is often preferred by users, as it always generates in a forward direction.

日本語訳:
- flat model の overall quality がより高く報告されたのは、常に前向きに生成するため、その流暢さがユーザーに好まれたからだと著者らは推測している。

解説:
要点:
- flat model の O は 3.36 で、SFS の 3.14 より高い。
- 著者は、その理由を flat model の局所的 fluency に求めている。
- これは「構造的に良い」と「聴感上なめらかで良い」が一致しないことを示している。

論文全体での役割:
- この文は、flat model が一部評価で勝っている理由を解釈している。

具体例・直感:
- 構造条件に忠実でも、局所接続が不自然だと人間評価では高くならない可能性がある。

^sec03-18

### 第19文
sentence_id: sec03-19

> In terms of efficiency, our model achieves real-time generation at an average of 2.03 beat/second, about 10× faster than WholeSong, despite operating at twice the temporal resolution (1/8 beat vs. 1/4 beat).

日本語訳:
- 効率の面では、我々のモデルは平均 2.03 beat/second のリアルタイム生成を達成し、時間解像度が 2 倍細かい（1/8 beat 対 1/4 beat）にもかかわらず、WholeSong より約 10 倍高速である。

解説:
要点:
- SFS は 2.03 beat/sec、WholeSong は 0.197 beat/sec であり、速度差は約 10 倍である。
- しかも SFS はより細かい 1/8 beat 解像度で動いている。
- これは diffusion ではなく Transformer ベースで、selected context と compact global summary を使う設計の利点として読める。

論文全体での役割:
- この文は、SFS の効率面の強みを定量的に示している。

具体例・直感:
- 単に速いだけでなく、より高解像度で動いてなお速いことが強調点である。

^sec03-19

### 第20文
sentence_id: sec03-20

> This real-time capability enables streaming output to a user interface during generation, improving user experience in applications such as interactive composition and live performance.

日本語訳:
- このリアルタイム性によって、生成中にユーザーインターフェースへストリーミング出力でき、対話的作曲やライブパフォーマンスのような応用でユーザー体験を向上できる。

解説:
要点:
- 速度の意味は単なるベンチマーク上の数値ではなく、UI で逐次出力できることにある。
- これは論文全体が human-AI co-creation を重視していることと整合的である。

論文全体での役割:
- この文は、速度向上の応用上の意味を説明している。

具体例・直感:
- 待ち時間の長いオフライン生成ではなく、人と一緒に編集しながら進める用途に向く。

^sec03-20

### 第21文
sentence_id: sec03-21

> Despite the segment-level correspondence, we notice that the generated music sometimes lack smooth phrase-level transitions and progression across the full song.

日本語訳:
- セグメントレベルでの対応は取れていても、生成音楽はときどきフレーズレベルの滑らかな遷移や、曲全体にわたる進行を欠いていることがある。

解説:
要点:
- SFS は segment-level correspondence には強いが、phrase-level transition はまだ弱い。
- つまり、正しい segment をそれらしく作ることと、曲全体の語り口や流れを自然にすることは別問題である。

論文全体での役割:
- この文は、SFS の限界を最初に認める重要な記述である。

具体例・直感:
- `A, B, A, B` の対応はあっても、フレーズ間のつながりがぎこちないことがあるということだ。

^sec03-21

### 第22文
sentence_id: sec03-22

> The segments may appear thematically consistent yet loosely connected, without the natural buildup and flow that typically define sections such as the introduction, verse, chorus, and outro.

日本語訳:
- 各セグメントは主題的には一貫して見えるかもしれないが、互いの結びつきは弱く、通常イントロ、ヴァース、コーラス、アウトロを特徴づける自然な buildup と flow を欠いていることがある。

解説:
要点:
- segment factorization だけでは、section 間の役割差や展開のドラマまでは十分に扱えない可能性がある。
- `thematically consistent` であることと、全体として自然に展開することは同義ではない。

論文全体での役割:
- この文は、前文の限界をより具体的に説明している。

具体例・直感:
- イントロから A メロへ、A メロからサビへ、といった自然な盛り上がりや流れがまだ弱いということだ。

^sec03-22

### 第23文
sentence_id: sec03-23

> This suggests the need for a higher-level planning mechanism to guide how each phrase develops within the overall song form in future works.

日本語訳:
- これは、将来の研究において、各フレーズが曲全体の形式の中でどのように発展すべきかを導く、より高次の planning mechanism が必要であることを示唆している。

解説:
要点:
- 現状の SFS は、segment structure、seed/theme、selected context までは扱える。
- しかし、各 phrase が全体の中でどう発展するかを導く上位計画はまだ不足している。
- 著者自身が `higher-level planning mechanism` の必要性を認めている点は重要である。

論文全体での役割:
- この文は、Evaluation and Discussion 全体を、将来課題としての higher-level planning へ接続して締めくくっている。

具体例・直感:
- これは、segment conditioning だけでは足りず、さらに上位の plan が必要だという自己評価であり、あなたの研究テーマの意義を後押しする材料にもなる。

^sec03-23

## 全体の流れ

- 比較対象は、構造条件なしの flat model と、構造を扱う強い先行法 WholeSong の 2 つである。
- 客観評価では 45 曲を用い、短・中・長距離の Structureness Indicator を測って構造的一貫性を評価する。
- 主観評価では 16 サンプルと 44 人の参加者を用い、Overall quality と Adherence to seed を評価する。
- 結果として、SFS は WholeSong より seed adherence、overall quality、structureness でわずかに優れ、とくに long-range SI で差が出ている。
- ただし、実データとの差はまだ大きく、flat model の fluency が人間に好まれる側面もある。
- また、segment-level consistency はあっても phrase-level transition や buildup はまだ弱く、著者自身が higher-level planning mechanism の必要性を認めている。

### 研究上の観点

- SFS の利点が short より `long-range SI` に出ている点は、長期構造研究として筋が良い。
- `fluency` と `structure` は競合しうるので、構造指標の改善がそのまま人間評価へ直結するとは限らない。
- 著者自身が `higher-level planning` の必要性を明言していることは、plan-conditioned controllability を研究する立場にとって重要な後押しになる。

### SSM / novelty の位置づけ

- ここで `SI` が使われているからといって、SSM / novelty を一生懸命検討してきたことの意味が薄れるわけではまったくない。
- むしろこの論文を読むと、`長期構造をどう評価するか` 自体が依然として重要課題であり、あなたの SSM / novelty 系の検討はその課題に対してより踏み込んだ評価設計を与えていると読める。
- SFS 論文の評価は、大づかみに言えば `構造的一貫性を見る客観評価` と `seed adherence / overall quality を見る主観評価` である。
- それに対して、あなたは SSM、novelty、lag spectrum、short / mid / long の切り分け、toy example での挙動確認、`correct / shuffle / other_song` の cross-eval、Goodhart 的な failure mode の監査まで行っている。
- これは、単に「構造があるっぽいか」を見るのではなく、`構造評価そのもの` を研究対象として掘っている位置づけだといえる。
- SFS 論文自身も、segment-level では対応があっても phrase-level transition や buildup は弱く、higher-level planning が必要だと認めている。
- したがって本当に問うべきなのは、`本当に長期構造が出ているのか`、`局所的 fluency の見かけではないのか`、`metric hacking を起こしていないか` であり、まさにその先を詰めているのがあなたの SSM / novelty の仕事である。
- 位置づけとしては、SFS / WholeSong が `構造条件付き生成の方法研究` であるのに対し、あなたの MUS 向けの work は `構造評価・失敗分析・条件制御検証の研究` に近い。
- したがって、価値がなかったのではなく、`既存研究の評価がまだ粗いところを掘っている` と読むのが正確である。

### Higher-level planning とは何か

- `segment conditioning だけでは足りず、より高位の planning が必要` という記述は、segment conditioning の価値を否定しているわけではない。
- むしろ segment conditioning は十分に `高位の planning` であり、ただし planning にはさらに段階がある、と読むのが自然である。
- SFS も structure を start / end / label で与え、Left / Right / Seed / Ref を用いるかなり明示的な `segment-level planning` を行っている。
- それでも著者が不足を感じたのは、segment-level correspondence があっても、`smooth phrase-level transitions` や `buildup and flow` がまだ弱いからである。
- したがって、ここでいう `より高位の planning` は、「どの section がどこにあるか」だけでなく、「その section が曲全体の中でどんな役割を果たし、どう盛り上がり、どう次へつなぐか」まで決める層を指すと解釈できる。
- 段階として整理すると、`token / local continuation`、`segment / section layout planning`、`phrase-development planning`、`song-function / narrative planning` のように考えられる。
- この整理では、SFS の structure やあなたの SEC は `segment / section layout planning` に相当し、それ自体は十分に高位で重要な計画である。
- その上で、future work として示唆されているのは、同じ A でも `提示`、`変奏`、`密度増加`、`対比` のような section 間の役割や発展まで指定する、さらに上位の planning 層である。
- つまり、今のあなたの研究課題は `section-level plan は本当に generation を制御できるか` を示すことにあり、SFS が示唆する次の課題は `section 間の発展・つながり・ドラマまでどう制御するか` である。
- これは競合ではなく順番の違う問いであり、まず `segment-level plan が効いている` ことを示すあなたの研究はかなり筋が良い。
- 研究戦略としては、今の主張を `SEC による section-level controllability の定量検証` に置き、将来拡張として `phrase-function`、`tension-arc`、`motif-return` などを future work に置く整理が自然である。

### 一言でまとめると

- SFS は WholeSong より seed adherence と長距離構造維持で優れるが、実データとの差や phrase-level flow の弱さは残っており、次の課題として higher-level planning が必要だと著者自身が認めている。
