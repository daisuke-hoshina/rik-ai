---
paper_id: paper-2021-musemorphose
section_id: muse-morphose-generating-music-with
section_order: 4
title: Muse Morphose: Generating Music With
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 189
created: 2026-04-18
updated: 2026-04-18
---

# Muse Morphose: Generating Music With

## 精読

### 第1文
sentence_id: sec04-01

> TIME-VARYING USER CONTROLS We have developed in Section III the in-attention technique, which can exert firm control over a Transformer decoder’s gen- eration with time-varying, predetermined conditioning vectors.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-01

### 第2文
sentence_id: sec04-02

> However, that technique alone only enables Transformers to compose re-creations of music at random.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-02

### 第3文
sentence_id: sec04-03

> No freedom has been given to users to interact with such a system to affect the music it generates as one wishes, thereby limiting its practical value.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-03

### 第4文
sentence_id: sec04-04

> This section aims at alleviating such a limitation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-04

### 第5文
sentence_id: sec04-05

> We bridge the in-attention Transformer decoder and a jointly learned bar-wise Transformer encoder, which is tasked with learning the bar- level latent conditions.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-05

### 第6文
sentence_id: sec04-06

> We train the encoder-decoder network with the variational autoencoder (V AE) training objective, and introduce attribute embeddings [23], [30], also working at the bar level, to the decoder to discourage the latent conditions from storing attribute-related information and realize fine-grained user controls over sequence generation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-06

### 第7文
sentence_id: sec04-07

> Experiments show that our resulting model, MuseMorphose, successfully allows users to harness two easily perceptible musical attributes, rhythmic intensity and polyphony, while maintaining fluency and high fidelity to the input reference song.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-07

### 第8文
sentence_id: sec04-08

> Such combination of abilities is shown unattainable by existing methods [22], [23].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-08

### 第9文
sentence_id: sec04-09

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

^sec04-09

### 第10文
sentence_id: sec04-10

> Problem Formulation For clarity, we model our user-controllable conditional generation task as a style transfer problem without paired data [30].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-10

### 第11文
sentence_id: sec04-11

> This problem, in its most basic form, deals with an input instance X, such as a sentence or a musical excerpt, and an attribute a intrinsic to X.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-11

### 第12文
sentence_id: sec04-12

> The attribute a∈{ 1,...,C } can be either a nominal (e.g., composer style), or an ordinal (e.g., note density) variable with C categories.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-12

### 第13文
sentence_id: sec04-13

> As users, we would like to have a model that takes a tuple: (X, ˜a), (19) where ˜a is the user-specified attribute value that may be different from the original a, and outputs a style-transferred instance ˜X.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-13

### 第14文
sentence_id: sec04-14

> A desirable outcome is that the generated ˜X bears the specified attribute value ˜a (i.e., achieving effective control), and preserves the content other than the attribute (i.e., exhibiting high fidelity).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-14

### 第15文
sentence_id: sec04-15

> Being able to generate diverse versions of ˜X’s given the same ˜a or to ensure the fluency of generations, though not central to this problem, are also preferred characteristics of such models.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-15

### 第16文
sentence_id: sec04-16

> This framework has been widely adopted by past works in both text [30], [58], [59] and music [22] domains.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-16

### 第17文
sentence_id: sec04-17

> A natural extension to the problem above is to augment the model such that it can process multiple attributes at a time, i.e., taking inputs in the form: (X, ˜a1, ˜a2,..., ˜aJ ), (20) to produce ˜X, where aj, for j∈{ 1,J}, are the J categorical attributes being considered.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-17

### 第18文
sentence_id: sec04-18

> In this case, users have the freedom to alter single or multiple attributes.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-18

### 第19文
sentence_id: sec04-19

> Hence, preferably, changing one attribute to ˜aj should not affect an unaltered attribute aj′.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-19

### 第20文
sentence_id: sec04-20

> This multi-attribute variant has also been studied in [23], [60].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-20

### 第21文
sentence_id: sec04-21

> In some scenarios, the input sequence X is long and can be partitioned into meaningful continuous segments, e.g., sentences in text or bars in music, through: X ={X1,...,X K}, where Xk ={xt|t∈Ik}, Ik⊂ N for 1≤k≤K; K⋃ k=1 Ik = [1,T ] and Ik∩Ik′ = ∅ fork̸=k′, (21) whereT is the length ofX, andI1,...,I K constitute a partition of X (cf. the paragraph about the formulation of Eq. (9) in Sec. III-A).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-21

### 第22文
sentence_id: sec04-22

> For such cases, it could be a privilege if we can control each segment individually, since this allows, for example, users to make a musical section a lot more intense, and another much calmer, to achieve dramatic contrast.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-22

