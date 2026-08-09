---
paper_id: paper-2021-musemorphose
section_id: introduction
section_order: 1
title: Introduction
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 57
created: 2026-04-18
updated: 2026-04-18
---

# Introduction

## 精読

### 第1文
sentence_id: sec01-01

> Automatic music composition, i.e., the generation of musical content in symbolic formats such as MIDI, 1 has been an active research topic with endeavors dating back to more than half a century ago [1].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-01

### 第2文
sentence_id: sec01-02

> Due to the renaissance of neural networks, we have seen in recent years a proliferation of deep learning-based methods for music composition [2]–[4].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-02

### 第3文
sentence_id: sec01-03

> For such tasks, a commonly followed pipeline is to first transcribe recorded music performances [5] into sheet music, which can be stored as MIDI files, and then translate MIDI events into sequences of tokens [6], [7] that can be fed into neural sequence models.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-03

### 第4文
sentence_id: sec01-04

> The latter step resembles how researchers in natural language processing (NLP) represent sentences of words with encodings [8].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-04

### 第5文
sentence_id: sec01-05

> Different network architectures have been employed depending on the target applications, but the state- of-the-art models are usually based on one of the following two architectures [9]–[11]—Transformers [12] and variational autoencoders (V AE) [13].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-05

### 第6文
sentence_id: sec01-06

> Transformers [12] are a family of neural sequence models that are generally thought of as the potent successors of recurrent neural networks (RNN) [14], [15].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-06

### 第7文
sentence_id: sec01-07

> Thanks to their self- attention mechanism to aggregate information from the hidden states of all previous tokens in a sequence, Transformers are Both SL and YH were with the Taiwan AI Labs.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-07

### 第8文
sentence_id: sec01-08

> Besides, SL was also with the Department of CSIE, National Taiwan University; and YH was also with the Research Center for IT Innovation, Academia Sinica.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-08

### 第9文
sentence_id: sec01-09

> E-mail: b06902080@csie.ntu.edu.tw; yhyang@ailabs.tw Manuscript received Oct’21; revised Jul’22 & Oct’22; accepted Dec’22.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-09

### 第10文
sentence_id: sec01-10

> 1Check https://midi.org/specifications for detailed specifications. Fig. 1: Visualizations of an original music excerpt (top) and one of its style-transferred generations by MuseMorphose (bottom).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-10

### 第11文
sentence_id: sec01-11

> Digits in the upper and lower rows represent our target attributes being controlled, namely, bar-wise rhythmic intensity and polyphony classes, respectively. able to compose coherent music of 3 ∼5 minutes long (which mostly contains over 2K sequence tokens), as demonstrated by Music Transformer [9] and MuseNet [16].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-11

### 第12文
sentence_id: sec01-12

> Variants of Transformers have been employed to model multi-track music [10], pop piano performances [7], jazz lead sheets [17], and even guitar tabs [18].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-12

### 第13文
sentence_id: sec01-13

> Objective and subjective evaluations in [9], [10] and [19] have all proven Transformers to be the state-of-the-art model for long sequence generation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-13

### 第14文
sentence_id: sec01-14

> V AEs [13] are a type of deep latent variable model com- prising an encoder, a decoder, and a Kullback-Leibler (KL) divergence-regularized latent space in between.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-14

### 第15文
sentence_id: sec01-15

> While neural sequence encoders/decoders, like RNNs and Transformers, gather and consume information from tokens in a sequence, V AE’s training objective restricts the amount of information the latent space may store.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-15

### 第16文
sentence_id: sec01-16

> This induces better structuring of information in the latent space, and also leaves the sequence decoder with enough uncertainty to be creative.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-16

### 第17文
sentence_id: sec01-17

> The resulting strength of V AEs is that they grant human users access to the generative process through operations on the learned latent IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 2 space [11], where compact semantics of a musical excerpt are stored, making them a great choice for tasks like controllable music generation and music style (or, attribute) transfer.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-17

### 第18文
sentence_id: sec01-18

