---
paper_id: paper-2021-musemorphose
section_id: conditioning-transformer-decoders-at-the
section_order: 3
title: Conditioning Transformer Decoders At The
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 126
created: 2026-04-18
updated: 2026-04-18
---

# Conditioning Transformer Decoders At The

## 精読

### 第1文
sentence_id: sec03-01

> SEGMENT LEVEL This section sets aside latent variable models first, and focuses on conditioning an autoregressive Transformer decoder with a series of pre-given, time-varying conditions c1,...,c K, which are continuous vectors each belonging to a pre-defined, non-overlapping segment of the target sequence.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-01

### 第2文
sentence_id: sec03-02

> We propose three mechanisms, namely, pre-attention, in-attention, and post- attention conditioning, to approach this problem.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-02

### 第3文
sentence_id: sec03-03

> Experiments demonstrate that, in terms of offering tight control, in-attention surpasses the other two, as well as a baseline mechanism that is slightly tweaked from Optimus [33].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-03

### 第4文
sentence_id: sec03-04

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

^sec03-04

### 第5文
sentence_id: sec03-05

> Problem Formulation Under typical settings, Transformer decoders [12] are em- ployed for autoregressive generative modeling of sequences: p(xt|x<t), (6) where xt is the element of a sequence to predict at timestep t, and x<t is all the (given) preceding elements of the sequence.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-05

### 第6文
sentence_id: sec03-06

> Once a model is trained, the model can generate new sequences autoregressively, i.e., one new element at a time based on all previously generated elements [28].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-06

### 第7文
sentence_id: sec03-07

> The unconditional type of generation associated with Eq. (6), however, does not offer control mechanisms to guide the generation process of the Transformer.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-07

### 第8文
sentence_id: sec03-08

> One alternative is to consider a conditional scenario where the model is informed of a global condition c for the entire sequence to generate, as used by, for example, the CTRL model for text [49] or the MuseNet model for music [16]: p(xt|x<t,c ).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-08

### 第9文
sentence_id: sec03-09

> (7) When the target sequence length is long, it may be beneficial to extend Eq. (7) by using instead a sequence of conditions c1,c 2,...,c K, each belonging to different parts of the sequence, to offer fine-grained control through: p(xt|x<t; c1,c 2,...,c K).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-09

### 第10文
sentence_id: sec03-10

> (8) This can be implemented, for example, by treating repre- sentations of c1,c 2,...,c K as additional memory for the Transformer decoder to attend to, which can be achieved with minimal modifications to [33].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-10

### 第11文
sentence_id: sec03-11

> In this paper, we particularly address the case where the target sequences can be, by nature, divided into multiple meaningful, non-overlapping segments, such as sentences in a text article, or bars (measures) in a musical piece.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-11

### 第12文
sentence_id: sec03-12

> That is to say, for sequences with K segments, each timestep index t∈ [1,T ] belongs to one of the K sets of indices I1,I 2,...,I K, where Ik∩Ik′ = ∅ for k̸=k′ and⋃K k=1Ik = [1,T ].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-12

### 第13文
sentence_id: sec03-13

> Thus, we can provide the generative model with each segment-level condition ck during the corresponding time interval Ik, leading to: p(xt|x<t; ck), for t∈Ik.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-13

### 第14文
sentence_id: sec03-14

> (9) This conditional generation task is different from the one outlined in Eq. (8) in that we know specifically which condition (among the K conditions) is in force at each timestep.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-14

### 第15文
sentence_id: sec03-15

> The segment-level condition ck may manifest itself as a sentence embedding in text, or a bar-level embedding in music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-15

### 第16文
sentence_id: sec03-16

> In our case, we consider the conditions to be bar-level embeddings of a musical piece, i.e., we represent each ck in the vector form ck∈ Rdc, where dc is the dimensionality of the bar- level embedding.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-16

### 第17文
sentence_id: sec03-17

> Collectively, the time-varying conditions c1,c2,..., cK offer a blueprint, or high-level planning, of the sequence to model.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-17

### 第18文
sentence_id: sec03-18

> This is potentially helpful for generating long sequences, especially for generating music, as ancestral sampling from unconditional autoregressive models, which are trained only with long sequences of scattered tokens, may fail to exhibit the high-level flow and twists that are central to a catchy piece of music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-18

### 第19文
sentence_id: sec03-19