### 第23文
sentence_id: sec04-23

> Therefore, we formulate here the style transfer problem with multiple, time-varying attributes.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-23

### 第24文
sentence_id: sec04-24

> A model for this problem accepts: (X,{˜a1 k, ˜a2 k,..., ˜aJ k}K k=1), (22) and then generates a long, style-transferred ˜X, where a1 k,a 2 k,...,a J k are concerned specifically with the segment Xk.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-24

### 第25文
sentence_id: sec04-25

> Though Transformers [12], [28] are impressive in sequence generation, no prior work, to our knowledge, has addressed the problem above with them, reasonably because there has not been a well-known segment-level conditioning mechanism for Transformers.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-25

### 第26文
sentence_id: sec04-26

> Thus, given our developed in-attention method, we are indeed in a privileged position to approach this task.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-26

### 第27文
sentence_id: sec04-27

> IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 9 B.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-27

### 第28文
sentence_id: sec04-28

> Method In what follows, we describe how we pair an in-attention Transformer decoder with a bar-wise Transformer encoder, as well as attribute embeddings, to achieve fine-grained controllable music generation through optimizing the V AE objective.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-28

### 第29文
sentence_id: sec04-29

> The musical attributes considered here are: rhythmic intensity (arhym) and polyphony (apoly; i.e., harmonic fullness), whose calculation methods will also be detailed.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-29

### 第30文
sentence_id: sec04-30

> After that, we present the implementation details and the pop piano dataset, AILabs.tw-Pop1K7, used for this task.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-30

### 第31文
sentence_id: sec04-31

> Model Architecture.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-31

### 第32文
sentence_id: sec04-32

> Figure 4 illustrates our MuseMorphose model, which consists of a vanilla Transformer encoder (i.e., the version proposed by Vaswani et al. [12]) operating at bar level, a Transformer decoder that accepts segment-level conditions through the in-attention mechanism, and a KL divergence- regularized latent space for the representation of musical bars between them.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-32

### 第33文
sentence_id: sec04-33

> In MuseMorphose, the input music is partitioned as X ={X1,...,X K}, where Xk houses the kth bar of the music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-33

### 第34文
sentence_id: sec04-34

> The encoder works on the musical bars, X1,...,X K, in parallel, while the decoder sees the entire piece X at once.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-34

### 第35文
sentence_id: sec04-35

> The bar-level attributes, arhym k and apoly k, each consisting of 8 ordinal classes, are transformed into embedding vectors, arhym k,apoly k ∈ Rda, before entering the decoder through in- attention.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-35

### 第36文
sentence_id: sec04-36

> On the whole, the operations taking place inside MuseMorphose can be summarized as follows: zk = enc(Xk) for 1≤k≤K; ck = concat([zk;arhym k ;apoly k ]); yt = dec(x<t;ck), t∈Ik for 1≤k≤K, (23) where zk ∈ Rdz is the latent condition for the kth bar; arhym k,apoly k are the bar’s attribute embeddings, Ik stores the timestep indices (see Eq. (21)) of the bar; and, yt is the pre- dicted probability distribution forxt.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-36

### 第37文
sentence_id: sec04-37

> Note that though the input is split into bars on the encoder side, the decoder still deals with the entire sequence, thanks to both in-attention conditioning and⋃K k=1Ik = [1,T ].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-37

### 第38文
sentence_id: sec04-38

> This asymmetric architecture is likely advantageous since it enables fine-grained conditions to be given, and also promotes the coherence of long generations.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-38

### 第39文
sentence_id: sec04-39

> Since we adopt the V AE framework here, we now elaborate more on how we construct the latent space for zk’s.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-39

### 第40文
sentence_id: sec04-40

> First, we treat the encoder’s attention output at the first timestep (corre- sponding to the BAR token), i.e., hLenc k,1, as the contextualized representation of the bar.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-40

### 第41文
sentence_id: sec04-41

> Then, following the conventional V AE setting [13], it is projected by two separate learnable weights Wµ,Wσ, to the mean and std vectors: µk =hLenc k,1 ⊤ Wµ σk =hLenc k,1 ⊤ Wσ, (24) where Wµ,Wσ ∈ Rd×dz.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-41

### 第42文
sentence_id: sec04-42

> Afterwards, we may sample the latent condition to be fed to the decoder from the isotropic gaussian defined byµk andσk: zk∼N (µk, diag(σ2 k)).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-42

### 第43文
sentence_id: sec04-43

> (25) For simplicity, the prior of latent conditions, i.e., p(zk), is set to the typically-used standard gaussian N (0,Idz ).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-43

### 第44文
sentence_id: sec04-44

