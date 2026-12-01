---
title: "【PyTorch】DataLoaderのミニバッチ化の仕組み"
date: 2020-05-02T16:26:18+09:00
categories:
- python
- pytorch
tags:
- python
- pytorch
keywords:
- python
- pytorch
thumbnailImage: /img/2020/pytorch-logo.png
thumbnailHeight: 300px
---


PyTorchではDataLoaderを使うことで読み込んだデータから自動でミニバッチを作成することができます。
DataLoaderを使いこなすことで、ニューラルネットワークの学習部分を簡単に書くことができます。
本記事ではPyTorchのDataLoaderがミニバッチを作成する仕組みについて解説します。

<!--more-->
<!--toc-->


DataLoaderでは以下のような引数を受け付けます。

```python
DataLoader(dataset, batch_size=1, shuffle=False, sampler=None,
           batch_sampler=None, num_workers=0, collate_fn=None,
           pin_memory=False, drop_last=False, timeout=0,
           worker_init_fn=None)
```

本記事では主に`dataset`、`sampler`、`batch_sampler`、`collate_fn`が関連します。

<!--adsense-->

## Dataset
`dataset`はmap-styleとiterable-styleの二種類あり、これらは利用目的に合わせて使い分けます。

### Map-style dataset
`__getitem__`と`__len__`を実装しているランダムアクセス可能なオブジェクトです。
`__getitem__`の引数が整数ではなくても良いのでmap-styleと呼んでいます。

### Iterable-style dataset
`__iter__`を実装し、`IterableDataset`を継承したシーケンシャルアクセスが可能なオブジェクトです。
map-styleのようにランダムアクセスが難しい場合（例えば、データがメモリに乗り切らない場合）に適しています。
iterable-styleではユーザがデータの順序を実装する必要があります。


## Dataloderによるデータのミニバッチ化
PyTorchのDataLoaderは読み込んだデータを自動でミニバッチ化する機能が有効となっています。
これPyTorchの[ドキュメント](https://pytorch.org/docs/stable/data.html)ではAutomatic batchingと呼ばれています。
この章ではAutomatic batchingが有効時と無効時での挙動の違いについて解説します。


### Automatic batching有効時の挙動
DataLoaderでは個別のデータを自動でミニバッチ化できます。
このとき、DataLoaderはそれぞれのdatasetに対して、以下のように`batch_sampler`からミニバッチを構成する<strong><font color="red">データのリスト</font></strong>を`collate_fn`へ与えます。

Map-style:
```python
for indices in batch_sampler:
    yield collate_fn([dataset[i] for i in indices])
```

Iterable-style:
```python
dataset_iter = iter(dataset)
for indices in batch_sampler:
    yield collate_fn([next(dataset_iter) for _ in indices])
```

デフォルトの`collate_fn`は次のような挙動となります。

- 最初の次元にbatchを表す次元を追加する。
- NumPyのarrayやPythonの数値のlistをPyTorchのTensorに変換する。
- データの型はそのまま保持する。例えば、入力がdict型であれば、出力はdict型のまま、ただし、valueはTensorとして返す。

### Automatic batching無効時の挙動
すでにバッチ化されたデータを読み込みたい、ミニバッチ学習を利用したくない、等の場合にはautomatic batchingを無効化することもできます。
`batch_size`と`batch_sampler`がともに`None`のとき (`batch_sampler`のデフォルト値は`None`)、automatic batchingは無効化されます。
Automatic batchingが無効化されているときは、`sampler`は<strong><font color="red">データを一つ</font></strong>サンプリングして`collate_fn`へ与えます。

Map-style:
```python
for index in sampler:
    yield collate_fn(dataset[index])
```

Iterable-style:
```python
for data in iter(dataset):
    yield collate_fn(data)
```

## おわり
本記事ではPyTorchのDataLoaderにおけるミニバッチ化の仕組みについて解説しました。
automatic batchingはデフォルトで有効になっているため、DataLoaderを使いこなすことでユーザは少ない手間で学習部分を記述できます。
またautomatic batchingを無効にした時の挙動についても説明しました。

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
