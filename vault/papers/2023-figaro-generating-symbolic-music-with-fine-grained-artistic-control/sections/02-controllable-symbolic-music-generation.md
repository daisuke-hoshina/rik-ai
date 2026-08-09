---
paper_id: paper-2023-figaro-generating-symbolic-music-with-fine-grained-artistic-control
section_id: controllable-symbolic-music-generation
section_order: 2
title: Controllable Symbolic Music Generation
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 33
created: 2026-04-18
updated: 2026-04-18
---

# Controllable Symbolic Music Generation

## 精読

### subsection 1

#### 第1文
sentence_id: sec02-subsection-1-01

> In the context of generative modelling, controllability is an important issue, as such models only become useful if the user is able to steer the generation process in a desired direction.

日本語訳:
生成モデリングの文脈において、制御可能性は重要な問題である。なぜなら、この種のモデルが実用的に役立つのは、利用者が生成過程を望ましい方向へ誘導できる場合に限られるからである。

解説:
要点:
生成モデルは、ユーザが望む条件に沿って出力を制御できるときに初めて実用価値が生まれるという前提を示している。

論文全体での役割:
本節の動機づけとして、可制御性（controllability）が議論の中心課題であることを明示する。

具体例・直感:
たとえば、毎回ランダムに音楽断片を出すだけでは使いにくく、「明るく軽やかな雰囲気にして」と指示したらそれに従える必要がある。

^sec02-subsection-1-01

#### 第2文
sentence_id: sec02-subsection-1-02

> This has recently been observed for text-to-image models and we intend to take a closer look at controllable music generation.

日本語訳:
これは最近、text-to-image（画像生成）モデルでも観測されており、我々は制御可能な音楽生成をより詳細に検討する意図である。

解説:
要点:
他分野（画像生成）で有効性が見えている制御の重要性を踏まえ、同様の問題設定を音楽生成に拡張することを宣言している。

論文全体での役割:
問題設定を音楽領域へ移し、本論文の主題（symbolic music generation）に焦点を絞る橋渡しをしている。

具体例・直感:
画像生成で「プロンプト制御」が広く使われるのと同様に、音楽生成でもメロディ、和声、リズムなどを意図的にコントロールしたいという発想を導入する。

^sec02-subsection-1-02

#### 第3文
sentence_id: sec02-subsection-1-03

> We identify two different levels of controllability: global and fine-grained control.

日本語訳:
我々は、制御可能性には二つの異なるレベルがあることを特定する。すなわち、グローバル制御ときめ細かい制御である。

解説:
要点:
制御性を種類で分解し、後続の手法比較を可能にする明確な枠組みを与えている。

論文全体での役割:
本論文の中核概念の定義段階で、評価軸としての二分法を提示している。

具体例・直感:
曲全体を通じた固定条件（例：ジャンル指定）はグローバル、拍ごとの音の有無や強さの指定はきめ細かい制御に該当する、と整理できる。

^sec02-subsection-1-03

#### 第4文
sentence_id: sec02-subsection-1-04

> Global conditioning, where the generation is guided by a constant set of attributes that do not change during the generation process, is the most prevalent form of control.

日本語訳:
生成中に変化しない一定の属性集合によって生成が導かれるグローバル条件付けは、最も一般的な制御形式である。

解説:
要点:
グローバル制御は、生成全体を通して固定される属性でモデルを導く方法であり、実際に最も普及している制御手法である。

論文全体での役割:
二分法のうち「global」の定義とその代表性を明示し、次に示される fine-grained 制御との比較準備を行う。

具体例・直感:
「BPM=120」「楽器編成=ピアノ」「曲の調性=C major」など開始時に一度決めた条件を最後まで保って生成するイメージ。

^sec02-subsection-1-04

#### 第5文
sentence_id: sec02-subsection-1-05