> It is worthwhile to mention that the subsequent copy-paste of thezk’s, done by the in-attention decoder, to every attention layer and every timestep in Ik coincides with the design of Skip-VAE [46], which provably mitigates the posterior collapse problem, i.e., the case where the decoder completely ignores zk’s and degenerates into autoregressive sequence modeling.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-44

### 第45文
sentence_id: sec04-45

> Also, our work makes a notable advance over Optimus [33] in that we equip Transformer-based V AEs with the capability to model long sequences (with length in the order of ≥103), under fine-grained changing conditions from the latent vector (i.e.,zk) and user controls (i.e., ˜arhym k and ˜apoly k ).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-45

### 第46文
sentence_id: sec04-46

> Training Objective.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-46

### 第47文
sentence_id: sec04-47

> MuseMorphose is trained with the β- V AE objective [43] with free bits [47].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-47

### 第48文
sentence_id: sec04-48

> It minimizes the loss, LMuseMorphose, which is written as: LMuseMorphose =LNLL +βLKL, where LNLL =− logpdec(X|c1,..., cK) ; LKL = 1 K K∑ k=1 dz∑ i=1 max(λ,D KL(qenc(zk,i|Xk)∥p(zk,i))).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-48

### 第49文
sentence_id: sec04-49

> (26) The first term,LNLL, is the conditional negative log-likelihood (NLL) for the decoder to generate input X given the conditions c1,..., cK, hence referred to as reconstruction NLL hereafter.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-49

### 第50文
sentence_id: sec04-50

> The second term, LKL, is the KL divergence between the posterior distributions of zk’s estimated by the encoder (i.e., qenc(zk|Xk)) and the prior p(zk). β [43] and λ [47] are hyperparameters to be tuned (see Section II-C for explanations).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-50

### 第51文
sentence_id: sec04-51

> We refer readers to Fig. 4 for a big picture of where the two loss terms act on the model.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-51

### 第52文
sentence_id: sec04-52

> Previous works that employ autoencoders for style transfer tasks [23], [59], [61] often suggested adding adversarial losses [24] on the latent space, so as to discourage it from storing style- related, or attribute-related, information.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-52

### 第53文
sentence_id: sec04-53

> However, a potential downside of this practice is that it introduces additional complications to the training of our Transformer-based network, which is already very complex itself.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-53

### 第54文
sentence_id: sec04-54

> We instead demonstrate that by using suitable β and λ to control the size of latent information bottleneck, both strong style transfer and good content preservation of input X can be accomplished without auxiliary training losses.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-54

### 第55文
sentence_id: sec04-55

> Calculation of Musical Attributes.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-55

### 第56文
sentence_id: sec04-56

> The attributes chosen for our task, rhythmic intensity (arhym) and polyphony (apoly), are able to be perceived easily by people without intensive training in music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-56

### 第57文
sentence_id: sec04-57

> Meanwhile, they are also important determin- ing factors of musical emotion.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-57

### 第58文
sentence_id: sec04-58

> To obtain the ordinal classes arhym and apoly of each bar, we first compute the raw scores srhym and spoly. • Rhythmic intensity score, or srhym, simply measures the percentange of sub-beats with at least one note onset, i.e.: srhym = 1 B B∑ b=1 1(nonset,b≥ 1), (27) where B is the number of sub-beats in a bar and 1(·) is the indicator function. • Polyphony score, or spoly, is a bit more implicit, and is defined as the average number of notes being hit (onset) or IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 10 Fig. 4: Architecture of MuseMorphose, a Transformer-based V AE model for fine-grained music style transfer. held (not yet released) in a sub-beat, i.e., spoly = 1 B B∑ b=1 (nonset,b +nhold,b).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-58

### 第59文
sentence_id: sec04-59

> (28) This makes sense since if there are more notes pressed simultaneously, the music would feel harmonically fuller.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-59

### 第60文
sentence_id: sec04-60

> After we collect all bar-wise raw scores from the dataset, we divide them into 8 bins with roughly equally many samples, resulting in the 8 classes of arhym and apoly.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-60

### 第61文
sentence_id: sec04-61

> For example, in our implementation, the cut-off srhym’s between the classes of arhym are: [.20,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-61

### 第62文
sentence_id: sec04-62

> 25,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-62

### 第63文
sentence_id: sec04-63

> 32,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-63

### 第64文
sentence_id: sec04-64

> 38,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-64

### 第65文
sentence_id: sec04-65

> 44,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-65

### 第66文
sentence_id: sec04-66

> 50,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-66

### 第67文
sentence_id: sec04-67

> 63], while the cut-offs for apoly are: [2.63, 3.06, 3.50, 4.00, 4.63, 5.44, 6.44].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-67

