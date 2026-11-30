+++
tags  = [ "paper", ]
title = "Active Sampling for Entity Matching (KDD 2012)を読んだ"
date = "2013-08-03"
aliases = ["/blog/2013/8/active-sampling-for-entity-matching/"]
+++


proceeding ([pdf](http://ilpubs.stanford.edu:8090/1036/1/main.pdf)),
slide ([html](http://shrdocs.com/presentations/9266/index.html)),
journal ([pdf](http://ilpubs.stanford.edu:8090/1056/1/acmsmall-main.pdf))

KDD 2012の時点では元々Yahoo! Researchにいた著者らがjournalでは所属がみんなばらばらになっているので興味があって調べてみたけど、
マリッサ・メイヤーのYahoo! CEO就任は[2012年7月17日](http://ja.wikipedia.org/wiki/%E3%83%9E%E3%83%AA%E3%83%83%E3%82%B5%E3%83%BB%E3%83%A1%E3%82%A4%E3%83%A4%E3%83%BC)、KDD 2012は[2012年8月中旬](http://kdd2012.sigkdd.org/)、
おそらくその後にjournalを出しているのでマリッサ・メイヤーの就任は転職に影響したのだろうかという
余計な詮索をしていた。
journalのpublish dateはMarch 2010となっているけどreferenceにはそれ以降の論文もあるし、
これは2010に出たjournalではないらしくて時系列がどうなっているのか混乱した。

## 概要
entity matchingでは正例に対して負例がとても多く、学習にはprecisionがしきい値以上であるような
制約を満たすようにrecallを最大化するactive learningアルゴリズムが提案されている。
ただ先行研究のアルゴリズムはlabel complexity、computational complexityともに高いので
提案手法では近似的にprecision制約付きのrecall問題を解く方法を提案してそれが先行研究
に比べて早く、しかも精度もよく学習できることを示している。

## 発表資料

<div align="center">
<iframe class="scribd_iframe_embed" src="http://www.scribd.com/embeds/157827725/content?start_page=1&view_mode=slideshow&access_key=key-1si7srgey3zm82empzuw&show_recommendations=false" data-auto-height="false" data-aspect-ratio="1.29971181556196" scrolling="no" id="doc_66221" width="700" height="500" frameborder="0"></iframe>
</div>

以下メモ。

## Convex hull algorithm
<div align="center">
	<img src="http://farm6.staticflickr.com/5547/9425716409_040e6eba48.jpg" width="500" height="375">
</div>
precisionの制約付きrecall最大化問題を解きたいのだけど、制約があると面倒なのでラグランジュの未定乗数法
のようにして問題から制約を取り除く。
また分類器の空間Hは次元数に対して指数的に増加するのでそこで探索するのを避けて、分類器を
recall、precisionの空間に写像して、写像した空間P={(X(h), y(h)):h∈H}で探索をおこなう。
探索には二分探索を用い反復的に0-1 lossを最小化する問題をactive learningアルゴリズムによって解いている。
ここで、active learningはどんなものでも良くてblack boxとして扱うことが出来る。

## Rejection sampling algorithm
black boxの学習をおこなう前に呼び出されるアルゴリズム。
気持ちを理解するには[Machined Learnings: Cost-Sensitive Binary Classification and Active Learning](http://www.machinedlearnings.com/2012/01/cost-sensitive-binary-classification.html)が詳しい。
要約すると分類器の学習にはfalse positiveやfalse nagativeに対してどちらをより優先して
少なくするような重み付けをした目的関数を最適化する方法があるのだが、この重みはラベル
が付いていないサンプルに関しては人間にラベルの問い合わせをおこなわないとできない (正解
が正例、 負例のどちらかがわからないとα、1-αのどちらを掛けたらよいか決められない) 。
今の状況では、active learningのアルゴリズムがラベルの問い合わせをおこなったサンプル
についてのみ正解のラベルがわかっている。そこで、ラベルの問い合わせをしたサンプルのみ
正例の場合は確率α、負例の場合は確率1-αで訓練データとして扱い、そうでなければ棄却をする。
棄却されなかったサンプルの集合の期待値を計算するともとの目的関数と同じになる。

この方法はラベルがわかっている場合には馬鹿馬鹿しい方法に見えるけど、ラベルが一部しか
見えない場合には現実的な方法である。

## 合わせて読みたい
[コンピュータが政治をする時代(あるいは，行列とテキストの結合モデル)について - a lonely miner](http://conditional.github.io/blog/2013/08/03/joint-modeling-of-a-matrix-with-associated-text-via-latent-binary-features/)



