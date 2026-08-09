---
paper_id: paper-2022-museformer
created: 2026-04-18
updated: 2026-04-18
---

# Insights

## Insights

### Museformer と自分の研究の関係

- Museformer は、自分の論文を否定する論文ではなく、むしろ「次にどの方向へ進むべきか」を補強する論文として読める。
- 自分の論文では、prefix-only conditioning の下で MLE、DPO、continued MLE のどれでも robust な variant-specific controllability が立たず、Diagnosis II でも prefix sensitivity は schedule token 近傍では見えるが、全体生成にはほぼ効かず、4-7 bars で急速に減衰し、per-bar SEC reinjection でも回復しないことを示している。
- Museformer はまさに、「高レベル構造を generation 中に再アクセスしやすくする」側の発想に属する。ただし、schedule control そのものを解いているわけではない。

### MLE-base / weighted / aux を Museformer の観点で見ると

- 自分の 3 系統は、いずれも GPT-2 backbone を変えずに、SEC schedule をより明示的な supervision にしようとした minimal extension である。
- MLE-weighted は SEC boundary token と section change 後の最初の bar に重みを載せ、MLE-aux は「今どの section を生成しているか」を追跡させる補助 head を足している。
- Museformer の観点から見ると、これらは全部「prefix-only の同じ conditioning path の上で、学習信号だけを少し強くしたもの」であり、late musical content が schedule や schedule-relevant past content に再アクセスする経路そのものは増やしていない。
- この意味で、3 つの違いは重要だが、Museformer 的には全部 objective-side / supervision-side の工夫であって、architectural re-access ではないと整理できる。

### Negative result が意味すること

- Diagnosis I では、MLE baseline の cross-evaluation matrix は flat で、DPO も preference learning 自体は成立しているのに、variant identification は依然としてほぼ chance 付近にとどまる。
- Diagnosis II では、schedule token 近傍では感度があるのに、生成全体にはほぼ効かず、prefix perturbation でも schedule 変更の効果は sampling noise より小さく、teacher-forced sensitivity では half-life 4-7 bars、per-bar SEC reinjection でも改善はほぼ出ない。
- これは単なる「prefix が遠すぎる」だけではなく、SEC-to-content coupling 自体が弱いことを示している。
- Museformer から見ると、この結果はかなり自然である。Museformer 論文は、長期構造には structure-related bars への direct token-level access と other bars の summary-based access が必要だと主張し、summary だけでは coherent music が作れないと ablation で示しているからである。
- 要するに、自分の結果は「prefix-only schedule supervision だけでは late content が構造情報へ届かない」であり、Museformer は「長期構造には generation 中の再アクセス経路が必要」と言っている。両者は整合的である。

### Museformer から学べること

- いちばん大きい教訓は、構造制御では「条件を渡すこと」と「generation 中に再アクセスできること」は別だという点である。
- Museformer は、各 token が structure-related bars の生トークンを直接見て、その他の bars は summary token だけ見るという FC-Attention を導入し、structure-related bars は training data の bar-pair similarity から 1, 2, 4, 8, 12, 16, 24, 32 bars back を選んでいる。
- つまり Museformer の発想は、「今の bar を作るとき、どの過去 content を見に行かせるかを architecture に埋め込む」ことにある。
- 自分の prefix-only setup では、model は prefix の SEC plan を覚え、今どの section かを把握し、どの past musical content が relevant かを見つけ、それを note-level content に落とすという複数段階を、ほぼ generic self-attention に任せている。
- Museformer はこのうち「どの過去 content を見に行くか」を architecture 側で肩代わりしている。そこが決定的に違う。

### ただし Museformer は同じ課題を解いていない

- Museformer は manual control を受けないし、著者自身が reliability と controllability は今後の課題だと書いている。
- 評価も PPL、SE、human listening であり、自分のような correct / block_shuffle / other_song の 3 x 3 variant-specific controllability を測ってはいない。
- したがって、Museformer は controllability 論文ではなく、structure-friendly architecture 論文と見るのが正確である。
- 自分の論文は逆に、explicit schedule control がなぜ立たないのかを診断する論文であり、役割が違う。

### Museformer 的 backbone を入れたらどうなりそうか

- as-published Museformer には external SEC schedule がなく、manual control もないので、自分の Diagnosis I / II をそのまま当てることはできない。
- ただし、GPT-2 の代わりに Museformer 的 backbone を入れ、なおかつ prefix-only SEC conditioning をやるという仮想実験を考えると、absolute structure quality は上がるが、variant-specific controllability はそれだけでは十分に立たない可能性が高い。
- 理由は、Museformer が強いのは past musical content への re-access であって、future section plan への re-access ではないからである。
- もし schedule prefix が early bars の content を多少変えられれば、その差を later bars が past content 経由で再利用できるので、GPT-2 baseline よりは cross-variant 差が出る可能性はある。
- ただし、その最初の一歩、つまり SEC prefix が early musical content を本当に変えるかは依然として別問題であり、そこが弱ければ diagonal dominance は大きくは出ないはずである。

### なぜこの予想になるのか

