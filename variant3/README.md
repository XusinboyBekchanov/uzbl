# Oʻzbekcha (lotin yozuvi) – 3-variant

Windows uchun klaviatura tartibi. 1-variant asosida qilingan va unga yangi
alifbo harflari qoʻshilgan.

## Yangi alifbo harflari

Harflar oʻng **Alt** (AltGr, yoki Ctrl+Alt) tugmasi bilan yoziladi:

| Tugma          | Harf | Oʻrniga  |
|----------------|------|----------|
| AltGr+C        | ç    | ch       |
| Shift+AltGr+C  | Ç    | Ch       |
| AltGr+S        | ş    | sh       |
| Shift+AltGr+S  | Ş    | Sh       |
| AltGr+G        | ğ    | gʻ       |
| Shift+AltGr+G  | Ğ    | Gʻ       |
| AltGr+O        | ö    | oʻ       |
| Shift+AltGr+O  | Ö    | Oʻ       |

Caps Lock yoqilganda AltGr bilan bosh harflar (Ç, Ş, Ğ, Ö) chiqadi.

## 1-variantdan farqi

- AltGr+C, AltGr+S, AltGr+G, AltGr+O tugmalaridagi yunon harflari (ψ, σ, γ, ο)
  oʻrniga yangi alifbo harflari qoʻyildi.
- © belgisi Shift+AltGr+C dan Shift+AltGr+B ga koʻchirildi.
- Shift+AltGr+S dagi ℠ belgisi olib tashlandi.

Qolgan tugmalar 1-variantdagidek: `'` tugmasida tutuq belgisi ʼ (U+02BC),
`` ` `` tugmasida ʻ (U+02BB).

## Yigʻish

`UzbL3.klc` faylini Microsoft Keyboard Layout Creator 1.4 da oching va **Project → Build DLL and Setup Package** ni bosing.
Hosil boʻlgan `setup.exe` tartibni oʻrnatadi.

Faqat DLL kerak boʻlsa:

```
kbdutool -u -m UzbL3.klc
```

(`-m` – x64, `-x` – x86, `-o` – WOW64.)