> For example, MusicVAE [11] and Music FaderNets [20] showed respectively that low-level (e.g., note density) and high-level (e.g., arousal level) musical features of machine compositions can be altered via latent vector arithmetic.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-18

### 第19文
sentence_id: sec01-19

> Music FaderNets, GLSR-VAE [21], and MIDI-VAE [22] imposed auxiliary losses on the latent space to force some latent dimensions to be discriminative of the musical style or attributes to be controlled.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-19

### 第20文
sentence_id: sec01-20

> In contrast, Kawai et al. [23] used adversarial learning [24] to prevent the latent space from encoding attribute information, and delegated attribute control to learned embeddings fed to the decoder.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-20

### 第21文
sentence_id: sec01-21

> The aforementioned V AE models are, however, all based on RNNs, whose capabilities in modeling long sequences are known to be limited.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-21

### 第22文
sentence_id: sec01-22

> On the other hand, conditional generation with Transformers are usually done by providing extra tokens.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-22

### 第23文
sentence_id: sec01-23

> For instance, MuseNet [16] used composer and instrumentation tokens, prepended to the event sequence, to affect the composition’s style and restrict the instruments used.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-23

### 第24文
sentence_id: sec01-24

> Sometimes, Transformers are given a composed melody (also as a token sequence) and are asked to generate an accompaniment.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-24

### 第25文
sentence_id: sec01-25

> Such tasks have been addressed with encoder- decoder architectures [25], [26], or by training a decoder with interleaved subsequences of the melody and the full piece [27].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-25

### 第26文
sentence_id: sec01-26

> The two scenarios above can be seen as two extremes in terms of the restrictiveness of given conditions.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-26

### 第27文
sentence_id: sec01-27

> Users may either only be able to decide the broad categories (e.g., genre, composer, etc.) of the generation, or have to be capable of coming up with a melody themselves.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-27

### 第28文
sentence_id: sec01-28

> The middle ground of constraining the generation with high-level flow of musical ideas in the form of latent vectors, with which users may engage easily and extensively in the machine creative process as achieved by RNN-based V AEs, has not yet been studied for Transformers to the best of our knowledge.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-28

### 第29文
sentence_id: sec01-29

> The goal of this paper is therefore to construct such a model that attains all the aforementioned strengths of Transformers and V AEs.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-29

### 第30文
sentence_id: sec01-30

> We take two steps to achieve the goal.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-30

### 第31文
sentence_id: sec01-31

> First, we devise mechanisms to condition Transformer decoders [28] with segment-level (i.e., bar-level in our case), time-varying conditioning vectors during long sequence generation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-31

### 第32文
sentence_id: sec01-32

> Three methods, i.e., pre-attention, in-attention, and post-attention, which inject conditions into Transformers before, throughout, or after the attention layers respectively, are proposed (imple- mentation details in Sec. III-B).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-32

### 第33文
sentence_id: sec01-33

> We conduct an objective study to show that in-attention most effectively exerts control over the model.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-33

### 第34文
sentence_id: sec01-34

> Next, we combine an in-attention-equipped Transformer decoder with a Transformer encoder [29], which learns to extract each bar’s high-level blueprint independently, to build our ultimate MuseMorphose model for fine-grained music style transfer.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-34

### 第35文
sentence_id: sec01-35

> This encoder-decoder network is trained with the V AE objective [13], and enables music style transfer through attribute embeddings [30].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-35

### 第36文
sentence_id: sec01-36

> Experiments demonstrate that MuseMorphose excels in generating style-transferred versions of pop piano performances (i.e., music with expressive timing and dynamics, instead of plain sheet music) of 32 bars (or measures) long, in which users can freely control two ordinal musical attributes of each bar: rhythmic intensity and polyphony, which roughly represent the density of notes seen from the time/pitch axis respectively (see Eqs. (27) and (28) for formal definitions).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-36

### 第37文
sentence_id: sec01-37

> These two attributes are chosen for they largely affect the music’s feeling (e.g., agitated, calm, etc.) and are hence easily perceptible [31], [32].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-37

### 第38文
sentence_id: sec01-38

> Besides, we set the granularity of conditions to a bar for several reasons.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-38

