---
paper_id: paper-2025-segment-factorized-full-song-generation-on-symbolic-piano-music
created: 2026-04-18
updated: 2026-04-18
---

# Insights

## Insights

### 総評

- この論文は、構造条件付き full-song generation の方法論としてはかなり参考になるが、自分の研究を置き換える論文ではない。
- SFS は「与えられた構造と seed から、どう曲全体を生成するか」に主眼があり、segment factorization、選択的文脈参照、高速化、共創 UI を前面に出している。
- 一方で自分の中心は、`SEC plan が本当に効いているか`、つまり `plan adherence / controllability / 評価の健全性` をどう検証するかにある。
- しかも SFS 自身が、segment-level 対応はあっても phrase-level transition や progression はまだ弱く、より高位の planning が必要だと認めている。

### 学べる点

- 問題設定の切り方がうまい。full-song generation の難しさを「長い系列を効率よく生成すること」と「曲全体の構造的一貫性を保つこと」の二重課題として明示している。
- 人間の作曲は完全自己回帰ではなく、必要な文脈だけを見る、という直感を方法設計の導入に使っている。
- 構造条件の持ち方を明示化している。structure を `start / end / label` の変数として持ち、`Left / Right / Seed / Ref` の役割分担まで書いているので、論文の見通しが非常によい。
- 結果の書き方が誠実である。WholeSong より少し良く、速度も大きく改善したと述べつつ、実データとの差や flat model の fluency の強さも認めている。
- 限界の切り分け方が参考になる。`segment-level で何ができて、phrase-level で何がまだ足りないか` をはっきり分けている。

### 違う点

- 一番大きな違いは研究の主目的である。SFS は生成モデル論文であり、「与えられた構造と seed から、どのように full song を生成するか」が中心である。
- 自分の研究の中心は、「明示 plan が本当に生成構造を制御しているか」「その controllability をどう健全に測るか」であり、生成器の新アーキテクチャそのものより評価設計と因果的検証に重心がある。
- plan の粒度と扱い方も少し異なる。SFS は segment `start / end / label` と seed を持つかなり構造明示的な条件を使い、`Ref` のような同ラベル参照まで設計に入っている。
- 自分の SEC plan も section-level planning という意味では近いが、現時点では motif / theme より `section schedule` とその adherence が中心である。
- 評価の深さも違う。SFS の客観評価は SI、主観評価は Overall Quality と Adherence to Seed だが、自分は SSM / novelty / lag spectrum / cross-eval / correct-shuffle-other の負例設計まで扱っている。
- UI と human-AI co-creation の比重も異なる。SFS は Web アプリと共創ワークフローをかなり重視しているが、自分の MUS 文脈では主眼は構造評価と controllability の科学である。

### 引用すべき点

- 導入の問題設定は引用価値が高い。`full-song generation は、長い系列を効率よく生成しつつ、曲全体の構造的一貫性を保つ必要があるため難しい` という定式化は、そのまま導入に使いやすい。
- 人間作曲との対応づけも使いやすい。`人間は完全に左から右へ作るのではなく、必要な文脈だけを見ながら section を書く` という説明は、plan-conditioned generation の正当化に強い。
- WholeSong から SFS への流れも related work の軸として有用である。WholeSong は coarse-to-fine hierarchical approach と selective autoregressive conditioning で global structure を扱おうとし、SFS は segment factorization と structurally relevant context でそれを改良する。
- 一番重要なのは限界と future work である。SFS は `segment-level correspondence はあっても、phrase-level transitions や progression が不足することがある`、`higher-level planning mechanism が必要` と述べている。
- この最後の点は、`section-level plan だけでは十分でない可能性` と、`それでもまず section-level controllability を確立する価値` の両方を支える引用になる。

### 自分の論文での置き方

- WholeSong / SFS は、構造条件付き full-song generation の方法論研究として置くのが自然である。
- これに対して自分の研究は、明示的な section plan が生成結果の構造に本当に反映されるかを、SSM・novelty・lag 系指標と負例設計を用いて検証する評価・制御研究として位置づけられる。
- この置き方なら、SFS から学ぶものは大きい一方で、自分の独自性は消えない。
- むしろ SFS がまだ粗い SI と user study にとどまっているところに対し、自分はより厳密な構造評価と controllability 検証を持ち込んでいる、と言える。
