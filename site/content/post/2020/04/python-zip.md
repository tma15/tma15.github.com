---
title: "【Python】zip, zip_longestの違い、同じ長さの入力を前提としたzip_longestの使用"
date: 2020-04-07T17:23:57+09:00
categories:
- python
tags:
- python
keywords:
- python
thumbnailImage: img/python-logo-master-v3-TM.png
thumbnailHeight: 200px
---



本記事ではPythonにおいて複数の入力を列挙する関数である`zip`、`zip_longest`およびそれらの違いを紹介します。
また、これらの関数は入力の長さが異なっていても動作するため、
同じ長さを保証するように入力の要素を列挙する方法も紹介します。

<!--more-->
<!--adsense-->
<!--toc-->

本記事ではPython 3.6.6を利用しています。

## zipの使用例
`zip`は与えられたリストや文字列などのイテラブルから要素のタプルを返すイテレータを作成します。

```python
In [1]: for (x, y) in zip('abc', '123'):
   ...:     print(x, y)
   ...:
a 1
b 2
c 3
```

`zip`はイテラブルの中で最短の長さのイテレータを返す点に注意が必要です。
以下の様に`abc`、`12`の二つの文字列を与えると、長さが2のイテレータを作成します。

```python
In [2]: for (x, y) in zip('abc', '12'):
   ...:     print(x, y)
   ...:
a 1
b 2
```

Pythonの[ドキュメント](https://docs.python.org/3/library/functions.html#zip)では`zip`に関して以下のように説明があります。

> zip() should only be used with unequal length inputs when you don’t care about trailing, unmatched values from the longer iterables. If those values are important, use itertools.zip_longest() instead.

長さが異なる入力に対して`zip`を使う場合は、長いイテラブルの終わりのほうの要素が使われないことに注意が必要です。それが困る場合は`itertools.zip_longest`を使うことが推奨されています。


## itertools.zip_longestの使用例
`zip`と似た`zip_longest`という関数も利用できます。
`zip_longest`は`zip`と異なり、最長のイテラブルの長さのイテレータを作成します。
最長のイテラブル以外のものについて、長さを超えた場合の要素はデフォルトでは`None`が返ってきます。

```python
In [3]: import itertools

In [4]: for (x, y) in itertools.zip_longest('abc', '12'):
   ...:     print(x, y)
   ...:
a 1
b 2
c None
```

`None`以外の他の値を返すようにしたい場合は`fillvalue`という引数を与えます。

```python
In [5]: for (x, y) in itertools.zip_longest('abc', '12', fillvalue='O'):
   ...:     print(x, y)
   ...:
a 1
b 2
c O
```

上記のように`itertools.zip_longest`では最長の入力に合わせてイテレータを作成することができます。


## iterablesが異なる長さの場合エラーを出すようにzip_longestを使用する
上記で紹介したように、`zip`は入力の長さが異なっていた場合に、最短の入力の長さのイテレータを作成します。
一方で`itertools.zip_longest`は最長の入力の長さのイテレータを作成します。
そのため、これら2つの関数を利用するときに、入力の長さが同じことを想定しているにもかかわらず、入力の長さが異なっていても、プログラムは動作する可能性があり、バグの原因となることもあると思います。

そこで、`zip_longest`に与える入力の長さが等しいことを保証したい場合を考えます。
単純には`zip_longest`に入力する前にすべてのイテラブルの長さが等しいことを確認すれば良いですが、
イテレータを入力とする場合、`len()`で長さを取得できません。

イテレータが入力として与えられても、長さが等しくない場合にエラーを出せるようにするために、`zip_longest`を使って以下の様な関数を作成します。


```python
In [1]: import itertools

In [2]: def zip_equal(*iterables):
   ...:     sentinel = object()
   ...:     for combination in itertools.zip_longest(*iterables, fillvalue=sentinel):
   ...:         if sentinel in combination:
   ...:             raise ValueError('iterables have different lengths')
   ...:         yield combination
   ...:
```

この関数では`fillvalue`で指定した要素が`zip_longest`によって得られたタプルに含まれていた場合、エラーを出すようにしています。`fillvalue`があるということはイテラブルの長さが等しくないことを表すため、このエラーはイテラブルの長さが等しくない場合に出ます。


長さが等しい入力とそうでない入力を与えて結果を確認します。

```python
In [3]: for (x, y) in zip_equal('abc', '123'):
   ...:     print(x, y)
   ...:
a 1
b 2
c 3

In [4]: for (x, y) in zip_equal('abc', '12'):
   ...:     print(x, y)
   ...:
a 1
b 2
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-4-d2760dd8dd39> in <module>
----> 1 for (x, y) in zip_equal('abc', '12'):
2     print(x, y)
3

<ipython-input-2-2f6da01ba3db> in zip_equal(*iterables)
3     for combination in itertools.zip_longest(*iterables, fillvalue=sentinel):
4         if sentinel in combination:
----> 5             raise ValueError('iterables have different lengths')
6         yield combination
7

ValueError: iterables have different lengths
```

同じ長さの入力を与えた場合は処理が終了し、そうでない場合はエラーを出すことができます。
この関数は必ず入力の長さが同じであることを保証したい場合におすすめの使用方法です。

## まとめ
本記事ではPythonにおいて複数の入力を列挙する関数である`zip`、`zip_longest`について紹介しました。
また入力の長さが等しいことを保証するような利用方法について解説しました。

最後に、本記事を書くにあたり参考にした記事を以下に掲載します。

[zip iterators asserting for equal length in python](https://stackoverflow.com/questions/32954486/zip-iterators-asserting-for-equal-length-in-python)