### 第39文
sentence_id: sec01-39

> From a musical perspective, bars are the basic unit of recurring strong/weak beat cycles, serving as the basis of all rhythmic patterns, but they are also long enough to expose a musical idea.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-39

### 第40文
sentence_id: sec01-40

> Sudden changes of emotion often happens on boundaries between bars, too.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-40

### 第41文
sentence_id: sec01-41

> From a machine learning viewpoint, we find that the number of bars in a piece, and the number of tokens in a bar share a similar order of magnitude (averaging at about 100 and 50, respectively, on our pop piano dataset), thus making bars a suitable target for learning intermediate representations.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-41

### 第42文
sentence_id: sec01-42

> Parameterizing V AEs with Transformers is a less explored direction.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-42

### 第43文
sentence_id: sec01-43

> Optimus [33] successfully linked together a pair of pre-trained Transformer encoder ( BERT) [29] and decoder (GPT-2) [28] with a V AE latent space, and devised mechanisms for the latent variable to exert control over the Transformer decoder.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-43

### 第44文
sentence_id: sec01-44

> Linking Transformers and V AE for story completion [34] has also been attempted.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-44

### 第45文
sentence_id: sec01-45

> However, both works above were limited to generating short texts (only one sentence), and conditioned the Transformer decoder at the global level.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-45

### 第46文
sentence_id: sec01-46

> Our work extends the approaches above to tackle the case of long sequences, maintains V AEs’ fine-grained controllability, and verifies that such control can be achieved without a discriminator and auxiliary losses.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-46

### 第47文
sentence_id: sec01-47

> Our key contributions can be summarized as: • We devise the in-attention method to firmly harness Trans- formers’ generative process with segment-level conditions. • We pair a Transformer decoder featuring in-attention with a bar-level Transformer encoder to form MuseMorphose, our Transformer-based V AE, which marks an advancement over Optimus [33] in terms of conditioning mechanism, granularity of control, and accepted sequence length. • We employ MuseMorphose for the style transfer of 32-bar- long2 pop piano performances, on which it surpasses state- of-the-art RNN-based V AEs [22], [23] on various metrics without having to use style-directed loss functions. Fig. 1 displays one of MuseMorphose’s compositions, 3 in which the model responds precisely to the increasing rhythm intensity and polyphony settings, while keeping the contour of the original excerpt well.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-47

### 第48文
sentence_id: sec01-48

> We encourage readers to visit our companion website 4 to listen to more generations by MuseMorphose.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-48

### 第49文
sentence_id: sec01-49

> Moreover, we have also open-sourced our implementation of MuseMorphose.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-49

### 第50文
sentence_id: sec01-50

> 5 In the interest of space, this paper contains some pointers to extra tables and figures released as online supplemental materials.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-50

### 第51文
sentence_id: sec01-51

> 6 The remainder of this paper is structured as follows.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-51

### 第52文
sentence_id: sec01-52

> Section 2 provides a comprehensive walk-through of the technical background.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-52

### 第53文
sentence_id: sec01-53

> Sections 3 and 4, which are the main body of our 2We note that MuseMorphose can actually take arbitrarily long inputs.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-53

### 第54文
sentence_id: sec01-54

> 3Each tone in the chromatic scale (C, C#,..., B) is colored differently.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-54

### 第55文
sentence_id: sec01-55

> 4Companion website: slseanwu.github.io/site-musemorphose 5Open-source code: github.com/YatingMusic/MuseMorphose 6Supplemental: slseanwu.github.io/site-musemorphose/assets/supplement.pdf IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 3 work, focus respectively on the segment-level conditioning for Transformer decoders, and the MuseMorphose Transformer- based V AE model for fine-grained music style transfer.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-55

### 第56文
sentence_id: sec01-56

> In each of these two sections, we start from problem formulation; then, we elaborate on our method(s), followed by evaluation procedure and metrics; finally, we present the results and offer some discussion.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-56

### 第57文
sentence_id: sec01-57

> Section 5 concludes the paper and provides potential directions to pursue in the future.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec01-57

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
