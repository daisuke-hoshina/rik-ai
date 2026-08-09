---
paper_id: paper-2021-musemorphose
section_id: technical-background
section_order: 2
title: Technical Background
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 50
created: 2026-04-18
updated: 2026-04-18
---

# Technical Background

## 精読

### 第1文
sentence_id: sec02-01

> A.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-01

### 第2文
sentence_id: sec02-02

> Event-based Representation for Music To facilitate the modeling of music with neural sequence models, an important pre-processing step is to tokenize a musical piece X into a sequence of events, i.e., X = {x1,x 2,...,x T}, where T is the length of the music in the resulting event-based representation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-02

### 第3文
sentence_id: sec02-03

> Such tokenization process can be done straightforward with music in the symbolic format of MIDI.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-03

### 第4文
sentence_id: sec02-04

> A MIDI file stores a musical piece’s tempo (in beats per minute, or bpm), time signature (e.g., 3/4, 4/4, 6/8, etc.), as well as each note’s onset and release timestamps and velocity (i.e., loudness).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-04

### 第5文
sentence_id: sec02-05

> Multiple tracks can also be included for pieces with more than one playing instruments.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-05

### 第6文
sentence_id: sec02-06

> There exist several ways to represent symbolic music as token sequences [6], [11].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-06

### 第7文
sentence_id: sec02-07

> The representations adopted in our work are based on Revamped MIDI-derived events (REMI) [7].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-07

### 第8文
sentence_id: sec02-08

> It incorporated the intrinsic units of time in music, i.e., bars and beats, the former of which naturally define the segments to impose conditions.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-08

### 第9文
sentence_id: sec02-09

> In REMI, a musical piece is represented as a sequence with the following types of tokens: • BAR and SUB-B EAT (1∼16, denoting the time within a bar, in quarter beat, i.e., 16 th note, increments) events denote the progression of time. • TEMPO events explicitly set the pace (in beats per minute, or bpm) the music should be played at. • PITCH, VELOCITY, and DURATION events, which always co-occur at each note’s onset, marks the pitch, loudness (in 32 levels), and duration (in 16 th note increments) of a note.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-09

### 第10文
sentence_id: sec02-10

> The authors of REMI also suggested using rule-based chord recognition algorithms to add CHORD events, e.g., CMAJ, G7, to inform the sequence model of local harmonic characteristics of the music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-10

### 第11文
sentence_id: sec02-11

> To suit our use cases, we introduce some modifications to REMI, as explained in Sections 3 and 4.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-11

### 第12文
sentence_id: sec02-12

> B.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-12

### 第13文
sentence_id: sec02-13

> Transformers In general, a Transformer operates on an input sequence X ={x1,...,x T}.7 A token xt in the input sequence first becomes a token embedding xt∈ Rd, where d is the model’s hidden state dimension.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-13

### 第14文
sentence_id: sec02-14

> Then, xt goes through the core of the Transformer—a series of L (self-)attention modules sharing the same architecture.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-14

### 第15文
sentence_id: sec02-15

> An attention module 8 can be further divided into a multi-head attention (MHA) [12] sub-module, and a position-wise feedforward net (FFN) sub-module.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-15

### 第16文
sentence_id: sec02-16

> Suppose xt 7Combinations of Transformers operating on multiple sequences are also often seen.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-16

### 第17文
sentence_id: sec02-17

> 8It is also often called a (self-)attention layer.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-17

### 第18文
sentence_id: sec02-18

> However, we use the term module here for it actually involves multiple layers of operations. has passed l− 1 such attention modules to produce the hidden statehl−1 t ∈ Rd, the operations that take place in the next (i.e., l th) attention module can be summarized as follows: sl t = LayerNorm(hl−1 t + MHA(hl−1 t |Hl−1)) (1) hl t = LayerNorm(sl t + FFN(sl t)), (2) where Hl−1 = [hl−1 1,..., hl−1 T ]⊤∈ RT×d, and sl t,hl t∈ Rd.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-18

### 第19文
sentence_id: sec02-19

> The presence of residual connections [35] and layer normaliza- tion (LayerNorm) [36] ensures that gradients back-propagate smoothly into the network.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-19

### 第20文
sentence_id: sec02-20

> The MHA sub-module is the key component for each timestep to gather information from the entire sequence.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-20

### 第21文
sentence_id: sec02-21

> In MHA, first, the query, key, and value matrices (Ql,Kl,V l∈ RT×d) are produced: Ql =Hl−1Wl Q Kl =Hl−1Wl K Vl =Hl−1Wl V, (3) where Wl Q,W l K,W l V ∈ Rd×d are learnable weights.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-21

### 第22文
sentence_id: sec02-22

> Ql is further split into M heads [Ql,1,...,Q l,M ], where Ql,m ∈ RT× d M,∀m∈{ 1,...,M }, and so are Kl and Vl.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-22

### 第23文
sentence_id: sec02-23

> Then, the dot-product attention is performed in a per-head fashion: Attl,m = softmax(Ql,mKl,m⊤ √ d/M )Vl,m (4) where Attl,m∈ RT× d M.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-23

### 第24文
sentence_id: sec02-24

