+++
date = "2015-11-29T09:19:21+09:00"
draft = false
title = "links"

+++

#### クラスタリング
- Percy Liang and Dan Klein, "Online EM for Unsupervised Models", 2009, NAACL. ([pdf](https://www.aclweb.org/anthology/N/N09/N09-1069.pdf)) EMアルゴリズムをオンライン化

#### オンライン学習
- Koby Crammer, Alex Kulesza, and Mark Dredze. "Adaptive Regularization of Weight Vectors". Machine Learning. 2013. ([pdf](http://web.eecs.umich.edu/~kulesza/pubs/arow_mlj13.pdf)) AROWを多値分類に拡張する

#### 構造学習
- Michael Collins. "Discriminative Training Methods for Hidden Markov Models: Theory and Experiments with Perceptron Algorithms". EMNLP. 2012. ([pdf](http://www.cs.columbia.edu/~mcollins/papers/tagperc.pdf)) 構造化パーセプトロンを提案する
- Michael Collins and Brian Roark. "Incremental Parsing with the Perceptron Algorithm". ACL. 2004. ([pdf](http://www.aclweb.org/anthology/P04-1015)) 構造化パーセプトロンの学習をearly updateをして高速化する
- Yue Zhang and Stephen Clark. "A Tale of Two Parsers: investigating and combining graph-based and transition-based dependency parsing using beam-search". EMNLP. 2008. ([pdf](http://www.aclweb.org/anthology/D08-1059.pdf)) 構文解析を構造化パーセプトロンにより学習＋ビームサーチ
- Liang Huang, Suphan Fayong, and Yang Guo. "Structured Perceptron with Inexact Search". NAACL. 2012. ([pdf](http://www.aclweb.org/anthology/N/N12/N12-1015.pdf)) 構造化パーセプトロンの探索の近似に収束の保証をする


#### 並列/分散学習
- Ryan McDonald, Keith Hall, and Gideon Mann. "Distributed Training Strategies for the Structured Perceptron". NAACL. 2010. ([pdf](http://www.cslu.ogi.edu/~bedricks/courses/cs506-pslc/articles/week3/dpercep.pdf)) 構造化パーセプトロンを分散環境で学習する
- Kai Zhao and Liang Huang, "Minibatch and Parallelization for Online Large Margin Structured Learning", NAACL, 2013. ([pdf](http://www.aclweb.org/anthology/N13-1038)) 構造化パーセプトロン、MIRAをミニバッチ化して並列環境で学習する

#### その他
- Katja Filippova and Yasemin Altun. "Overcoming the Lack of Parallel Data in Sentence Compression". EMNLP. 2013. ([pdf](http://www.aclweb.org/anthology/D13-1155)) 原文と圧縮文のコーパスをウェブから収集し、教師あり学習で文圧縮する。 
- Kevin Gimpel, Dhruv Batra, Chris Dyer, and Gregory Shakhnarovich. "A Systematic Exploration of Diversity in Machine Translation". EMNLP. 2013. ([pdf](http://ttic.uchicago.edu/~gregory/papers/emnlp2013diversity.pdf)) 多様性の観点で貪欲的にn-best解を探索する

#### 開発関係
- [Automakeでmakeする](http://www.02.246.ne.jp/~torutk/cxx/automake/automake.html)


#### 言語資源のリンク
- [表記統合辞書](http://www2.ninjal.ac.jp/lrc/index.php?%A1%D8%C9%BD%B5%AD%C5%FD%B9%E7%BC%AD%BD%F1%A1%D9)

#### チュートリアルのリンク
- [Semantic Parsing with Combinatory Categorial Grammars](http://yoavartzi.com//pub/afz-tutorial.acl.2013.pdf)
  - ACL2013でのチュートリアル
  - Yoav Artzi, Nicholas FitzGerald and Luke Zettlemoyer
- [Graham Neubig - チュートリアル資料](http://www.phontron.com/teaching.php?lang=ja)
- [超高速テキスト処理のためのアルゴリズムとデータ構造](http://www.ss.cs.tut.ac.jp/nlp2011/nlp2010_tutorial_okanohara.pdf)
  - オンライン学習、データ構造の色々
  - Averaged Perceptronの効率的な計算方法

#### 個人HPのリンク
- [John Langford](http://hunch.net/~jl/)
- [Koby Crammer](http://webee.technion.ac.il/people/koby/)
- [Michael Collins](http://www.cs.columbia.edu/~mcollins/)
- [Percy Liang](http://cs.stanford.edu/~pliang/)
- [Raymond J. Mooney](https://www.cs.utexas.edu/~mooney/)
- [Ryan McDonald](http://www.ryanmcd.com/)
