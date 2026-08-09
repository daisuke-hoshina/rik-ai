---
paper_id: paper-2007-transposition-invariant-self-similarity-matrices
section_id: audio-structure-analysis
section_order: 3
title: Audio Structure Analysis
status: draft
coverage_status: source_extracted_auto
source_sentence_count: 26
created: 2026-04-19
updated: 2026-04-19
---

# Audio Structure Analysis

## 精読

### 第1文
sentence_id: sec03-01

> We will now sketch, how transposition-invariant self- similarity matrices can be used for efficient audio struc- ture analysis.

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

> Here, the goal is to automatically extract the repetitive structure or, more generally, the musical form of the underlying piece of music, see, e. g., [1, 2, 4, 6].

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

> In our experiments, we used an implementation of the ap- proach described in [6], which computes groups of audio segments within an audio file that are similar in harmonic progression.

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

> This is achieved by running through the fol- lowing general steps: 1.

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

> Extract chroma-based features from the audio sig- nal and compute the transposition-invariant self- similarity matrix σmin(S) as well as the transposi- tion index matrix I.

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

> By incorporating contextual information at various tempo levels into the cost measure, the structural properties of the matrix are enhanced, see [5].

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

> 2.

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

> Extract off-diagonal paths from σmin(S) using a greedy strategy.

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

> Each path encodes a pair of sim- ilar segments.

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

> This step takes care of relative differ- ences in the tempo progression between musically similar segments.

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

> 3.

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

> Derive the global repetitive structure from the sim- ilarity pairs by using suitable clustering techniques.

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

> In particular, we employ a one-step transitivity clus- tering procedure, which balances out the inconsis- tencies introduced by inaccurate and incorrect path extractions, see [6].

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

> As output, the algorithm delivers a list of groups with each group representing a set of mutually similar audio segments.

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

> The final result for the Beethoven example is shown in Figure 1 (d).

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

> Each of the six rows corresponds to a group of mutually similar audio segments, where each segment is represented by a gray bar.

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

> For example, the first row reveals the similarity between the exposition A1 and its repetition A2.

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

> The second row reveals the simi- larity between the three U-parts corresponding to the sec- ond theme, where U3 is a transposed version of U1 and U2.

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

> Note that this similarity group is not detected when using the conventional self-similarity matrix S, cf.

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

> Fig- ure 1 (c).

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

> Furthermore, the fourth row, which consists of 8 segments, reveals some interesting substructure: the slow introduction R1 (first measure) of the “Tempest” is repeated several times throughout the piece in different keys.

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

> Similarly, Figure 2 (d) shows the final result of the extracted global repetitive structure for the song “In the year 2525”.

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

> The first row encodes a group of eight mu- tually similar audio segments, which are exactly the eight B-parts.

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

> In contrast, when using the conventional self- similarity matrix S, this group is split up into three dif- ferent groups as illustrated by Figure 2 (c).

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

> Furthermore, the second and third row of Figure 2 (d) reveal some su- perstructure, which are not present in Figure 2 (c).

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

> For example, the second row reveals the similarity between B0 3B0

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

## 全体の流れ

- PDF から原文を自動抽出した下書き。要整理。