- ここで分けるべきなのは、future section plan と past musical content である。future section plan は「bar 40 は A であるべき」のような抽象的な予定表であり、past musical content は bars 1-39 ですでに実際に生成された音符、和音、リズムである。
- prefix-only GPT-2 では、bar 40 を出すときに、まず遠い prefix を思い出して「今は A のはず」と判断し、そのうえで過去のどの bars を再利用すべきかを探し、最後にそれを note-level content に落とさないといけない。
- 自分の Diagnosis II が示しているのは、この最初の段階、つまり prefix から「今は A だ」と長く保つこと自体が苦しいということである。schedule token 近傍では感度があっても、overall generation への影響は小さく、half-life は 4-7 bars で急減衰し、reinjection でもほぼ回復しない。
- Museformer が助けるのは、このうち「どの過去 content を見に行くか」の部分である。bar 40 を作るときに、bar 39, 38, 36, 32, 28, 24, 16, 8 のような structure-related previous bars を architecture 上かなり見やすくしている。
- ただし Museformer は、future schedule slot に cross-attend する model ではない。著者自身も、Museformer は manual control を受けず、expected way で毎回 well-structured にできるわけではないと認めている。
- したがって Museformer は、「bar 40 は A であるべき」という plan を読み直す model ではなく、「bar 40 を作るなら、過去の似た bar を見に行け」という model である。
- ここから、prefix-only SEC を Museformer 的 backbone に載せても、prefix が early bars を少し変えられれば、その差を later bars に relay する助けにはなるが、prefix 自体が early content をほとんど変えられないなら、Museformer でも増幅できるものがない、という見立てになる。
- 言い換えると、Museformer が強いのは early content -> later content の伝播であって、prefix -> early content の結合そのものではない。だから absolute structure quality は上がりやすいが、variant-specific controllability はそれだけでは十分に立たないと予想される。

### 取り入れるべき設計原理

- Museformer から取り入れるべきなのは、fine / coarse そのものより、「高レベル構造を generation 中に再アクセスさせる」という原理である。
- 本命は、schedule memory を generation 中に毎 bar 再アクセスできるようにすること、つまり prefix に一回置くだけでなく、各 current bar が自分の target section slot へ直接アクセスできるようにすることだと考えられる。
- 次に、past musical content への re-access を plan-aware にすること、つまり fixed offsets ではなく same-SEC past bars や schedule-aligned anchor bars に寄せる方向が自然である。
- 最後に、training signal も counterfactual にする必要がある。自分の MLE-weighted / aux は同じ prompt / same continuation の world で学んでいるが、次は architectural re-access と counterfactual supervision の組み合わせが筋がよい。

### architectural re-access × counterfactual supervision を具体的に言うと

- same prompt / same continuation の world とは、学習サンプルが基本的に「正しい SEC schedule prefix + その曲の実際の continuation」だけで構成されている状態である。たとえば prompt が `A A B A` なら、model はその prompt に対応した正解 continuation だけを見る。
- この設定では、model は「この continuation はこの prompt と一致している」は学べるが、「この continuation は別の prompt とは一致しない」は学ばない。したがって、prompt を本気で使わなくても、局所 token の続きをうまく出すだけで loss をかなり下げられてしまう。
- MLE-weighted は section 境界や切り替わり直後を目立たせ、MLE-aux は現在 section を追跡させるが、どちらも依然として正しい prompt 付きの正しい continuation だけを見ている。この意味で、prompt-content coupling を対比的に学ばせてはいない。
- counterfactual supervision はここを変える。たとえば正しい prompt `A A B A` に対して、壊した prompt `A B B A` や `A A A A` を作り、「この music は prompt と match するか」を判定させたり、correct prompt の下の尤度は高く、counterfactual prompt の下の尤度は低くなるように margin を課したりする。
- こうすると model は、prompt を無視すると損をする。局所 token だけ見て continuation を当てるだけでは足りず、「prompt が違えば continuation との整合も変わるべきだ」と学習できる。
- ただし、counterfactual supervision だけでは、64 bars 先までその情報を保って必要なときに取り出せるとは限らない。ここで必要になるのが architectural re-access である。
- architectural re-access は、各 current bar が schedule prefix 全体、あるいは自分に対応する target SEC slot、あるいは same-SEC past bars に直接アクセスできるようにする設計である。これは「prompt を使いたくても遠すぎて使えない」問題への対策である。
- 逆に、re-access path だけあっても、「schedule を見たら実際に content を変えろ」という学習信号が弱ければ、その経路を活かさない可能性がある。
- したがって、自分の setting では、counterfactual supervision で prompt-content coupling を強め、architectural re-access で late bars でも schedule や schedule-relevant content に届くようにする、という両方が必要そうだと整理できる。
- SEC schedule に引きつけて言えば、次の一歩は「prompt を無視すると損する学習信号」と「generation の後半でも prompt と relevant past content に届く経路」を同時に入れること、つまり architectural re-access × counterfactual supervision である。

### 一番短い結論

- 自分の MLE-base / weighted / aux は「同じ弱い path に、もっと勉強させる」系であり、Museformer は「そもそも generation 中にどこへ見に行けるかを変える」系である。
- だから自分の negative result は、Museformer を読むとむしろ自然に見える。
- そして次の一歩は、prefix を強くすることではなく、schedule と schedule-relevant past content への re-access path を architecture に持たせることである。