### 第68文
sentence_id: sec04-68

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

^sec04-68

### 第69文
sentence_id: sec04-69

> Both the encoder and decoder of our MuseMorphose model comprise 12 self- attention layers [12], which amount to 79.4 million trainable parameters in total.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-69

### 第70文
sentence_id: sec04-70

> More architectural details are displayed in Table V in the online supplemental materials.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-70

### 第71文
sentence_id: sec04-71

> For better training outcome, we introduce both cyclical KL annealing [48] and free bits [47] (both have been introduced in Sec. II-C) to our training objective (see Eq. (26)).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-71

### 第72文
sentence_id: sec04-72

> After some trial and error, we set βmax = 1, and anneal β, i.e., the weight on theLKL term, in cycles of 5,000 training steps.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-72

### 第73文
sentence_id: sec04-73

> The free bit for each dimension in zk is set to λ = 0.25.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-73

### 第74文
sentence_id: sec04-74

> This setup is referred to as preferred settings hereafter, for they strike a good balance between content preservation (i.e., fidelity) and diversity.11 We also train MuseMorphose with the pure AE objective (i.e.,β = 0, constant), and VAE objective (i.e.,β = 1, constant;λ = 0), to examine how the model behaves on the two extremes.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-74

### 第75文
sentence_id: sec04-75

> Also, to see how important it is to infuse conditions into all attention layers, we include a pre-attention12 baseline trained under the same latent space constraints (i.e., β,λ ) as the preferred settings.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-75

### 第76文
sentence_id: sec04-76

> Across all four settings, we do not add LKL in the first 10,000 steps, to make it easier for the decoder to exploit the latent space in the beginning.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-76

### 第77文
sentence_id: sec04-77

> 11Note that this is however judged by our ears.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-77

### 第78文
sentence_id: sec04-78

> 12Review Fig. 2a and Sec. III-B for definition Furthermore, we set K = 16 during training, meaning that we feed to the model a random 16-bar crop, truncated to maximum length T = 1,280, from each musical piece in every epoch.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-78

### 第79文
sentence_id: sec04-79

> This is done mainly to save memory and speed up training.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-79

### 第80文
sentence_id: sec04-80

> During inference, the model can still generate music of arbitrary length with a sliding window mechanism.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-80

### 第81文
sentence_id: sec04-81

> As a data augmentation measure, the key of each sample is transposed randomly in the range of ±6 half notes in every epoch.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-81

### 第82文
sentence_id: sec04-82

> The models are trained with Adam optimizer [51] and teacher forcing.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-82

### 第83文
sentence_id: sec04-83

> We use linear warm-up to increase the learning rate to 10−4 in the first 200 steps, followed by a 200k-step cosine decay down to 5× 10−6.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-83

### 第84文
sentence_id: sec04-84

> Model parameters are initialized from the gaussianN (0, 0.012).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-84

### 第85文
sentence_id: sec04-85

> Using a batch size of 4, we can fit our MuseMorphose into a single NVIDIA Tesla V100 GPU with 32GB memory.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-85

### 第86文
sentence_id: sec04-86

> For all three loss variants ( preferred settings, AE objective, VAE objective) alike, the training converges in less than 2 full days.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-86

### 第87文
sentence_id: sec04-87

> At inference time, we perform nucleus sampling [62] to sample from the output distribution at each timestep, using a softmax temperature τ = 1.2 and truncating the distribution at cumulative probability p = 0.9.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-87

### 第88文
sentence_id: sec04-88

> Due to the affinities in training objective and application, we implement MIDI-VAE [22] and Attr-Aware VAE [23] as baselines.13 Their RNN-based decoders, however, operates only on single bars (i.e.,Xk’s) of music.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-88

### 第89文
sentence_id: sec04-89

> Therefore, during inference, each bar is generated independently and then concatenated to form the full piece.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-89

### 第90文
sentence_id: sec04-90

> We deem this acceptable since the bar-level latent conditions zk’s should store sufficient information to link the piece together.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-90

### 第91文
sentence_id: sec04-91

> We follow their specifications closely, add all auxiliary losses as required, and increase their number of trainable parameters by enlarging the RNN hidden state for fair comparison with MuseMorphose.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-91

### 第92文
sentence_id: sec04-92

> The resulting number of parameters in our implementations of MIDI-VAE and Attr- Aware VAE, respectively, are 58.2 million and 60.0 million.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-92

### 第93文
sentence_id: sec04-93

> For fair comparison, in our implementation the two baseline models 13Optimus [33] is not included here since it was not designed for style transfer, and that its conditioning mechanism has been evaluated in Sec. III.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-93

### 第94文
sentence_id: sec04-94

> IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 11 are trained under the preferred settings for MuseMorphose, with teacher forcing as well.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-94

