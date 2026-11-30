---
title: "【Python】MeCabのTaggerオブジェクトを持つ単語分割器をpickleで保存する方法"
date: 2020-11-22T11:28:10+09:00
categories:
- nlp
- python
- scikit-learn
tags:
- nlp
- python
- scikit-learn
keywords:
- nlp
- python
- scikit-learn
thumbnailImage: img/2020/scikit-learn-logo-thumb.png
thumbnailHeight: 200px
---

scikit-learnの[TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)ではテキストを単語分割するためのtokenizerを与えることができます。
日本語テキストを対象とする場合、日本語の形態素解析器である[MeCab](https://taku910.github.io/mecab/)のPythonラッパーが提供するTaggerを利用したオブジェクトをtokenizerと指定することがあるのではないでしょうか。
tokenizerにTaggerオブジェクトを指定したTfidfVectorizerをpickleで保存するとエラーが出てしまい、ファイルに書き出すことができません。
本記事ではMeCabのTaggerオブジェクトを活用したtokenizerによってテキストを単語分割するTfidfVectorizerをpickle化するための方法を紹介します。
本記事を読むことで独自に定義したクラスをpickleするための方法について理解できます。

<!--more-->
<!--toc-->

本記事では以下のバージョンを用いています。

```
scikit-learn==0.23.2
mecab-python3==0.996.5
```

## pickleで保存するときにエラーとなるプログラム

試しに`MeCabb.Tagger`を使って分かち書きをおこなうクラスを定義して、`TfidfVectorizer`の`tokenizer`に指定したうえで、`pickle`で保存してみます。
`tokenizer`に`MeCab.Tagger`を利用したオブジェクトを指定した`TfidfVectorizer`は、`pickle.dump`で保存しようとすると以下のようなエラーが起きます。

```python
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
import MeCab


class T:
    def __init__(self, option='-Owakati'):
        self.option = option
        self.tagger = MeCab.Tagger(option)

    def __call__(self, text):
        ret = self.tagger.parse(text).rstrip()
        return ret


if __name__ == '__main__':
    v = TfidfVectorizer(tokenizer=T())

    texts = [
        'すもももももももものうち'
    ]

    v.fit(texts)
    with open('test.pickle', 'wb') as f:
        pickle.dump(v, f)
```

```
Traceback (most recent call last):
  File "main.py", line 41, in <module>
    pickle.dump(t, f)
TypeError: cannot pickle 'Tagger' object
```

これはMeCabのPythonラッパーはSWIGで作成されており、MeCabのTaggerはpickle化がサポートされていないためです。


## pickle/unpickle時の挙動を記述するための情報

- [ユーザ定義クラスのpickle, unpickle処理のまとめ](https://qiita.com/s-wakaba/items/f15b4aa579c018880758)
- [pickle --- Python オブジェクトの直列化](https://docs.python.org/ja/3/library/pickle.html)

上記を読んで、本記事で必要な情報の要点を以下にまとめます。

- pickle時には`__reduce_ex__`メソッドが呼ばれ、unpickle時に必要な情報を返す
- `__reduce_ex__`メソッドは5つ組のタプルを返す
- タプルの各要素の説明
  - 1つ目はunpickle時に呼び出される関数。今回は単語分割器に相当するクラスオブジェクトを作成したいので`func = T`とします。
  - 2つ目は1つ目の関数を呼び出す際に与える引数。
  - 3つ目はオブジェクトの状態 (属性など) 。unpickle時にオブジェクトの状態として読み込まれます。
  - 4つ目はdictライクなオブジェクト。pickle対象のオブジェクトが保持するデータをunpickleする際に読み込むためのものだと思いますが今回は不要なので`None`とします。
  - 5つ目はlistライクなオブジェクト。pickle対象のオブジェクトが保持するデータをunpickleする際に読み込むためのものだと思いますが今回は不要なので`None`とします。

## pickle化可能なサンプル
```python
import pickle

import MeCab


class T:
    def __init__(self, option=''):
        self.option = option
        self.tagger = MeCab.Tagger(option)

    def __getstate__(self):
        return {'option': self.option}

    def __setstate__(self, state):
        for k, v in state.items():
            setattr(self, k, v)

    def __getnewargs__(self):
        return self.option,

    def __reduce_ex__(self, proto):
        func = T
        args = self.__getnewargs__()
        state = self.__getstate__()
        listitems = None
        dictitems = None
        rv = (func, args, state, listitems, dictitems)
        return rv

    def __call__(self, text):
        ret = self.tagger.parse(text).rstrip()
        return ret


if __name__ == '__main__':
    text = 'すもももももももものうち'

    with open('test.pickle', 'wb') as f:
        t = T('-Owakati')
        pickle.dump(t, f)
        print(t(text))


    with open('test.pickle', 'rb') as f:
        t2 = pickle.load(f)
        print(t2(text))
```

上記サンプルはpickle時に`Tagger`オブジェクトをpickleの対象から除き、unpickleする際に同じ設定で再度Taggerオブジェクトを作成するようにしています。こうすることで、pickle時にTaggerを保持している影響でエラーとなることを避けています。

結果は以下のようになります。

```
すもも も もも も もも の うち
すもも も もも も もも の うち
```

`t2 = pickle.load(f)`で作成したオブジェクトが、pickleで保存した`t`と同様の結果を出力していることがわかります。


## おわり
本記事ではMeCabのTaggerオブジェクトを活用した単語分割用のクラスをpickleするための方法について紹介しました。
正確に言うと、Taggerオブジェクトはpickle時にはpickleの対象から除き、unpickleする際に再作成しています。

<!-- START MoshimoAffiliateEasyLink -->
<script type="text/javascript">
(function(b,c,f,g,a,d,e){b.MoshimoAffiliateObject=a;
b[a]=b[a]||function(){arguments.currentScript=c.currentScript
||c.scripts[c.scripts.length-2];(b[a].q=b[a].q||[]).push(arguments)};
c.getElementById(a)||(d=c.createElement(f),d.src=g,
d.id=a,e=c.getElementsByTagName("body")[0],e.appendChild(d))})
(window,document,"script","//dn.msmstatic.com/site/cardlink/bundle.js?20210203","msmaflink");
msmaflink({"n":"Pythonではじめる機械学習 ―scikit-learnで学ぶ特徴量エンジニアリングと機械学習の基礎","b":"","t":"","d":"https://m.media-amazon.com","c_p":"","p":["/images/I/51GQH7tZNlL._SL500_.jpg"],"u":{"u":"https://www.amazon.co.jp/dp/4873117984","t":"amazon","r_v":""},"v":"2.1","b_l":[{"id":1,"u_tx":"Amazonで見る","u_bc":"#f79256","u_url":"https://www.amazon.co.jp/dp/4873117984","a_id":2804724,"p_id":170,"pl_id":27060,"pc_id":185,"s_n":"amazon","u_so":1}],"eid":"dpTLL","s":"s"});
</script>
<div id="msmaflink-dpTLL">リンク</div>
<!-- MoshimoAffiliateEasyLink END -->
