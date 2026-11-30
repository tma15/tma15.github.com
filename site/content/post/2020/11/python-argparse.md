---
title: "【Python】argparseの使い方 (入門編)"
date: 2020-11-14T15:01:41+09:00
categories:
- python
tags:
- python
keywords:
- python
thumbnailImage: img/python-logo-master-v3-TM.png
thumbnailHeight: 200px
---


[argparse](https://docs.python.org/ja/3/library/argparse.html)はPythonプログラムを実行する際の引数を解析し、それらの引数をPythonプログラム内部で利用できるようにするためのライブラリです。
コマンドラインから引数を受け付けるように実装することで、汎用性が高いプログラムを提供できるようになります。
本記事ではargparseの使い方の中でもよく使う基本的な利用方法をサンプルコード付きでまとめました。

<!--more-->
<!--toc-->
<!--adsense-->

## パーサを作成して引数を解析する
```python
import argparse
```

```python
parser = argparse.ArgumentParser('Example program')

# この部分に後ほど引数を定義していきます

args = parser.parse_args()
```

`parser.parse_args()`で得られた値に引数を解析した結果が格納されます。
このプログラムを`ap.py`として以降説明します。

このプログラムを`-h`という引数を与えて実行すると以下のようにこのプログラムの利用方法を出力できます。

```
python ap.py -h
usage: Example program [-h]

optional arguments:
  -h, --help  show this help message and exit
```

### 位置引数とoptional引数
argpaseでは位置引数とoptional引数を扱えます。

```python
parser.add_argument('x')  # 位置引数
parser.add_argument('-i')  # optional引数
```

`parse_args()`が実行される際に接頭辞に`-`をつけて定義した引数はoptional引数、それ以外は位置引数として扱われます。
この2つの引数を定義してプログラムを実行してみます。


位置引数を定義した場合、それを与えずに実行するとエラーとなります。

```
python ap.py
usage: Example program [-h] [-i I] x
ap.py: error: the following arguments are required: x
```

プログラムの末尾に`print(args)`を追記して実行してみます。
位置引数とoptional引数は順番に影響しません。
```
python a.py -i aaa i
Namespace(i='aaa', x='i')
```

```
python a.py aaa -i ooo
Namespace(i='ooo', x='aaa')
```

位置引数を複数定義している場合は、定義した順にプログラムに与える必要があるのでご注意ください。

### 指定必須の引数を定義する
次に指定必須なoptional引数を定義してみます。

```python
parser.add_argument('-i', '--input', help='input', type=int, required=True)
```

ここでは`-i`もしくは`--input`で与えられる引数を定義します。
この引数の型は`int`で、かつ省略できないもの (`required=True`) としています。
`type`を指定しない場合、引数は`str`型として扱われます。
また、argsを取得した行以降で、結果を出力するprint文を実行します。

```
print(args.input)
```

引数を省略して実行すると下記のエラーが出ます。

```
python ap.py
usage: Example program [-h] -i INPUT
Example program: error: the following arguments are required: -i/--input
```

引数に文字を与えるとintに変換できないのでエラーが出ます。

```
python ap.py --input a
usage: Example program [-h] -i INPUT
Example program: error: argument -i/--input: invalid int value: 'a'
```

引数に数値を与えると結果が出力され正常終了します。`python ap.py -i 5`としても同じ結果が得られます。

```
python ap.py --input 5
5
```

### 省略可能な引数を定義する
今度は省略可能な引数を定義してみます。引数を省略可能とする場合、`default`を定義しておくと使いやすいです。例えば以下のように`default=3`と定義しておきます。

```python
parser.add_argument('-i', '--input', help='input', type=int, default=3)
```

引数を与えずに実行すると、デフォルト値が代入され、出力されます。
```
python ap.py
3
```

`default`を定義しない場合、`None`が代入されます。

## リストを引数として扱う
ある引数についてリスト形式で値を与えたい場合、`nargs`を用います。

### nargs
```python
import argparse


parser = argparse.ArgumentParser('Example program')
parser.add_argument('--fruits', nargs='+', help='list of fruits', required=True)
args = parser.parse_args()

print(args.fruits)
```
```
python ap.py --fruits apple banana orange
['apple', 'banana', 'orange']
```

`nargs`は`+`以外にも指定することができます[^footnote_nargs]。



### append
また以下のようにすることでも複数の値をリストとして与えることができます。

```python
#parser.add_argument('--fruits', nargs='+', help='list of fruits', required=True)
parser.add_argument('--fruits', action='append')
args = parser.parse_args()
print(args.fruits)
```

```
python ap.py --fruits apple --fruits banana --fruits orange
['apple', 'banana', 'orange']
```

## 選択肢の中から選ぶ引数を扱う
引数として与える値の候補が事前にわかっている場合は、`choices`を定義することで、未知の値に対してエラーを出すことができます。

```python
parser.add_argument('--fruits', choices=['apple', 'banana', 'orange'], required=True)
args = parser.parse_args()
print(args.fruits)
```

選択肢にあるものを指定した場合:

```
python ap.py --fruits apple
apple
```

選択肢にないものを指定した場合:

```
python ap.py --fruits pine
usage: Example program [-h] --fruits {apple,banana,orange}
Example program: error: argument --fruits: invalid choice: 'pine' (choose from 'apple', 'banana', 'orange')
```

## フラグを指定する引数を扱う
プログラムに与える引数で真偽値を扱いたい場合、`action`を使います。
```python
parser.add_argument('--with-something', action='store_true')
args = parser.parse_args()
print(args.with_something)
```

`action=store_true``とすると、その引数を与えると`True`を格納することになります。
```
python ap.py --with-something
True
```

その引数を与えなければ`False`が格納されます。
```
python ap.py
False
```

また`action='store_false`とすれば`False`が格納されます。


## おわり
本記事ではPythonのargparseの基本的な利用方法をサンプルコード付きでまとめました。


<!-- START MoshimoAffiliateEasyLink -->
<script type="text/javascript">
(function(b,c,f,g,a,d,e){b.MoshimoAffiliateObject=a;
b[a]=b[a]||function(){arguments.currentScript=c.currentScript
||c.scripts[c.scripts.length-2];(b[a].q=b[a].q||[]).push(arguments)};
c.getElementById(a)||(d=c.createElement(f),d.src=g,
d.id=a,e=c.getElementsByTagName("body")[0],e.appendChild(d))})
(window,document,"script","//dn.msmstatic.com/site/cardlink/bundle.js?20210203","msmaflink");
msmaflink({"n":"エキスパートPythonプログラミング 改訂3版 (アスキードワンゴ)","b":"","t":"","d":"https://m.media-amazon.com","c_p":"","p":["/images/I/51aCAL8dGTL._SL500_.jpg"],"u":{"u":"https://www.amazon.co.jp/dp/B09BHTY4Z8","t":"amazon","r_v":""},"v":"2.1","b_l":[{"id":1,"u_tx":"Amazonで見る","u_bc":"#f79256","u_url":"https://www.amazon.co.jp/dp/B09BHTY4Z8","a_id":2804724,"p_id":170,"pl_id":27060,"pc_id":185,"s_n":"amazon","u_so":1}],"eid":"u2siL","s":"s"});
</script>
<div id="msmaflink-u2siL">リンク</div>
<!-- MoshimoAffiliateEasyLink END -->

[^footnote_nargs]: https://docs.python.org/ja/3/library/argparse.html#nargs