### 第95文
sentence_id: sec04-95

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

^sec04-95

### 第96文
sentence_id: sec04-96

> For this task, we consider generating expressive pop piano performances.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-96

### 第97文
sentence_id: sec04-97

> The pop piano MIDI dataset used is AILabs.tw-Pop1K7, which was released in [27].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-97

### 第98文
sentence_id: sec04-98

> According to [27], the piano performances in the dataset are originally collected from the Internet in the MP3 (audio) format.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-98

### 第99文
sentence_id: sec04-99

> They further employed Onsets and Frames piano transcription [5], madmom beat tracking tool [63], and chorder rule-based chord detection 14 to transcribe the audio into MIDI format with tempo, beat, and chord information.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-99

### 第100文
sentence_id: sec04-100

> AILabs.tw-Pop1K7 encompasses 1,747 songs, or 108 hours of music, in total.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-100

### 第101文
sentence_id: sec04-101

> We hold out 5% of the data (i.e., 87 songs) each for the validation and test sets.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-101

### 第102文
sentence_id: sec04-102

> We utilize the validation set to monitor the training process, and the test set to generate style-transferred music for further evaluation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-102

### 第103文
sentence_id: sec04-103

> The data representation for songs in AILabs.tw-Pop1K7 is largely identical to REMI [7] and the one used in Sec. III.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-103

### 第104文
sentence_id: sec04-104

> Differences include: (1) an extended set of CHORD tokens are used to mark the harmonic settings of each beat; (2) only a single piano track is present; and, (3) each bar contains 16 SUB-BEAT’s, rather than 32.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-104

### 第105文
sentence_id: sec04-105

> The vocabulary size here is hence reduced to 330.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-105

### 第106文
sentence_id: sec04-106

> Detail descriptions of all event tokens used are shown in Table VII in the online supplemental materials.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-106

### 第107文
sentence_id: sec04-107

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

^sec04-107

### 第108文
sentence_id: sec04-108

> Evaluation Metrics To evaluate the trained models, we ask them to generate style-transferred musical pieces, i.e., ˜X’s, based on 32-bar-long excerpts, i.e., X’s, drawn from the test set.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-108

### 第109文
sentence_id: sec04-109

> 15 Following the convention in text style transfer tasks [59], [61], the generated ˜X’s are evaluated according to: (1) their fidelity w.r.t. inputX; (2) the strength of attribute control given specified attributes ˜arhym k and ˜apoly k ; and, (3) their fluency.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-109

### 第110文
sentence_id: sec04-110

> In addition, we include a (4) diversity criterion, which is measured across samples generated under the same inputs X, ˜arhym k and ˜apoly k.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-110

### 第111文
sentence_id: sec04-111

> The experiments are, therefore, conducted under two settings: • Setting #1: We randomly draw 20 excerpts from the test set, each being 32 bars long, and randomly assign to them 5 sets of different attribute inputs, i.e., {˜arhym k, ˜apoly k }32 k=1, for a model to generate ˜X.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-111

### 第112文
sentence_id: sec04-112

> This would result in 20· 5 = 100 samples on which we may compute the fidelity, control, and fluency metrics. • Setting #2: We draw 20 excerpts as in setting #1; however, here, we assign only 1 set of attribute inputs to them each, and have the model compose 5 different versions of ˜X with exactly the same inputs.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-112

### 第113文
sentence_id: sec04-113

> By doing so, we would obtain 20· (5 ) = 200 pairs of generations on which we may compute the metrics on diversity.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-113

### 第114文
sentence_id: sec04-114

> Concerning the metrics, for fidelity and diversity, we directly employ the bar-wise chroma similarity and grooving similarity (i.e., simchr and simgrv) defined in Sec. III-C.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-114

### 第115文
sentence_id: sec04-115

> We prefer them to be higher in the case of fidelity, but lower in the case of diversity.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-115

### 第116文
sentence_id: sec04-116

> On the other hand, the metrics for control and fluency are defined in the following paragraphs.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-116

### 第117文
sentence_id: sec04-117

> 14https://github.com/joshuachang2311/chorder 15For better generation quality, during inference, we set the latent bar-level conditionszk =µk, i.e., we do not add the random noise drawn from σk.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-117

### 第118文
sentence_id: sec04-118

> Evaluation Metrics for Attribute Control.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-118

### 第119文
sentence_id: sec04-119

> Since our attributes are ordinal in nature, following [23], we may directly compute the Spearman’s rank correlation,ρ, between a specified input attribute class a and the attribute raw score s (see the definitions in Sec. IV-B, Calculation of Musical Attributes) computed from the resulting generation, to see if they are strongly and positively correlated.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-119

