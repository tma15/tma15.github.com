---
title: "【PyTorch】不要になった計算グラフを削除してメモリを節約"
date: 2020-08-22T13:27:43+09:00
categories:
- pytorch
- python
tags:
- pytorch
- python
keywords:
- pytorch
- python
thumbnailImage: /img/2020/pytorch-logo.png
thumbnailHeight: 300px
---



本記事ではPyTorchを使ったニューラルネットワークの学習において、不要な計算グラフを削除することでできるだけメモリを節約するための方法を紹介します。
本記事を読むことで、少しでもGPUメモリの不足によるout of memoryエラーを減らしたり、よりバッチサイズを大きくしたりして学習を実施できるようになります。

<!--more-->
<!--toc-->
<!--adsense-->

## 計算グラフ
{{< image classes="fancybox center clear" src="/img/2020/08/22/computation-graph.png" title="線形変換によって得られる計算グラフの例。ここでは*は行列積、+は要素和を表す関数とします。" >}}

順伝搬処理は計算グラフを構築します。
たとえば以下の線形変換を例にします。
$$\mathbf{y}=\mathbf{W}\mathbf{x} + \mathbf{b}$$
$\mathbf{W}$と$\mathbf{b}$は線形変換のパラメータで、$\mathbf{x}$は入力とします。

上記図では$\mathbf{y}$を得るために、まず$\mathbf{W}$と$\mathbf{x}$の行列積 ($*$) を計算して、その計算結果に対して$\mathbf{b}$との要素和 ($+$) を得た結果が$\mathbf{y}$になることを表しています。

この計算グラフは誤差逆伝搬でパラメータの勾配を計算する際に用いられます。
たとえば損失関数から得られた値をEとすると、$\mathbf{W}$について勾配は以下のようになります。
$$
\begin{eqnarray}
\frac{\nabla E}{\nabla \mathbf{W}} &=& \frac{\nabla E}{\nabla \mathbf{y}} \frac{\nabla \mathbf{y}}{\nabla \mathbf{W}} \\\\
                                   &=& \frac{\nabla E}{\nabla \mathbf{y}} \mathbf{x}
\end{eqnarray}
$$
このことから、$\mathbf{y}$に対する勾配と$\mathbf{x}$がわかれば、$\mathbf{W}$に対する勾配を計算できます。

計算グラフは、ノードがデータあるいは関数で、エッジが入力・出力を表すようなグラフです。
そのため、あるノードの入力となったすべてのノードを得ることができます。
たとえば、行列積 ($*$) を計算する際に利用した入力として$\mathbf{W}$と$\mathbf{x}$を取得できます。

また、出力から順に勾配を計算することで、$\mathbf{y}$に対する勾配はすでに計算されています。

これらのことから、$\mathbf{W}$に対する勾配は計算グラフを使うことで効率的に計算できます。

別の見方をすると、計算グラフは順伝搬処理で計算した中間結果を保持しています。
そのため、計算グラフを保持するための消費メモリも少なくありません。

## 不要な計算グラフがメモリ上に残る理由
ここからPyTorchでの話に入っていきます。
ニューラルネットワークの学習では`while`文や`for`文でミニバッチデータを取得し、損失を得るという場合があると思います。
ここでは以下のように繰り返し入力を与えて、得られた結果を`loss`に代入する場合を考えます。

```python
while True:
    loss = model(input)
    loss.backward()
    optimizer.step()
```

この処理でどのようなことが起きているか、細かく見ていきます。

1. 1回目の順伝搬処理 (`model(input)`) により、i) modelのパラメータ + ii) 損失を得るために構築された計算グラフがメモリ上に構築されます。

2. その後、1回目に構築された計算グラフは`loss = model(input)`によって`loss`に代入されます。この計算グラフはメモリ上に存在したまま、2回目の計算グラフの構築が始まります

3. 誤差逆伝播 (`loss.backward()`) を実行し、パラメータを更新 (`optimizer.step()`) します。

4. 2回目の順伝搬処理、つまり`model(input)`の実行後、 **i) modelのパラメータ + ii) 2回目の`model(input)`で構築された計算グラフ + iii) 1回目の`model(input)`で構築された計算グラフ** がメモリ上に存在します

5. `loss = model(input)` によって、2回目の損失が`loss`に代入され、ここで1回目の損失を得るために構築された計算グラフは削除されます

3回目の順伝搬処理からは、3., 4., 5.の繰り返しになります。

ここで、 **ステップ4において、計算グラフが2つ存在する** ことになります。
計算グラフは勾配を求めるために用いるものなので、誤差逆伝播を実行した計算グラフは不要にも関わらず、メモリを消費してしまいます。

## 不要な計算グラフを削除してメモリを節約する
できるだけGPUの無駄なメモリ消費を減らしたい場合、以下のように1行加えるだけで不要な計算グラフを削除できます。

```python
while True:
    loss = model(input)
    loss.backward()

    del loss  # 誤差逆伝播を実行後、計算グラフを削除

    optimizer.step()
```

前述したように、誤差逆伝搬によりパラメータの勾配が得られたら、その計算グラフは不要になります。
上記例だと`loss.backward()`を実行後に`del loss`とすることで、不要になった計算グラフを削除できます[^footnote_fairseq]。

## おわり
本記事ではニューラルネットワークの学習時におけるメモリ節約のテクニックとして、不要になった計算グラフを削除する方法を紹介しました。
限られたメモリで大きなミニバッチサイズでの学習をする方法も紹介しているので、よろしければこちらも読んでみてください。

[【PyTorch】限られたメモリにおける大きなバッチサイズでの学習]({{<ref "../04/pytorch-large-batch-training.md">}})


最後に本記事を書くにあたり参考にした記事を参照します。

[Calling loss.backward() reduce memory usage?](https://discuss.pytorch.org/t/calling-loss-backward-reduce-memory-usage/2735/5)


<!-- START MoshimoAffiliateEasyLink -->
<script type="text/javascript">
(function(b,c,f,g,a,d,e){b.MoshimoAffiliateObject=a;
b[a]=b[a]||function(){arguments.currentScript=c.currentScript
||c.scripts[c.scripts.length-2];(b[a].q=b[a].q||[]).push(arguments)};
c.getElementById(a)||(d=c.createElement(f),d.src=g,
d.id=a,e=c.getElementsByTagName("body")[0],e.appendChild(d))})
(window,document,"script","//dn.msmstatic.com/site/cardlink/bundle.js?20210203","msmaflink");
msmaflink({"n":"PyTorch実践入門 (Compass Booksシリーズ)","b":"","t":"","d":"https://m.media-amazon.com","c_p":"","p":["/images/I/51E2sYet0gL._SL500_.jpg"],"u":{"u":"https://www.amazon.co.jp/dp/B08V8HFCPZ","t":"amazon","r_v":""},"v":"2.1","b_l":[{"id":1,"u_tx":"Amazonで見る","u_bc":"#f79256","u_url":"https://www.amazon.co.jp/dp/B08V8HFCPZ","a_id":2804724,"p_id":170,"pl_id":27060,"pc_id":185,"s_n":"amazon","u_so":1}],"eid":"p0H9m","s":"s"});
</script>
<div id="msmaflink-p0H9m">リンク</div>
<!-- MoshimoAffiliateEasyLink END -->


[^footnote_fairseq]: Facebookが開発している系列変換のためのPyTorchライブラリ fairseq でも使われているテクニックです: https://github.com/pytorch/fairseq/commit/6b54873c417460ad1c6a10593977eba6947b0fd6