> The segment-level conditional generation scenario associated with Eq. (9), though seemingly intuitive for long sequence modeling, has not been much studied in the literature.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-19

### 第20文
sentence_id: sec03-20

> Hence, we aim to design methods that specifically tackle this task, and perform comprehensive evaluation to find out the most effective way.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-20

### 第21文
sentence_id: sec03-21

> IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 5 B.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-21

### 第22文
sentence_id: sec03-22

> Method Here, we elaborate the three proposed mechanisms: pre- attention, in-attention, and post-attention (see Fig. 2 for a schematic comparison), to condition Transformer decoders at segment level.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-22

### 第23文
sentence_id: sec03-23

> For simplicity, we assumed here that the bar- level conditions, i.e., ck’s, can be extracted beforehand; the extraction method is also to be introduced.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-23

### 第24文
sentence_id: sec03-24

> Finally, we explain the data representation and dataset adopted for this task.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-24

### 第25文
sentence_id: sec03-25

> Pre-attention Conditioning.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-25

### 第26文
sentence_id: sec03-26

> Under pre-attention, the segment-level conditions enter the Transformer decoder only once before all the self-attention layers.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-26

### 第27文
sentence_id: sec03-27

> The segment embed- dingck is first transformed to a hidden condition state ek by a matrix Wpre∈ Rdc×de.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-27

### 第28文
sentence_id: sec03-28

> Then, it is concatenated with the token embedding of each timestep in the k th bar (i.e., Ik) before the first self-attention layer, i.e., h0 t = concat([xt;ek]), xt,ek∈ Rde, (10) wherede is the dimensionality for token embeddings.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-28

### 第29文
sentence_id: sec03-29

> Note that under this mechanism, the hidden dimension, d, for attention modules is implicitly required to be 2de.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-29

### 第30文
sentence_id: sec03-30

> The pre-attention conditioning is methodology-wise similar to the use of segment embeddings in BERT [29], except that BERT’s segment embedding is summed directly with the token embedding, while we use concatenation to strengthen the presence of the conditions.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-30

### 第31文
sentence_id: sec03-31

> In-attention Conditioning.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-31

### 第32文
sentence_id: sec03-32

> The proposed in-attention mech- anism more frequently reminds the Transformer decoder of the segment-level conditions throughout the self-attention layers.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-32

### 第33文
sentence_id: sec03-33

> It projects the segment embedding ck to the same space as the self-attention hidden states via: e⊤ k =c⊤ kWin; Win∈ Rdc×d, (11) and then sums the obtained hidden condition state ek with the hidden states of all the self-attention layers but the last one, to form the input to the subsequent layer, i.e., ˜hl t =hl t +ek, ∀l∈{ 0,...,L − 1} ; hl+1 t = SelfAttention(˜hl t).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-33

### 第34文
sentence_id: sec03-34

> (12) We use summation rather than concatenation here to keep the residual connections intact.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-34

### 第35文
sentence_id: sec03-35

> We anticipate that by copy-pasting the segment-level condition everywhere, its influence on the Transformer can be further aggrandized.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-35

### 第36文
sentence_id: sec03-36

> Post-attention Conditioning.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-36

### 第37文
sentence_id: sec03-37

> Unlike the last two mech- anisms, in post-attention, the segment embeddings do not interact with the self-attention layers at all.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-37

### 第38文
sentence_id: sec03-38

> Instead, they are imposed afterwards on the final attention outputs (i.e., hL t ) via two single-hidden-layer, parametric ReLU-activated feed- forward networks: the conditioning netB, and the gating net G.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-38

### 第39文
sentence_id: sec03-39

> Specifically, the segment embedding ck is transformed by the conditioning net B to become ek∈ Rd.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-39

### 第40文
sentence_id: sec03-40

> Then, a gating mechanism, dictated by the gating net G, determines “how much” of ek should be blended with the self-attention output hL t at every timestep t, i.e., ek =B(ck) ; αt = sigmoid(G(concat([hL t ;ck]))) ; ˜hL t = (1−αt)·hL t +αt·ek.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-40

### 第41文
sentence_id: sec03-41

> (13) Finally, ˜hL t proceeds to the output projections to form the probability distribution of xt+1.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-41

### 第42文
sentence_id: sec03-42

> This mechanism is adapted from the contextualized vocab- ulary bias proposed in the Insertion Transformer [50].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-42