### 第120文
sentence_id: sec04-120

> Taking rhythmic intensity as an example, we define: ρrhym = SpearmanCorr(˜arhym,s rhym), (29) where ˜arhym’s are user-specified inputs, and srhym’s are com- puted from model generations given the ˜arhym’s.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-120

### 第121文
sentence_id: sec04-121

> The definition of ρpoly is similar.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-121

### 第122文
sentence_id: sec04-122

> Additionally, in the multi-attribute scenario, we want to avoid side effects when tuning one attribute but not the others.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-122

### 第123文
sentence_id: sec04-123

> More specifically, the model should be able to transfer an attribute a without affecting other attributes a′.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-123

### 第124文
sentence_id: sec04-124

> To evaluate this, we define another set of correlations, ρpoly|rhym and ρrhym|poly, as: ρpoly|rhym = SpearmanCorr(˜arhym,s poly), (30) and similarly for ρrhym|poly.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-124

### 第125文
sentence_id: sec04-125

> We prefer these correlations to be close to zero (i.e., |ρa′|a| as small as possible), which suggest more independent control of each attribute.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-125

### 第126文
sentence_id: sec04-126

> Evaluation Metric for Fluency.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-126

### 第127文
sentence_id: sec04-127

> In line with text style transfer research [59], [61], we evaluate the fluency of the generations by examining their perplexity (PPL), i.e., the exponentiation of entropy.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-127

### 第128文
sentence_id: sec04-128

> A low PPL means such a sequence is rather likely to be seen in a language.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-128

### 第129文
sentence_id: sec04-129

> (In our case, the language is pop piano music.) However, it is impossible to know the true perplexity of a language, so our best effort is to train a language model (LM) to check instead the perplexity for that LM to generate the sequence.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-129

### 第130文
sentence_id: sec04-130

> This estimated perplexity was proven to upper-bound the true perplexity [64].

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-130

### 第131文
sentence_id: sec04-131

> To this end, we train a stand-alone 24-layer Transformer decoder LM on the training set of AILabs.tw-Pop1K7, and compute the PPL of each (32-bar-long) generation ˜X with: PPL ˜X = exp(− T∑ t=1 logpLM(˜xt| ˜x<t)), (31) whereT is the length of ˜X, and pLM(·) is the probability given by the LM.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-131

### 第132文
sentence_id: sec04-132

> Note that PPL is the only piece-level metric used for our evaluation.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-132

### 第133文
sentence_id: sec04-133

> All other metrics are measured at bar level.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-133

### 第134文
sentence_id: sec04-134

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

^sec04-134

### 第135文
sentence_id: sec04-135

> Results and Discussion We commence with examining the models’ losses, which are displayed in Table III.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-135

### 第136文
sentence_id: sec04-136

> Comparing MuseMorphose ( preferred settings) and the RNN-based baselines, which are all trained under the same latent space KL constraints (i.e., free bits and cyclical scheduling on β), MuseMorphose attains lower validation reconstruction NLL and KL divergence at the same time.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-136

### 第137文
sentence_id: sec04-137

> This is likely due to both the advantage of looking at the entire sequence, a trait that RNNs do not have; and, that a Transformer decoder can more efficiently exploit the information from latent space when paired with our in-attention conditioning.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-137

### 第138文
sentence_id: sec04-138

> The latter argument can be supported by the considerably higher validation NLL of our IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 12 TABLE II: Evaluation results on the style transfer of pop piano performances ( ↓ /↑: the lower/higher the score the better).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-138

### 第139文
sentence_id: sec04-139

> Model Fidelity Control Fluency∗ Diversity simchr↑ simgrv↑ ρrhym↑ ρpoly↑ | ρpoly|rhym|↓ | ρrhym|poly|↓ PPL↓ simchr↓ simgrv↓ MIDI-V AE[22] 75.6 85.4.719.261.134.056 8.84 74.8 86.5 Attr-Aware V AE[23] 85.0 76.8.997.781.239.040 10.7 86.5 84.7 Ours, AE objective 98.5 95.7.181.154.058.072 6.10 97.9 95.4 Ours, V AE objective 78.6 80.7.931.884.038.003 7.89 73.2 84.9 Ours, pre-attention 49.7 71.5.962.921.035.044 7.33 45.4 76.8 Ours, preferred settings 91.2 84.5.950.885.023.016 7.39 87.1 87.6 ∗: For reference, the fluency computed on our test set (human-composed music) is 4.79.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-139

### 第140文
sentence_id: sec04-140

> TABLE III: Training and validation losses of models trained on AILabs.tw-Pop1K7 dataset.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-140

### 第141文
sentence_id: sec04-141

