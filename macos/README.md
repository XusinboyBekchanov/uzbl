# Oʻzbekcha (lotin yozuvi) – macOS

`Uzbek Latin.bundle` da uchala variant bor:

- Oʻzbekcha (lotin yozuvi) – 1-variant
- Oʻzbekcha (lotin yozuvi, 2-variant)
- Oʻzbekcha (lotin yozuvi, 3-variant)

Windows dagi AltGr oʻrniga macOS da **Option** (⌥) tugmasi ishlatiladi:
masalan, 3-variantda Option+C – ç, Shift+Option+C – Ç.

## Oʻrnatish

1. `Uzbek Latin.bundle` papkasini `~/Library/Keyboard Layouts/` ga
   (faqat oʻzingiz uchun) yoki `/Library/Keyboard Layouts/` ga (barcha
   foydalanuvchilar uchun) koʻchiring. Terminalda:

   ```sh
   cp -R "Uzbek Latin.bundle" ~/Library/Keyboard\ Layouts/
   ```

2. Tizimdan chiqib qayta kiring (Log Out).
3. **System Settings → Keyboard → Text Input → Input Sources → Edit… → +**
   ni bosing, **Uzbek** (Oʻzbekcha) tilini tanlang va kerakli variantni
   qoʻshing.

## Olib tashlash

Input Sources dan olib tashlang, soʻng `Uzbek Latin.bundle` ni
`~/Library/Keyboard Layouts/` dan oʻchiring va tizimdan chiqib qayta kiring.

Fayllar `tools/generate.py` bilan `variant*/*.klc` dan yasalgan: ularni
qoʻlda oʻzgartirmang.