### 第43文
sentence_id: sec03-43

> It is designed such that the segment-level conditions can directly bias the output event distributions, and that the model can freely decide how much it refers to the conditions for help at different timesteps within each bar.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-43

### 第44文
sentence_id: sec03-44

> Implementation and Training Details.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-44

### 第45文
sentence_id: sec03-45

> We adopt a 12-layer Transformer-XL [19] as the backbone sequence model behind all of our conditioning mechanisms.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-45

### 第46文
sentence_id: sec03-46

> To demonstrate the superi- ority of using Eq. (9), two baselines, dubbed unconditional and memory hereafter, are involved in our study.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-46

### 第47文
sentence_id: sec03-47

> The former takes nock’s, thereby modeling Eq. (6) exactly.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-47

### 第48文
sentence_id: sec03-48

> The latter models Eq. (8) with a conditioning mechanism largely resembling the memory scheme introduced in Optimus [33], differing only in that we have multiple conditions instead of one.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-48

### 第49文
sentence_id: sec03-49

> In the memory baseline, the conditions {ck}K k=1 are each transformed by matrixWmem∈ Rdc×Ld to become hidden states{el k∈ Rd}L l=1 unique to each layer l.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-49

### 第50文
sentence_id: sec03-50

> These states are then fed to the decoder before the training sequence, allowing all tokens (i.e., xt’s) to attend to them.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-50

### 第51文
sentence_id: sec03-51

> Our implemented Transformer decoders have 58.7∼62.6 million trainable parameters.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-51

### 第52文
sentence_id: sec03-52

> Some common attributes shared among the five models are listed in Table IV in the supplemental materials published online.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-52

### 第53文
sentence_id: sec03-53

> 9 All these models are trained with the Adam optimizer [51] and teacher forcing, i.e., always feeding in correct inputs rather than those sampled from previous-timestep outputs from the model itself, to minimize negative log-likelihood: − T∑ t=1 logp(xt|x<t (;{ck}K k=1)), (14) (NLL) of the training sequences ({ck}K k=1 is present only in conditional models).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-53

### 第54文
sentence_id: sec03-54

> Due to limited computational resources, we truncate each song to the first 32 bars, i.e., K = 32.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-54

### 第55文
sentence_id: sec03-55

> We warm-up the learning rate linearly from 0 to 2×10−4 in the first 500 training steps, and use cosine learning rate decay (600,000 steps) afterwards.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-55

### 第56文
sentence_id: sec03-56

> Trainable parameters are randomly initialized from the gaussian N (0, 0.012).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-56

### 第57文
sentence_id: sec03-57

> Each model is trained on one NVIDIA Tesla V100 GPU (with 32GB memory) with a batch size of 4 for around 20 epochs, which requires 2 full days.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-57

### 第58文
sentence_id: sec03-58

> Extraction of Bar-level Embeddings.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-58

### 第59文
sentence_id: sec03-59

> We extract the conditionsck from the sequences themselves through a separate networkE, which is actually a typical 12-layer Transformer decoder.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-59

### 第60文
sentence_id: sec03-60

> The network E takes a sequence of event tokens corresponding to a musical bar and outputs a dc-dimensional embedding vector representing the bar.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-60

### 第61文
sentence_id: sec03-61

> We use a GPT-2 [28] like setup and train E for autoregressive next-token prediction, and average-pool across all timesteps on the hidden states of a middle layer l of the Transformer to obtain the segment-level condition embedding, namely, ck = avgpool([hl 1,..., hl Tk ]), (15) wherehl t∈ RdE (= Rdc ) is the hidden state at timestep t after l self-attention layers, and Tk is the # of tokens in the bar.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-61

### 第62文
sentence_id: sec03-62

> 9slseanwu.github.io/site-musemorphose/assets/supplement.pdf IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 6 (a) Pre-attention conditioning (b) In-attention conditioning (c) Post-attention conditioning Fig. 2: The architecture of segment-level conditional Transformer decoders using different conditioning mechanisms.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-62

### 第63文
sentence_id: sec03-63

> According to [52], the hidden states in middle layers are the best contextualized representation of the input, so we set l = 6.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-63

### 第64文
sentence_id: sec03-64

> Our modelE has 39.6 million trainable parameters.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-64

### 第65文
sentence_id: sec03-65