> Causal (lower-triangular) masking is applied before softmax in autoregressive sequence modeling tasks.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-24

### 第25文
sentence_id: sec02-25

> The attention outputs (i.e., Attl,1,..., Attl,M ) are then concatenated and linearly transformed by learnable weights Wl O∈ Rd×d, thereby concluding the the MHA sub-module.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-25

### 第26文
sentence_id: sec02-26

> However, the mechanism above is permutation-invariant, which is clearly not a desirable property for sequence models.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-26

### 第27文
sentence_id: sec02-27

> This issue can be addressed by adding a positional encoding to the input token embeddings, i.e., xt =xt + pos(t), where pos(t) can either be fixed sinusoidal waves [12], or learnable embeddings [29].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-27

### 第28文
sentence_id: sec02-28

> More sophisticated methods which inform the model of the relative positions between all pairs of tokens have also been invented [37]–[40].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-28

### 第29文
sentence_id: sec02-29

> Due to attention’s quadratic memory complexity it is often impossible for Transformers to take sequences with over 2 ∼3k tokens, leading to the context fragmentation issue.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-29

### 第30文
sentence_id: sec02-30

> To resolve this, Transformer-XL [19] leveraged segment-level recurrence and hidden states cache to allow tokens in the current segment to refer to those in the preceding segment.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-30

### 第31文
sentence_id: sec02-31

> Algorithms to estimate attention under linear complexity have also been proposed recently [41], [42].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-31

### 第32文
sentence_id: sec02-32

> C.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-32

### 第33文
sentence_id: sec02-33

> Variational Autoencoders (VAE) V AEs [13] are based on the hypothesis that generative processes follow p(x) = p(x|z)p(z), where p(z) is the prior of some intermediate-level latent variable z.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-33

### 第34文
sentence_id: sec02-34

> It has been shown that generative modeling can be achieved through maximizing: LELBO = Ez∼qφ(z|x) logpθ(x|z)−DKL(qφ(z|x)∥p(z)), (5) where DKL denotes KL divergence, and qφ(z|x) is the estimated posterior distribution emitted by the encoder (pa- rameterized by φ), while pθ(x|z) is the likelihood modeled by the decoder (parameterized by θ).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-34

### 第35文
sentence_id: sec02-35

> It is often called the IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 4 evidence lower bound (ELBO) objective since it can be proved that:−LELBO≤ logp(x).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-35

### 第36文
sentence_id: sec02-36

> For simplicity, we typically restrict qφ(z|x) to isotropic gaussians N (µ, diag(σ2)), and have the encoder emit the mean and standard deviation of z, i.e., µ,σ ∈ Rdim(z).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-36

### 第37文
sentence_id: sec02-37

> The prior distribution p(z) is often set to be isotropic standard gaussian N (0,I ).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-37

### 第38文
sentence_id: sec02-38

> For practical considerations, β-V AE [43] proposed that we may adjust the weight on the KL term of the V AE objective with an additional hyperparameter β.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-38

### 第39文
sentence_id: sec02-39

> Though using β̸= 1 deviates from optimizing ELBO, it grants practitioners the freedom to trade off reconstruction accuracy for a smoother latent space and better feature disentanglement (by opting for β >1).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-39

### 第40文
sentence_id: sec02-40

> It is worth mentioning that, in musical applications, β is often set to 0.1∼0.2 [11], [22], [23].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-40

### 第41文
sentence_id: sec02-41

> In the literature, it has been repeatedly mentioned that V AEs suffer from the posterior collapse problem [44]–[46], in which case the estimated posterior qφ(z|x) fully collapses onto the prior p(z), leading to an information-less latent space.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-41

### 第42文
sentence_id: sec02-42

> The problem is especially severe when the decoder is powerful, or when the decoding is autoregressive, where previous tokens in the sequence reveal strong information.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-42

### 第43文
sentence_id: sec02-43

> Numerous methods have been proposed to tackle this problem, either by tweaking the training objective [47], [48] or slightly modifying the model architecture [46].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-43

### 第44文
sentence_id: sec02-44

> Kingma et al. [47] introduced a hyperparameter λ to the V AE objective to ensure that each latent dimension may store λ nats (1 nat ≈ 1.44 bits) of information without being penalized by the KL term.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-44

### 第45文
sentence_id: sec02-45

> Cyclical KL annealing [48] periodically adjustsβ (i.e., weight on the KL term) during training.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-45

### 第46文
sentence_id: sec02-46

> Empirical evidence have shown that this simple technique benefited downstream tasks such as language modeling and text classification.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-46

### 第47文
sentence_id: sec02-47

> Skip-VAE [46], on the other hand, addressed posterior collapse with slight architectural changes to the model.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-47

### 第48文
sentence_id: sec02-48

> In Skip-V AEs, the latent condition z is fed to all layers and timesteps instead of just the initial ones.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-48

### 第49文
sentence_id: sec02-49

> Theoretically and empirically, it was shown that Skip-V AEs increases the mutual information between input x and the estimated latent condition z.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-49

### 第50文
sentence_id: sec02-50

> In our work, we take advantage of all of the techniques above to facilitate the training of our Transformer-based V AE.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec02-50

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