> The checkpoint used is the one with the lowest validation reconstruction NLL.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-141

### 第142文
sentence_id: sec04-142

> Model Recons.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-142

### 第143文
sentence_id: sec04-143

> NLL KL divergence Train Val.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-143

### 第144文
sentence_id: sec04-144

> Train Val.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-144

### 第145文
sentence_id: sec04-145

> MIDI-V AE[22] 0.676 0.894 0.697 0.682 Attr-Aware V AE[23] 0.470 0.688 0.710 0.697 Ours, AE objective 0.130 0.139 6.927 6.928 Ours, V AE objective 0.697 0.765 0.485 0.484 Ours, pre-attention 0.589 0.860 0.462 0.474 Ours, preferred settings 0.457 0.584 0.636 0.636 pre-attention baseline.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-145

### 第146文
sentence_id: sec04-146

> Next, turning attention to the three in- attention variants of MuseMorphose, we can observe clearly an inverse relationship between the amount of latent space constraint and reconstruction performance.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-146

### 第147文
sentence_id: sec04-147

> When the latent space is completely free (i.e., the AE objective variant), the NLL can be reduced easily to a very low level.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-147

### 第148文
sentence_id: sec04-148

> Yet, even when the strict VAE objective is used, MuseMorphose can still reach an NLL around those of the baselines.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-148

### 第149文
sentence_id: sec04-149

> Table II shows the evaluation results on our style transfer task.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-149

### 第150文
sentence_id: sec04-150

> Fidelity-wise, our model mostly surpasses the baselines under the preferred settings, except in simgrv, where it scores a little lower than MIDI-VAE.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-150

### 第151文
sentence_id: sec04-151

> Moreover, our AE objective variant sticks almost perfectly to the inputs, while VAE objective gets a much lower simchr, which is an adverse effect of strong latent space constraint.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-151

### 第152文
sentence_id: sec04-152

> Perceptually, we find that simchr < 80 is a level where a generation often does not feel like the same piece as the input anymore.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-152

### 第153文
sentence_id: sec04-153

> The pre-attention baseline, though achieving a fluency close to its in-attention counterparts, scores worse than both RNN-based methods on fidelity.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-153

### 第154文
sentence_id: sec04-154

> This echoes with its high reconstruction NLL, and shows that in-attention is an indispensable part of MuseMorphose.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-154

### 第155文
sentence_id: sec04-155

> Attribute control is the aspect where AE objective fails; meanwhile, MuseMorphose under preferred settings and VAE objective exhibit equally strong attribute control with ρrhym≈.95 andρpoly≈.90.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-155

### 第156文
sentence_id: sec04-156

> This suggests that, in the absence of style control-targeted losses, having a narrow enough latent space bottleneck is a key to successful style control.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-156

### 第157文
sentence_id: sec04-157

> When the latent space is unconstrained, as in the case of AE objective, the latent conditions may carry all necessary information for the decoder to reconstruct the music, rendering the other source of conditions, i.e., the attribute embeddings, which do not connect to the encoder, fruitless.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-157

### 第158文
sentence_id: sec04-158

> The KL divergence penalty that V AE imposes, on the other hand, forces disentanglement of conditions.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-158

### 第159文
sentence_id: sec04-159

> It implicitly allows only the information unrelated to user-controlled attributes to stay in the latent space, thereby 0 1 2 3 4 5 6 7.2.3.4.5.6.7 Rhythmic Int.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-159

### 第160文
sentence_id: sec04-160

> Polyphony MuseMorphose, preferred settings rhym = 0.95, | poly|rhym| = 0.023 0 1 2 3 4 5 6 7.2.3.4.5.6.7 Rhythmic Int.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-160

### 第161文
sentence_id: sec04-161

> Polyphony MuseMorphose, preferred settings poly = 0.885, | rhym|poly| = 0.016 Fig. 5: Mean attribute scores of MuseMorphose’s genera- tions, when controlling only rhythmic intensity (left), or only polyphony (right).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-161

### 第162文
sentence_id: sec04-162

> Plots for other settings/models are in the online supplemental.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-162

### 第163文
sentence_id: sec04-163

> (x-axis: controlled attribute class; y- axis left: srhym; y-axis right: spoly; shaded regions represent ±1 std from mean; class cut-offs for rhythmic intensity: [.20,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-163

### 第164文
sentence_id: sec04-164

> 25,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-164

### 第165文
sentence_id: sec04-165

> 32,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-165

### 第166文
sentence_id: sec04-166

> 38,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-166

### 第167文
sentence_id: sec04-167

> 44,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-167

### 第168文
sentence_id: sec04-168

> 50,.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-168

### 第169文
sentence_id: sec04-169

> 63]; class cut-offs for polyphony: [2.63, 3.06, 3.50, 4.00, 4.63, 5.44, 6.44].) necessitating attribute embeddings during reconstruction.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-169

