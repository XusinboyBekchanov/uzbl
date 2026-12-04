# Oʻzbekcha (lotin yozuvi) klaviatura terilmasi

Windows, macOS va Linux uchun oʻzbek lotin alifbosi klaviatura terilmasi.

Windows bilan birga keladigan oʻzbek lotin klaviatura terilmasida Oʻ oʻ, Gʻ gʻ
harflari va tutuq belgisi uchun kerak boʻlgan yuqoriga va pastga qaragan vergul
koʻrinishidagi belgilar (ʻ va ʼ) yoʻq, shuning uchun ularni yozish qiyin.
Ushbu klaviatura terilmasi shu muammoni hal qiladi.

## Yuklab olish

| Variant | Farqi | Yuklab olish |
|---------|-------|--------------|
| 1-variant | `` ` `` tugmasida ʻ (okina), `'` tugmasida ʼ (tutuq belgisi) | [uzbl.zip](https://github.com/XusinboyBekchanov/uzbl/releases/download/1-variant/uzbl.zip) |
| 2-variant | 1-variantdan farqi: okina va tutuq belgisining oʻrni almashgan | [uzblat.zip](https://github.com/XusinboyBekchanov/uzbl/releases/download/2-variant/uzblat.zip) |
| 3-variant | 1-variant va yangi alifbo harflari: Ç ç, Ş ş, Ğ ğ, Ö ö | [uzbl3.zip](https://github.com/XusinboyBekchanov/uzbl/releases/download/3-variant/uzbl3.zip) |

macOS va Linux uchun (uchala variant bitta arxivda):
[uzbl-macos.zip](https://github.com/XusinboyBekchanov/uzbl/releases/download/3-variant/uzbl-macos.zip),
[uzbl-linux.tar.gz](https://github.com/XusinboyBekchanov/uzbl/releases/download/3-variant/uzbl-linux.tar.gz).

Barcha versiyalar: [Releases](https://github.com/XusinboyBekchanov/uzbl/releases).

## Oʻrnatish

### Windows

1. Kerakli variantning arxiv faylini yuklab oling.
2. Arxivdan chiqarib, `setup.exe` faylini ishga tushiring.
3. Oʻrnatish tugagach, tizimda **Oʻzbekcha (lotin yozuvi)** nomli klaviatura
   terilmasi paydo boʻladi.

### macOS

`uzbl-macos.zip` ni yuklab oling, undagi `macos/Uzbek Latin.bundle` ni
`~/Library/Keyboard Layouts/` ga koʻchiring,
tizimdan chiqib qayta kiring va Input Sources da Uzbek tilidan kerakli
variantni qoʻshing. AltGr oʻrniga Option (⌥) tugmasi ishlatiladi.
Batafsil: [macos/README.md](macos/README.md).

### Linux

```sh
tar xzf uzbl-linux.tar.gz
cd linux
sudo ./install.sh
```

Soʻng tizimdan chiqib qayta kiring va sozlamalarda
**Oʻzbekcha (lotin yozuvi)** ni qoʻshing.
Batafsil: [linux/README.md](linux/README.md).

macOS va Linux fayllari Windows dagi `.klc` fayllardan
[tools/generate.py](tools/generate.py) bilan yasalgan, shuning uchun tugmalar
hamma tizimda bir xil.

## 1-variant

![1-variant](images/variant1.jpg)

Batafsil: [variant1/README.md](variant1/README.md).

## 2-variant

![2-variant](images/variant2.gif)

Batafsil: [variant2/README.md](variant2/README.md).

## 3-variant

1-variantga yangi oʻzbek alifbosining Ç ç, Ş ş, Ğ ğ, Ö ö harflari qoʻshilgan.
Kichik harflar Ctrl+Alt (yoki AltGr) tugmasi, bosh harflar esa Ctrl+Alt+Shift
(yoki Shift+AltGr) tugmasi bilan C, S, G, O tugmalari bosilganda yoziladi.

Ctrl+Alt (yoki AltGr) tugmasi bilan bosilganda:

![3-variant, AltGr](images/variant3-altgr.jpg)

Ctrl+Alt+Shift (yoki Shift+AltGr) tugmasi bilan bosilganda:

![3-variant, Shift+AltGr](images/variant3-shift-altgr.jpg)

Batafsil: [variant3/README.md](variant3/README.md).

## Litsenziya

[MIT](LICENSE)