> Examples of global control include prompt-based conditioning (Payne, 2019) or conditional decoding of latent representations 1Online demonstration of FIGARO is available on Google Colab (https://tinyurl.com/28etxz27).

日本語訳:
グローバル制御の例としては、プロンプトに基づく条件付け（Payne, 2019）や潜在表現の条件付きデコードがある。FIGARO のオンラインデモは Google Colab（https://tinyurl.com/28etxz27）で利用できる。

解説:
要点:
楽曲全体を制御するための代表的手法として、プロンプト条件付けと潜在表現条件付きデコードが示され、実装デモへの導線も提示されている。

論文全体での役割:
本節の冒頭で、この研究の『全体をコントロールする』方針と実用公開情報を同時に示し、方法論の方向性を明確にする。

具体例・直感:
例えば「このような雰囲気で作って」といった高レベルの指示（プロンプト）を与えて曲全体を誘導したり、内部表現に追加情報を与えて後段のデコードを変えることで生成結果を変える、というイメージ。

^sec02-subsection-1-05

#### 第6文
sentence_id: sec02-subsection-1-06

> We recom- mend selecting a GPU environment for improved inference speed.

日本語訳:
推論速度を改善するために、GPU環境を選ぶことを推奨する。

解説:
要点:
モデルの推論実行では、CPUよりもGPUを用いることで速度が向上するため、環境選択が重要である。

論文全体での役割:
実験・利用の実行時ガイドとして、再現手順の現実的制約（計算資源）を示す記述。

具体例・直感:
同じ処理をCPUで行うと生成1回あたりの待ち時間が長くなりやすいが、GPUでは行列演算などが並列化されるため、同じ結果をより短時間で得られる。

^sec02-subsection-1-06

#### 第7文
sentence_id: sec02-subsection-1-07

> 2Code and model weights are available through GitHub (https://github.com/dvruette/figaro).

日本語訳:
コードとモデルの重みはGitHub（https://github.com/dvruette/figaro）を通じて入手可能である。

解説:
要点:
研究で用いた実装と学習済み重みを公開し、外部が直接再利用・再現できるようにしている。

論文全体での役割:
再現性・透明性を担保するための公開情報として、この論文成果を実験的に検証しやすくする役割。

具体例・直感:
読み手はこのURLからリポジトリを取得し、同じ設定でモデルを動かすことで、論文記述を自分で確かめられる。

^sec02-subsection-1-07

#### 第8文
sentence_id: sec02-subsection-1-08

> Published as a conference paper at ICLR 2023 Method Input Rep.

日本語訳:
ICLR 2023でカンファレンス論文として公開された。Method Input Rep.

解説:
要点:
この手法/記法はICLR 2023で掲載された研究として正式に位置づけられている。

論文全体での役割:
論文の公開先（査読付き会議）を示し、提示手法の信頼性・時期的文脈を与えるメタ情報。

具体例・直感:
どの時期の研究か、どの場で発表されたかが明示されることで、関連研究の比較や追従先（引用・実装比較）を行いやすくなる。

^sec02-subsection-1-08

#### 第9文
sentence_id: sec02-subsection-1-09

> Multi-Track Multi-Sig.

日本語訳:
Multi-Track Multi-Sig.

解説:
要点:
この節で扱う制御項目の1つとして、複数トラックをまたがる複合的な制御（複数シグナル条件）を指す。

論文全体での役割:
本節では制御可能性の軸を定義するラベルであり、FIGAROの比較項目の前提条件を示す。

具体例・直感:
ドラム、ベース、メロディといった複数トラックに対し、同時に独立した条件を与えて一体的に生成できるかを問う観点。

^sec02-subsection-1-09

#### 第10文
sentence_id: sec02-subsection-1-10

> Global Ctrl.

日本語訳:
Global Ctrl.

解説:
要点:
楽曲全体レベルの制御能力を示す項目で、シーケンス全体の高位条件を一括して扱えるかを表す。

論文全体での役割:
制御粒度の分類軸として、既存手法の制御能力を比較するためのカテゴリを提供する。

具体例・直感:
『曲調を暗めに』『テンポを速めに』といった、局所ではなく全体傾向を決める条件を指定できるイメージ。

^sec02-subsection-1-10

#### 第11文
sentence_id: sec02-subsection-1-11

> Fine-Grained Ctrl.

日本語訳:
Fine-Grained Ctrl.

解説:
要点:
音符単位や時刻単位など、より細かな時間・要素レベルで制御できる能力を示す。

論文全体での役割:
Global Ctrl. と対を成し、制御の精度を比較するためのもう1つの主要軸として機能する。

具体例・直感:
小節ごと、さらには個別イベントごとに音高・リズム・間隔などを指示しながら生成できる、ドラムロールの細かな指定に近い制御。

^sec02-subsection-1-11

#### 第12文
sentence_id: sec02-subsection-1-12

> MIDI-V AE Brunner et al. (2018)Pianoroll ✓ ✓ ✓ - MuseNet (Payne, 2019) MIDI-like ✓ ✓ (✓)3 - MMM (Ens & Pasquier, 2020) MIDI-like ✓ ✓ ✓ (✓)4 Choi et al. (2020) MIDI-like - ✓ ✓ (✓)5 MuseMorphose (Wu & Yang, 2021)REMI - - ✓ ✓ FIGARO (ours) REMI+ ✓ ✓ ✓ ✓ Table 1: Generative capability and controllability comparison between different methods proposed in the literature.

日本語訳:
MIDI-V AE Brunner et al. (2018)Pianoroll ✓ ✓ ✓ - MuseNet (Payne, 2019) MIDI-like ✓ ✓ (✓)3 - MMM (Ens & Pasquier, 2020) MIDI-like ✓ ✓ ✓ (✓)4 Choi et al. (2020) MIDI-like - ✓ ✓ (✓)5 MuseMorphose (Wu & Yang, 2021)REMI - - ✓ ✓ FIGARO (ours) REMI+ ✓ ✓ ✓ ✓ Table 1: Generative capability and controllability comparison between different methods proposed in the literature.

解説:
要点:
既存研究の音楽生成手法を、表現形式と制御能力の複数観点で整理し、本手法FIGAROが比較表で最も多くの能力を満たしていることを示す比較表である。

論文全体での役割:
本節の中核となる比較基盤として、先行研究との差別化（生成能力・可制御性の優位性）を一目で示す役割を担う。

具体例・直感:
表を見ると、従来法はトラック数や制御粒度で対応範囲が限定されるのに対し、FIGAROはGlobal/ Fine-Grained双方や多トラック構成を満たしており、用途が広いことが可視化される。

^sec02-subsection-1-12

#### 第13文
sentence_id: sec02-subsection-1-13

> We compare our method to other state-of-the-art symbolic music generation methods on modelling capability (can the model generate multi-track/multi-time-signature music?) and controllability (can the generation be controlled on a global/fine-grained level?).

日本語訳:
我々の手法を、他の最先端の記号的音楽生成手法と比較し、(1) モデルの表現能力（複数トラックや複数拍子の音楽を生成できるか）と、(2) 制御可能性（生成を大域的／細粒度で制御できるか）を評価する。

解説:
要点:
この手法は、生成品質の広さとユーザー制御の自由度の両面で比較されるべきものとして定義している。

論文全体での役割:
セクション冒頭で、評価軸を『モデリング能力』と『制御性』に明確に定め、以降の検討の基準を提示している。

具体例・直感:
良い曲を作るだけでなく、『どのような音楽をどの程度望みどおりに作れるか』も同時に見なければ実用的でない、というチェックリストを先に置いている。

^sec02-subsection-1-13

#### 第14文
sentence_id: sec02-subsection-1-14

> (Brunner et al., 2018).

日本語訳:
（Brunnerら、2018）

解説:
要点:
この文は比較対象または関連研究として Brunnerら（2018年）を参照している。

論文全体での役割:
先行研究への参照を示し、比較対象の系譜を読者に明示する役割を担う。

具体例・直感:
「この分野では既にこういう系統がある」という位置づけで、後で自分たちの位置を示すための参照点を置いている。

^sec02-subsection-1-14

#### 第15文
sentence_id: sec02-subsection-1-15

> Fine-grained control is achieved when the generation process can be guided at any point in time, i.e. if the control attributes can be arbitrarily varied over time.

日本語訳:
細粒度制御とは、生成過程の任意の時点で誘導が可能であること、すなわち制御属性を時間軸上で任意に変化させられることで実現される。

解説:
要点:
細粒度制御は『時間ごとに独立して条件を変えられるか』という定義で説明されている。

論文全体での役割:
制御性の概念を厳密化し、後続の手法比較で用いる用語の基準を定めている。

具体例・直感:
たとえば冒頭は静かなピアノ、サビだけフルバンドにするといった時系列の切り替えが許される設計が、これに該当する。

^sec02-subsection-1-15

#### 第16文
sentence_id: sec02-subsection-1-16

> Consider controlling what instruments are playing in the generated sequence as an example of global control in contrast to controlling what instruments are playing at any point in time as an example of fine-grained control.

日本語訳:
生成された系列でどの楽器が演奏するかを制御することは大域制御の例であり、時間ごとにどの楽器を再生させるかを制御することは細粒度制御の例である。

解説:
要点:
大域制御と細粒度制御の違いを、楽器選択という具体例で対比して示している。

論文全体での役割:
先ほどの定義を読者が直感的に理解できるように具体例で橋渡しし、以降の議論の解像度を揃える。

具体例・直感:
楽譜全体で『バイオリンを含めるか否か』を決めるのは大域制御、1小節目だけピアノ、2小節目からストリングスに変えるのは細粒度制御に相当する。

^sec02-subsection-1-16

#### 第17文
sentence_id: sec02-subsection-1-17

> Note that fine-grained control also implies global control, as global control can be achieved by fixing the control attributes to some constant value.

日本語訳:
細粒度制御はグローバル制御も含意する。なぜなら、グローバル制御は、制御属性をある一定値に固定することで実現できるからである。

解説:
要点:
細粒度制御は、個々の制御ポイントを操作できる性質であり、その属性を全時点で同一にすれば全体制御（グローバル制御）を同時に満たせる。

論文全体での役割:
この節で提案される制御力の階層を定義し、以降の評価軸として「全体制御」より強い条件を明確化する。

具体例・直感:
例えば小節ごとのテンポを自由に変えられるモデルがあれば、全小節を同じテンポに固定すれば“全曲一定テンポ”というグローバル条件も満たせる。

^sec02-subsection-1-17

#### 第18文
sentence_id: sec02-subsection-1-18

> Fine-grained control is therefore a strictly more powerful property and seemingly harder to obtain, as is highlighted in Table 1.

日本語訳:
したがって、細粒度制御は厳密により強力な性質であり、表1で示されるように達成がより難しいように見える。

解説:
要点:
同一条件下で、細粒度制御は単なるグローバル制御より高い自由度・難易度を要求する。

論文全体での役割:
本論文の課題設定を正当化し、なぜ制御性能の比較で細粒度制御を中心に扱うかを示す論拠を与える。

具体例・直感:
1本の音楽フレーズ全体の長さだけ指定するより、各拍の長さや各音符の属性を個別に指定するほうが再現条件が厳しく、学習・推論の難易度が上がるのに近い。

^sec02-subsection-1-18

### Related Work

#### 第1文
sentence_id: sec02-related-work-01

> The capabilities of symbolic music generative models have been steadily improving with many recent contributions (Huang et al., 2018; Payne, 2019; Huang & Yang, 2020; Hsiao et al., 2021; Wu et al., 2022).

日本語訳:
記号音楽生成モデルの能力は、近年の多くの研究（Huangら, 2018；Payne, 2019；Huang＆Yang, 2020；Hsiaoら, 2021；Wuら, 2022）により着実に向上してきた。

解説:
要点:
この分野は近年、質的に高品質な生成手法が多数提案されてきたことを示している。

論文全体での役割:
関連研究の流れを簡潔に示し、先行研究の発展段階を整理して本研究の差分（制御可能性）を位置付ける。

具体例・直感:
作曲補助のモデルが、以前より自然な音楽を作れるようになった「全体としての性能上昇」の流れを指している。

^sec02-related-work-01

#### 第2文
sentence_id: sec02-related-work-02

> This line of work focuses on improving the quality of generated samples but does not contribute substantially toward controllability.

日本語訳:
この流れの研究は、生成されたサンプルの品質向上に重点を置いており、制御可能性に対しては実質的な貢献をあまりしていない。

解説:
要点:
既存研究の主眼は“良い音を出すこと”であって、“望んだ条件で意図的に生成すること”には十分踏み込んでいない。

論文全体での役割:
本研究のギャップを明確化し、提案手法の独自性—制御性を重視した設計—への橋渡しを行う。

具体例・直感:
料理レシピで『美味しい』だけ最適化すると、材料の比率を指示通りに変えるといった調整は難しいのと同様、音楽生成でも“見た目の品質”最適化だけでは条件指定への追従は弱くなる。

^sec02-related-work-02

#### 第3文
sentence_id: sec02-related-work-03

> An exception to that is MuseNet (Payne, 2019), which allows some control through prompt-based conditioning with control tokens.

日本語訳:
ただし例外的に、MuseNet（Payne, 2019）は、プロンプトに基づく条件付けとコントロールトークンを用いて、ある程度生成を制御できる。

解説:
要点:
既存研究の中で、生成制御の観点から見ると、MuseNetは特別な例として言及される。

論文全体での役割:
Related Work内で、事前トークンを使った制御型生成が可能な既存手法を提示し、既存アプローチの一つの到達点を示す。論文全体では「制御可能性」を語る問題設定の入口として機能する。

具体例・直感:
楽曲の冒頭に『ジャズ、4小節で入り、ゆったり』といった指示用トークンを与えると、最初はそれに従って生成されるが、あくまで限定的な制御にとどまるタイプの方法です。

^sec02-related-work-03

#### 第4文
sentence_id: sec02-related-work-04

> Even still, prompt-based control is very limited, as control tokens are “forgotten” by the model once the generation advances beyond the initial context size.

日本語訳:
それでもなお、プロンプトベースの制御には大きな限界がある。なぜなら、生成が初期コンテキスト長を超えて進むと、モデルはコントロールトークンを『忘れてしまう』からである。

解説:
要点:
プロンプト方式は、長い生成列では初期条件の影響が薄れ、持続的な制御が難しいことを指摘している。

論文全体での役割:
関連研究の流れの課題を明確化し、本研究が後続で扱う制御手法（より持続的かつ構造的な制御）への動機付けを与える。論文全体では既存法の弱点を証明する証拠点になる。

具体例・直感:
例えると、曲の最初に『必ずピアノだけで』と指示しても、数十小節後にはモデルがその指示を忘れてドラムや他音色を混ぜはじめてしまう、という現象です。

^sec02-related-work-04

#### 第5文
sentence_id: sec02-related-work-05

> Another line of work focuses on finding ways of controlling the generation process.

日本語訳:
別の研究系譜は、生成過程そのものを制御する方法を見出すことに焦点を当てている。

解説:
要点:
制御を入力条件だけに頼るのではなく、逐次生成の内部処理を操作する方向性が存在することを示している。

論文全体での役割:
関連研究を「入力条件型」と「プロセス制御型」に分ける接続文として働き、後続で挙げるVAE等の手法を位置づける役割。論文全体では制御設計の多様性を示す中間整理。

具体例・直感:
楽譜生成を1拍ずつ作るたびに、次の音を決める前に『テンポを上げる』『ジャンルを維持する』といった制御信号を逐次注入するような方法です。

^sec02-related-work-05

#### 第6文
sentence_id: sec02-related-work-06

> V AE-based methods often achieve global control through latent conditioning vectors, enabling genre transfer (Brunner et al., 2018) capabilities or control over arousal (Tan & Herremans, 2020).

日本語訳:
VAEベースの手法はしばしば、潜在条件ベクトルによって全体的な制御を達成しており、ジャンル変換（Brunnerら, 2018）能力や覚醒度（arousal）制御（Tan & Herremans, 2020）を実現している。

解説:
要点:
潜在空間に条件情報を埋め込むことで、作品全体の属性（ジャンルや感情的覚醒度）を一括してコントロールできることを示す。

論文全体での役割:
関連研究として、プロンプト型の限界を補完する別系統の有効な制御手段を提示する。論文全体では、どの粒度（全体制御か局所制御か）の手法が必要かという設計選択の比較軸を与える。

具体例・直感:
曲全体に共通する『ジャンル』や『高揚感』の目印を1本の潜在ベクトルに圧縮し、それを固定すると、長い生成でも全体トーンがその方向にまとまって出力されやすくなります。

^sec02-related-work-06

#### 第7文
sentence_id: sec02-related-work-07

> Transformer auto- encoders have been used for melody conditioning (Huang et al., 2018; Choi et al., 2020) and encoding of musical style Choi et al. (2020).

日本語訳:
Transformerの自己符号化器は、旋律条件付け（Huangら, 2018; Choiら, 2020）や、音楽的スタイルの符号化（Choiら, 2020）に用いられてきた。

解説:
要点:
関連研究として、Transformer型AEが旋律条件やスタイル表現の扱いに既に使われていることを示している。

論文全体での役割:
本節の序盤で既存技術の到達点を整理し、提案手法の出発点を置く。

具体例・直感:
旋律やスタイルの情報を圧縮して潜在表現に入れ、後で生成条件として復元することで、音楽の内容や雰囲気を制御しようとする考え方。

^sec02-related-work-07

#### 第8文
sentence_id: sec02-related-work-08

> Ens & Pasquier (2020) present MMM which is capable of bar-level and track-level symbolic music inpainting.

日本語訳:
また、Ens と Pasquier（2020）は、小節レベルおよびトラックレベルのシンボリック音楽インペインティングを可能にするMMMを提示した。

解説:
要点:
MMMは、シンボリック音楽で欠損部分を文脈から埋める（inpainting）処理を、時間的なまとまり（小節）と編成要素（トラック）の双方で扱える。

論文全体での役割:
既存手法の制約付きながらの多様性を示し、音楽生成での局所補完タスクの有効性を示す。

具体例・直感:
音楽の一部が欠けた譜面の“穴埋め”問題に似ており、前後の和音やリズムを見て残りを推定するような問題設定を想定している。

^sec02-related-work-08

#### 第9文
sentence_id: sec02-related-work-09

> Finally, Wu & Yang (2021) introduce MuseMorphose for fine-grained attribute conditioning and latent space style editing.

日本語訳:
さらに、Wu と Yang（2021）は、細粒度の属性条件付けと潜在空間でのスタイル編集を行うMuseMorphoseを提案した。

解説:
要点:
属性（感情・テンポなど）を細かく指定し、潜在空間上で直接スタイル変更を行うことで制御可能な生成を目指した。

論文全体での役割:
本論文の「制御可能性」テーマに直結する先行研究として、目標設定の文脈を補強する。

具体例・直感:
生成結果をただ作るだけでなく、例えば「もっと落ち着いたテンション」「別の演奏者らしさ」に寄せるため、潜在ベクトルを方向付きに動かすイメージ。

^sec02-related-work-09

#### 第10文
sentence_id: sec02-related-work-10

> All of these approaches have some limitations that are highlighted in Table 1.

日本語訳:
これらのアプローチはいずれも、表1に示されるような限界を有する。

解説:
要点:
既存手法群には共通して欠点があり、一部の性能・柔軟性・制御粒度などに不足があることを明示している。

論文全体での役割:
関連研究の評価整理として、次節での提案手法の必要性（どこを改善するか）を明確化する接続句。

具体例・直感:
「うまくいく方法はあるが万能ではない」と表の比較軸で示し、各法の弱点を比較検討することで新手法の差別化ポイントを探る。

^sec02-related-work-10

#### 第11文
sentence_id: sec02-related-work-11

> Recent work tackling the problem of controllable generation is often either limited to single-track, single-time-signature music or to global control.

日本語訳:
制御可能な生成を扱う最近の研究の多くは、単一トラックかつ単一の拍子記号の音楽、またはグローバル制御のみに限定されていることが多い。

解説:
要点:
既存研究は、制御の対象や粒度に制約があり、楽曲全体を粗くしか操作できない。

論文全体での役割:
本稿の先行研究整理として、提案手法が扱うべき制御粒度・対象の未充足領域を明示する。

具体例・直感:
楽器が1本のみ、またはテンポやキーを曲全体で1回だけ変えるような操作は、フレーズごとの表情の違いを反映しづらい。

^sec02-related-work-11

#### 第12文
sentence_id: sec02-related-work-12

> Fine-grained control has been a topic of interest in the recent literature (Choi et al., 2020; Wu & Yang, 2021; Di et al., 2021; Ferreira & Whitehead, 2021) and is an essential property when considering user-directed applications.

日本語訳:
細粒度制御は近年の文献（Choiら, 2020; Wu & Yang, 2021; Diら, 2021; Ferreira & Whitehead, 2021）でも注目されており、ユーザー主導の応用を考える際には本質的に重要な性質である。

解説:
要点:
細かい単位での制御は、研究上も実用上も重要テーマとして認識されている。

論文全体での役割:
本節での主張（本研究の方向性は妥当かつ必要）を既存研究から支持し、問題設定の妥当性を高める。

具体例・直感:
ユーザーが「この小節だけ弱めに」「ここだけ装飾を増やして」と指示できる能力があると、実用的な作曲支援に近づく。

^sec02-related-work-12

#### 第13文
sentence_id: sec02-related-work-13

> In essence, fine-grained control is necessary to allow control over salient features in the generation, as saliency in music at least partly lies in how it changes over time.

日本語訳:
本質的に、細粒度制御は生成における重要な特徴を操作できるようにするために必要である。なぜなら、音楽における重要性（顕著性）は少なくとも一部、時間的にどのように変化するかに依存するからである。

解説:
要点:
音楽の良さは時間変化を含むため、時間局所的な制御が求められる。

論文全体での役割:
関連研究の説明から、細粒度制御が理論的に必要になる理由を与え、本稿のコントロール設計の根拠を強化する。

具体例・直感:
同じ音量・同じ和音がずっと続くより、徐々に音量が上がる・リズムが変化する方が印象が大きく変わるのと同じ。

^sec02-related-work-13

#### 第14文
sentence_id: sec02-related-work-14

> In addition, salient features may be impossible or prohibitively expensive to quantify directly (Choi et al., 2020; Ferreira & Whitehead, 2021), emphasizing the need for un-or self-supervised fine-grained control.

日本語訳:
さらに、重要な特徴は直接定量化が不可能であるか、あるいはコストが極めて高くなることがある（Choiら, 2020; Ferreira & Whitehead, 2021）。このことは、教師なし／自己教師ありの細粒度制御の必要性をさらに強調する。

解説:
要点:
重要特徴は明示ラベル化しづらく、コスト面でも厳しいため、ラベル依存しない制御手法が必要。

論文全体での役割:
本研究の方法論的選択（未監督/自己教師あり志向）を正当化し、既存アプローチの限界を補完する位置づけを示す。

具体例・直感:
「躍動感」「緊張感」などを毎拍数値化して正解を付けるのは現実的でなく、代わりにモデルがデータの構造から学んだ表現を使って部分的制御を実現する方が現実的。

^sec02-related-work-14

#### 第15文
sentence_id: sec02-related-work-15

> Our proposed method provides both global and fine-grained control through description-to-sequence learning.

日本語訳:
我々の提案手法は、description-to-sequence 学習を通して、全体レベルの制御と細粒度の制御の両方を可能にする。

解説:
要点:
この文は、記述から系列を生成する学習枠組みにより、音楽生成において大枠の方向付けと局所的な操作を同時に行える制御性を持つことを主張している。

論文全体での役割:
この節では既存研究との違いを示す位置づけで、提案法が従来の「高レベル制御重視」または「低レベル制御重視」の一方に偏らない、より実用的な操作者ブルーを持つことを強調する。

具体例・直感:
例えば「バロック風・荘厳な雰囲気」といった全体指示で曲の方向性を決めつつ、「4小節目を静かに」「最後をクレッシェンドで終える」といった部分指定も同時に反映できる、というイメージである。

^sec02-related-work-15

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