### 第170文
sentence_id: sec04-170

> Com- paring with the baselines, MuseMorphose is the only model capable of tightly controlling both attributes, despite the closer competitor, Attr-Aware VAE, achieving a really high ρrhym.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-170

### 第171文
sentence_id: sec04-171

> We surmise that rhythmic intensity is an easier attribute for the models to capture, since it only involves counting the number of SUB-BEAT’s appearing in a bar.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-171

### 第172文
sentence_id: sec04-172

> However, although the RNN-based methods have satisfactory control on rhythmic intensity, the polyphony scores of their generations are more or less undesirably affected ( |ρpoly|rhym|≈.15 or.25) when only rhythmic intensity is tuned.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-172

### 第173文
sentence_id: sec04-173

> This is reasonable since the two musical attributes are correlated by nature (|ρpoly|rhym|, and |ρrhym|poly| computed from AILabs.tw-Pop1K7 are both about.3).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-173

### 第174文
sentence_id: sec04-174

> On the other hand, MuseMorphose (VAE and preferred settings) is able to maintain|ρpoly|rhym| and|ρrhym|poly|≤.05 while having a firm grip on both attributes, revealing its strengths of both strong and independent attribute control. Fig. 5 well visualizes such strengths.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-174

### 第175文
sentence_id: sec04-175

> Due to space constraint, more plots comparing the attribute controllability of different settings and models are shown in Fig. 8 in the online supplemental materials.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-175

### 第176文
sentence_id: sec04-176

> On fluency, MuseMorphose significantly ( p <.001) beats the previous works under all settings.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-176

### 第177文
sentence_id: sec04-177

> Diversity-wise, though our model does not seem to have an edge over them, we note that there exists an inherent trade-off between diversity and fidelity.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-177

### 第178文
sentence_id: sec04-178

> If we compare our preferred settings with Attr-Aware V AE, the closer competitor, we can notice that the margins by which MuseMorphose wins over Attr-Aware V AE on fidelity (6.2 for simchr; 7.7 for simgrv) is somewhat larger than those IEEE/ACM TRANSACTIONS ON AUDIO, SPEECH, AND LANGUAGE PROCESSING, VOL. #, NO. #, 13 by which it loses on diversity ( 0.6 for simchr; 2.9 for simgrv).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-178

### 第179文
sentence_id: sec04-179

> It is worth mentioning that manipulating the fidelity-diversity is possible both at training and inference time.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-179

### 第180文
sentence_id: sec04-180

> During training, we may adjust V AE-related hyperparameters like β and free bits (λ).

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-180

### 第181文
sentence_id: sec04-181

> The comparison between preferred settings and VAE objective offers us a glimpse of the resulting effect.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-181

### 第182文
sentence_id: sec04-182

> During in- ference, to boost diversity, we may draw noises from std vectors (i.e.,σk’s, which may be enlarged or shrunk by multiplying by a constant) and add them to latent conditions, increase sampling temperature, or, alter the distribution truncation point for nucleus sampling.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-182

### 第183文
sentence_id: sec04-183

> The respective impact of these measures is an interesting direction for future studies.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-183

### 第184文
sentence_id: sec04-184

> To show that MuseMorphose is able to perform style transfer on arbitrarily long music excerpts, we run evaluation on 8 ∼96 bar-long generations by our preferred settings model.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-184

### 第185文
sentence_id: sec04-185

> The results are plotted in Fig. 7 in the online supplemental.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-185

### 第186文
sentence_id: sec04-186

> The scores stay rather consistent as generation length increases, except for slight downward trends of attribute control and grooving diversity.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-186

### 第187文
sentence_id: sec04-187

> These trends are reasonable since the higher number of bar-level blueprints given to the model could collectively place stronger restrictions on the generated content.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-187

### 第188文
sentence_id: sec04-188

> To summarize, our MuseMorphose model, underpinned by Transformers and the in-attention conditioning mechanism, outperforms both baselines and ticks all the boxes in our con- trollable music generation task—in particular, it accomplishes high fidelity, strong and independent attribute control, good sequence-level fluency, and adequate diversity, all at once.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-188

### 第189文
sentence_id: sec04-189

> Nevertheless, we also emphasize that using a combination of V AE training techniques, i.e., cyclical KL annealing and free bits, and picking suitable values for the hyperparameters β and λ, are indispensable to the success of MuseMorphose.

日本語訳:
- 未記入

解説:
要点:
- 未記入

論文全体での役割:
- 未記入

具体例・直感:
- 未記入

^sec04-189

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
