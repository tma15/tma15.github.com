+++
tags  = [ "python", ]
title = "Induced SortingをPythonで書いた"
date = "2014-05-07"
aliases = ["/blog/2014/5/induced_sorting_py/"]
+++


「高速文字列解析の世界」を一旦通読したので、実際に手を動かしてみた。
Induced Sortingは効率的に接尾辞配列を構築するアルゴリズム。
詳細はこの本を始め、下の参考にあるエントリなどが個人的に参考になった。

<div align="center">
<iframe src="http://rcm-fe.amazon-adsystem.com/e/cm?t=takuya6315-22&o=9&p=8&l=as1&asins=4000069748&ref=qf_sp_asin_til&fc1=000000&IS2=1&lt1=_blank&m=amazon&lc1=0000FF&bc1=000000&bg1=FFFFFF&f=ifr" style="width:120px;height:240px;" scrolling="no" marginwidth="0" marginheight="0" frameborder="0"></iframe>
</div>

GitHubにコードを上げた ([sais.py](https://github.com/tma15/tma15Str/blob/master/sais.py))。

## 参考
- [Suffix Array を作る - SA-IS の実装](http://blog.beam2d.net/2011/08/suffix-array-sa-is.html)
- [https://github.com/beam2d/sara](https://github.com/beam2d/sara)
- [SA-IS: SuffixArray線形構築](http://d.hatena.ne.jp/sile/20101213/1292190698)

実装時にはやはり元の論文を読まないとよくわからなかった。

- [Two Efficient Algorithms for Linear Time Suffix Array Construction](https://www.google.co.jp/url?sa=t&rct=j&q=&esrc=s&source=web&cd=1&cad=rja&uact=8&ved=0CDEQFjAA&url=https%3A%2F%2Fge-nong.googlecode.com%2Ffiles%2FTwo%2520Efficient%2520Algorithms%2520for%2520Linear%2520Time%2520Suffix%2520Array%2520Construction.pdf&ei=zCpqU9WkGor-8QXIoYDQBA&usg=AFQjCNECfjoa7Bg_ep0326micFbio0UCgw&sig2=OpSYI5Z01mLRBR4Gbwwbvg&bvm=bv.66111022,d.dGc)


