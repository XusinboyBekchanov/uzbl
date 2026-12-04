# Oʻzbekcha (lotin yozuvi) – Linux

XKB klaviatura terilmasi: uchala variant bitta `uzbl` faylida.

| Variant | XKB nomi | Sozlamalarda |
|---------|----------|--------------|
| 1-variant | `uzbl` | Oʻzbekcha (lotin yozuvi) |
| 2-variant | `uzbl(v2)` | Oʻzbekcha (lotin yozuvi, 2-variant) |
| 3-variant | `uzbl(v3)` | Oʻzbekcha (lotin yozuvi, 3-variant) |

AltGr – oʻng Alt tugmasi.

## Oʻrnatish

Butun tizim uchun (X11 va Wayland):

```sh
sudo ./install.sh
```

Faqat oʻz foydalanuvchingiz uchun, sudo-siz (faqat Wayland: GNOME 45+,
KDE Plasma 6 va boshqalar):

```sh
./install.sh --user
```

Soʻng tizimdan chiqib qayta kiring va **Sozlamalar → Klaviatura → Kiritish
manbalari** (Settings → Keyboard → Input Sources) da
**Oʻzbekcha (lotin yozuvi)** ni qoʻshing.

Tizim boʻyicha oʻrnatilganda `xkeyboard-config` paketi yangilansa,
`sudo ./install.sh` ni qayta ishga tushiring.

Tekshirish uchun (X11):

```sh
setxkbmap uzbl -variant v3
```

## Olib tashlash

```sh
sudo ./install.sh --remove
./install.sh --user --remove
```

## Eslatma

Caps Lock yoqilganda AltGr bilan yoziladigan yunon harflari ham bosh harf
boʻladi (masalan, Caps Lock + AltGr+W – Σ). XKB da Caps Lock shunday ishlaydi;
Windows da bu harflar kichik qoladi.

Fayllar `tools/generate.py` bilan `variant*/*.klc` dan yasalgan: ularni
qoʻlda oʻzgartirmang.