> We use all the bars associated with our training data (i.e., not limiting to the first 32 bars of the songs) for training E, with teacher forcing and causal self-attention masking to also minimize the NLL, i.e.,−∑ t logp(xt|x<t), as we do with our segment-level conditional Transformers.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-65

### 第66文
sentence_id: sec03-66

> Dataset and Data Representation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-66

### 第67文
sentence_id: sec03-67

> In our experiments, we consider modeling long sequences of symbolic music with up to 32 bars per sequence.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-67

### 第68文
sentence_id: sec03-68

> Specifically, our data come from the LPD-17-cleansed dataset [53], a pop music MIDI dataset containing >20K songs with at most 17 instrumental tracks (e.g., piano, strings, and drums) per song.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-68

### 第69文
sentence_id: sec03-69

> We take the subset of 10,626 songs with time signature 4/4 (i.e., four beats per bar), and in which the piano is playing at least half of the time.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-69

### 第70文
sentence_id: sec03-70

> Considering only the first 32 bars of each song, our dataset contains 650 hours of music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-70

### 第71文
sentence_id: sec03-71

> We reserve 4% of the songs (i.e., 425 songs) as the validation set for objective evaluation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-71

### 第72文
sentence_id: sec03-72

> Following REMI [7], we represent multi-track music in the form of event tokens.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-72

### 第73文
sentence_id: sec03-73

> Separate sets of Note-related tokens, i.e., PITCH -[TRK ], DURATION -[TRK ], and VELOCITY -[TRK ], are used to represent notes played by each track.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-73

### 第74文
sentence_id: sec03-74

> Metric-related tokens, namely, BAR, SUB-BEAT, and TEMPO are placed to represent the progression of time.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-74

### 第75文
sentence_id: sec03-75

> The SUB-BEAT tokens divide a bar into 32 possible locations for the onset (i.e., starting time) of notes, laying an explicit time grid for the Transformer.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-75

### 第76文
sentence_id: sec03-76

> The BAR token, which marks the start of a new bar, makes it easy to associate different bar-level conditions ck to subsequences belonging to different bars (i.e., different Ik’s).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-76

### 第77文
sentence_id: sec03-77

> Our revised REMI representation leads to a vocabulary of 3,440 unique tokens.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-77

### 第78文
sentence_id: sec03-78

> Detailed descriptions for all types of tokens can be found in Table VI in our online supplemental materials.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-78

### 第79文
sentence_id: sec03-79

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

^sec03-79

### 第80文
sentence_id: sec03-80

> Evaluation Metrics To examine how well the segment-level conditional Trans- formers exploit given segment-level conditions, we let them generate 32-bar-long MIDI music, with the bar-level conditions (i.e.,{ck}32 k=1) extracted from songs in the validation set.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-80

### 第81文
sentence_id: sec03-81

> Hence, in essence, the models generate re-creations, or covers, of existing music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-81

### 第82文
sentence_id: sec03-82

> In what follows, we define and elaborate on the objective metrics that assess re-creations of music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-82

### 第83文
sentence_id: sec03-83

> Evaluation Metrics for Re-creation Fidelity.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-83

### 第84文
sentence_id: sec03-84

> Three bar- level metrics and a sequence-level metric are defined to quantitatively evaluate whether the re-creations of our models are similar to the original songs from which the segment-level conditions are extracted. • Chroma similarity, or simchr, measures the closeness of two bars in tone via: simchr(ra,rb) = 100 ⟨ra,rb⟩ ||ra||||rb||, (16) where⟨·,·⟩ denotes dot-product, and r∈ Z12 is the chroma vector [54] representing the number of onsets for each of the 12 pitch classes (i.e., C, C#,..., B) within a bar, counted across octaves and tracks, with the drums track ignored.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-84

### 第85文
sentence_id: sec03-85

> One of the bars in the pair (a, b) is from the original song, while the other is from the re-creation. • Grooving similarity, or simgrv, examines the rhythmic resemblance between two bars with the same formulation as the chroma similarity, but measured on the grooving vectors g∈ Z32 recording the number of note onsets, counted across tracks, that occur at each of the 32 sub-beats in a bar [55]. • Instrumentation similarity, or simins, quantifies whether two bars use similar instruments via: simins(ba,bb) = 100 (1 − 1 17∑ i=1 XOR(ba i,b b i )), (17) IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 7 TABLE I: Objective evaluation results of segment-level conditional Transformers, on re-creating multi-track music ( ↓ /↑: the lower/higher the score the better).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-85

### 第86文
sentence_id: sec03-86

> Model Fidelity Quality simchr↑ simgrv↑ simins↑ dist SSM↓ KLchr↓ KLgrv↓ KLins↓ random 34.6 40.5 80.4 13.5 — — — unconditional — — — —.047.228.219 memory [33] 60.7 62.7 90.7 10.3.021.061.006 pre-attention 94.5 92.9 93.0 7.10.006.009.034 in-attention 96.3 ∗∗∗ 95.7∗∗∗ 97.0∗∗∗ 5.83∗∗∗.002.005.021 post-attention 92.4 85.7 95.0 8.27.016.054.056 ∗∗∗: leads all other models with p<.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-86

### 第87文
sentence_id: sec03-87

> 001 whereb∈{ 0, 1}17 is a binary vector indicating the presence of a track in a bar, i.e., at least one PITCH -[ TRK ] for that [TRK ] occurs within the bar. • Self-similarity matrix distance, or distSSM, measures whether two 32-bar sequences have similar overall structure by comparing the mean absolute distance between the self- similarity matrices (SSM) [56] of the two sequences, i.e., 100||Sa−Sb||1, (18) where S ∈ RN×N is the SSM.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-87

### 第88文
sentence_id: sec03-88

> In doing so, we firstly synthesize each 32-bar sequence into audio with a synthesizer.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-88

### 第89文
sentence_id: sec03-89

> Then, we use constant-Q transform to extract acoustic chroma vectors indicating the relative strength of each pitch class for each half beat in an audio piece, and then calculate the cosine similarity among such beat-synchronized features; hence, sij∈ [0, 1] for half beats i and j within the same music piece.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-89

### 第90文
sentence_id: sec03-90

> Since each bar in 4/4 signature has 8 half-beats, we have N = 256 for our data.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-90

### 第91文
sentence_id: sec03-91

> An SSM depicts the self- repetition within a piece.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-91

### 第92文
sentence_id: sec03-92

> Unlike the previous metrics, the value of distSSM is the closer to zero the better.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-92

### 第93文
sentence_id: sec03-93

> We note that the values of all metrics above, i.e., simchr, simgrv, simins, and distSSM, are all in [0, 100].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-93

### 第94文
sentence_id: sec03-94

> Evaluation Metrics for Re-creation Quality.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-94

### 第95文
sentence_id: sec03-95

> It is worth mentioning that objective evaluation on the quality of generated music remains an open issue [17].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-95

### 第96文
sentence_id: sec03-96

> Nevertheless, we adopt here a recent idea that measures the quality of music by comparing the distributions of the generated content and the training data in feature spaces, using KL divergence [57].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-96

### 第97文
sentence_id: sec03-97

> While we employ simchr, simgrv, simins to measure the similarity between a generated bar and the corresponding ref- erence bar in Sec. III-C, here we instead use them to calculate either the (self-)similarity among the bars in a generated 32-bar sequence, or that among the bars in a real training sequence.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-97

### 第98文
sentence_id: sec03-98

> For each sequence, we have 32· (32− 1)/2 such pairs, leading to a distribution.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-98

### 第99文
sentence_id: sec03-99

> We discretize the distributions of simchr and simgrv into 50 bins with evenly-spaced boundaries [0, 2,..., 100].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-99

### 第100文
sentence_id: sec03-100

> The KL divergence is calculated on the probability mass functions preal,p gen∈ R50, or R18 for the distribution in terms of simins, and is defined as KL (preal||pgen).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-100

### 第101文
sentence_id: sec03-101

> We assume that the values are the closer to zero the better.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-101

### 第102文
sentence_id: sec03-102

> D.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-102

### 第103文
sentence_id: sec03-103

> Results and Discussion We begin with presenting the training dynamics of our models (see Fig. 3).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-103

### 第104文
sentence_id: sec03-104

> From Fig. 3a, we can see that the model whose loss drops the fastest, in-attention, achieves 0.41 training 10 15 20 # epochs trained 0.40 0.45 0.50 0.55 0.60 0.65 0.70 0.75 0.80Training NLL unconditional memory pre-attention in-attention post-attention (a) # epochs vs. training loss 0.40.50.60.70.8 Training NLL 0.55 0.60 0.65 0.70 0.75 0.80 0.85 0.90Validation NLL unconditional memory pre-attention in-attention post-attention (b) Training loss vs. val. loss Fig. 3: Training dynamics of segment-level conditional Trans- formers on LPD-17-cleansed dataset (view in color).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-104

### 第105文
sentence_id: sec03-105

> NLL after 16 epochs, while the unconditional and memory [33] models still have a loss of around 0.65 and 0.60 respectively.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-105

### 第106文
sentence_id: sec03-106

> We also take validation loss into consideration. Fig. 3b shows that our models, especially pre-and in-attention, outperform both unconditional and memory at comparable training NLL.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-106

### 第107文
sentence_id: sec03-107

> Given the overlapping lines of pre-attention and in-attention on Fig. 3b, some readers may be interested in how they compare against each other with more training epochs.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-107

### 第108文
sentence_id: sec03-108

> We plot the comparison (until the 58th epoch) in Fig. 6 in the online supplemental.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-108

### 第109文
sentence_id: sec03-109

> We find that pre-attention’s validation NLL slowly catches up with that of in-attention, but has not quite match it after an additional week of training.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-109

### 第110文
sentence_id: sec03-110

> 10 Table I displays the objective evaluation results.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-110

### 第111文
sentence_id: sec03-111

> The scores are calculated on 425 re-creations, each using the bar-level conditions from a unique song in the validation set.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-111

### 第112文
sentence_id: sec03-112

> For comparison, we let the unconditional model randomly generate 400 32-bar pieces from scratch, and further include a random baseline, whose scores are computed over 400 random pairs of pieces drawn from the training set.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-112

### 第113文
sentence_id: sec03-113

> Focusing on the fidelity metrics first, all of our conditional models score quite high on bar-level simchr, simgrv, and simins, with in-attention significantly outperforming the rest.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-113

### 第114文
sentence_id: sec03-114

> In-attention also attains the lowest dist SSM, demonstrating effective and tight control.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-114

### 第115文
sentence_id: sec03-115

> Moreover, it is worth noting that 10In Sec. IV, we will show that pre-attention performs far worse than in-attention when paired with a V AE training objective.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-115

### 第116文
sentence_id: sec03-116

> IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 8 the memory model sits right in between ours and the random baseline in all metrics, offering limited conditioning ability.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-116

### 第117文
sentence_id: sec03-117

> Next, we shift attention to the quality metrics, where KLchr, KLgrv, and KLins represent the KL divergence calculated on the corresponding distributions.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-117

### 第118文
sentence_id: sec03-118

> The conditional models clearly outperform the unconditional baseline, suggesting that our con- ditions do help Transformers in modeling music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-118

### 第119文
sentence_id: sec03-119

> Furthermore, once again, in-attention comes out on top, followed by pre-, post-attention, and then memory, except for metric KLins, in which memory performs the best.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-119

### 第120文
sentence_id: sec03-120

> From the results presented above, we surmise that the generally worse performance of memory baseline compared to ours could be due to the advantages of using Eq. (9) over Eq. (8).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-120

### 第121文
sentence_id: sec03-121

> Equation (9) informs the Transformer decoder of when exactly to exploit each of the conditions, and eliminates the bias caused by the positional encoding fed to Transformers, i.e., later tokens in the sequence are made more dissimilar to the conditions provided in the beginning of the sequence, thereby undermining the conditions’ effect in the attention process.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-121

### 第122文
sentence_id: sec03-122

> Therefore, memory works well only for conditions that remain relatively unchanged throughout a sequence, such as the instrumentation of a song.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-122

### 第123文
sentence_id: sec03-123

> Among the three proposed conditioning methods, we conjecture that post-attention works the worst because the conditions do not participate in the attention process.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-123

### 第124文
sentence_id: sec03-124

> Therefore, the model has less chance to integrate information from them.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-124

### 第125文
sentence_id: sec03-125

> Moreover, in-attention possesses an advantage over pre-attention reasonably because it feeds conditions to all attention layers instead of just once before the first attention layer.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-125

### 第126文
sentence_id: sec03-126

> With the comprehensive evaluation conducted, we have sufficient evidence indicating that in-attention works the best in exerting control over Transformer decoders with segment-level, time-varying conditions.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec03-126

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
