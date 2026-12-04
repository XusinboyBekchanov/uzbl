#!/usr/bin/env python3
"""Generates the Linux (XKB) and macOS (.keylayout) layouts from the
Windows MSKLC sources (variant1/UzbL.klc, variant2/UzbLat.klc,
variant3/UzbL3.klc), so all platforms have the same keys.

    python3 tools/generate.py
"""

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VARIANTS = [
    # (number, klc file, xkb variant name, description)
    (1, "variant1/UzbL.klc", "basic", "Oʻzbekcha (lotin yozuvi)"),
    (2, "variant2/UzbLat.klc", "v2", "Oʻzbekcha (lotin yozuvi, 2-variant)"),
    (3, "variant3/UzbL3.klc", "v3", "Oʻzbekcha (lotin yozuvi, 3-variant)"),
]

# scan code -> XKB key name, macOS key code
KEYS = {
    "29": ("TLDE", 50),
    "02": ("AE01", 18), "03": ("AE02", 19), "04": ("AE03", 20), "05": ("AE04", 21),
    "06": ("AE05", 23), "07": ("AE06", 22), "08": ("AE07", 26), "09": ("AE08", 28),
    "0a": ("AE09", 25), "0b": ("AE10", 29), "0c": ("AE11", 27), "0d": ("AE12", 24),
    "10": ("AD01", 12), "11": ("AD02", 13), "12": ("AD03", 14), "13": ("AD04", 15),
    "14": ("AD05", 17), "15": ("AD06", 16), "16": ("AD07", 32), "17": ("AD08", 34),
    "18": ("AD09", 31), "19": ("AD10", 35), "1a": ("AD11", 33), "1b": ("AD12", 30),
    "1e": ("AC01", 0), "1f": ("AC02", 1), "20": ("AC03", 2), "21": ("AC04", 3),
    "22": ("AC05", 5), "23": ("AC06", 4), "24": ("AC07", 38), "25": ("AC08", 40),
    "26": ("AC09", 37), "27": ("AC10", 41), "28": ("AC11", 39), "2b": ("BKSL", 42),
    "2c": ("AB01", 6), "2d": ("AB02", 7), "2e": ("AB03", 8), "2f": ("AB04", 9),
    "30": ("AB05", 11), "31": ("AB06", 45), "32": ("AB07", 46), "33": ("AB08", 43),
    "34": ("AB09", 47), "35": ("AB10", 44), "56": ("LSGT", 10),
}

# XKB keysym names of ASCII characters
ASCII_NAMES = {
    " ": "space", "!": "exclam", '"': "quotedbl", "#": "numbersign", "$": "dollar",
    "%": "percent", "&": "ampersand", "'": "apostrophe", "(": "parenleft",
    ")": "parenright", "*": "asterisk", "+": "plus", ",": "comma", "-": "minus",
    ".": "period", "/": "slash", ":": "colon", ";": "semicolon", "<": "less",
    "=": "equal", ">": "greater", "?": "question", "@": "at", "[": "bracketleft",
    "\\": "backslash", "]": "bracketright", "^": "asciicircum", "_": "underscore",
    "`": "grave", "{": "braceleft", "|": "bar", "}": "braceright", "~": "asciitilde",
}
# letters of the new alphabet: their XKB names
NAMED = {
    "ç": "ccedilla", "Ç": "Ccedilla", "ş": "scedilla", "Ş": "Scedilla",
    "ğ": "gbreve", "Ğ": "Gbreve", "ö": "odiaeresis", "Ö": "Odiaeresis",
}


def parse_klc(path):
    """Returns {scan code: (cap, [base, shift, altgr, shift+altgr])}; None = no character."""
    text = open(path, "rb").read().decode("utf-16")
    keys = {}
    in_layout = False
    for line in text.splitlines():
        if line.startswith("LAYOUT"):
            in_layout = True
            continue
        if not in_layout:
            continue
        if line.startswith("KEYNAME"):
            break
        line = line.split("//")[0].strip()
        if not line:
            continue
        f = line.split()
        sc, cap, cols = f[0].lower(), int(f[2]), f[3:8]

        def char(v):
            if v == "-1":
                return None
            if v.endswith("@"):
                raise ValueError("dead keys are not supported: " + line)
            if len(v) == 1:
                return v
            return chr(int(v, 16))

        base, shift, _ctrl, altgr, shaltgr = [char(v) for v in cols]
        keys[sc] = (cap, [base, shift, altgr, shaltgr])
    return keys


# ---------------------------------------------------------------- Linux XKB

def keysym(c):
    if c is None:
        # VoidSymbol, not NoSymbol: pc105 must not fill the level (| ¦ on <LSGT>)
        return "VoidSymbol"
    if c in NAMED:
        return NAMED[c]
    if c in ASCII_NAMES:
        return ASCII_NAMES[c]
    if c.isascii() and c.isalnum():
        return c
    return "U%04X" % ord(c)


def xkb_type(cap):
    # MSKLC Cap: 1 = Caps Lock for base/Shift, 5 = also for AltGr/Shift+AltGr
    if cap == 5:
        return "FOUR_LEVEL_ALPHABETIC"
    if cap == 1:
        return "FOUR_LEVEL_SEMIALPHABETIC"
    return "FOUR_LEVEL"


def xkb_symbols(keys, name, description, default):
    out = []
    out.append(("default " if default else "") + "partial alphanumeric_keys")
    out.append('xkb_symbols "%s" {' % name)
    out.append('    name[Group1] = "%s";' % description)
    out.append("")
    for sc, (xkb, _mac) in KEYS.items():
        if sc not in keys:
            continue
        cap, cols = keys[sc]
        syms = ", ".join("%-14s" % keysym(c) for c in cols).rstrip()
        out.append('    key <%s> { type[Group1] = "%s", [ %s ] };' % (xkb, xkb_type(cap), syms))
    out.append("")
    out.append('    include "level3(ralt_switch)"')
    out.append("};")
    return "\n".join(out)


def write_linux(variants):
    parts = ["// Oʻzbekcha (lotin yozuvi) klaviatura terilmasi",
             "// https://github.com/XusinboyBekchanov/uzbl",
             "// tools/generate.py bilan variant*/ *.klc fayllaridan yasalgan.", ""]
    for i, (num, keys, xkbname, desc) in enumerate(variants):
        parts.append("// %d-variant" % num)
        parts.append(xkb_symbols(keys, xkbname, desc, i == 0))
        parts.append("")
    path = os.path.join(ROOT, "linux", "uzbl")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(parts))

    xml = ['<layout>',
           '  <configItem>',
           '    <name>uzbl</name>',
           '    <shortDescription>uz</shortDescription>',
           '    <description>%s</description>' % variants[0][3],
           '    <languageList>',
           '      <iso639Id>uzb</iso639Id>',
           '    </languageList>',
           '  </configItem>',
           '  <variantList>']
    for num, _keys, xkbname, desc in variants[1:]:
        xml += ['    <variant>',
                '      <configItem>',
                '        <name>%s</name>' % xkbname,
                '        <description>%s</description>' % desc,
                '      </configItem>',
                '    </variant>']
    xml += ['  </variantList>', '</layout>', '']
    with open(os.path.join(ROOT, "linux", "uzbl.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(xml))


# ------------------------------------------------------------ macOS keylayout

# keys every keyboard layout has: code -> output (same in every key map)
MAC_SPECIAL = {
    36: "\r", 48: "\t", 49: " ", 51: "\b", 53: "\x1b", 52: "\x03", 76: "\x03",
    64: "\x10", 79: "\x10", 80: "\x10", 90: "\x10",
    65: ".", 66: "\x1d", 67: "*", 69: "+", 70: "\x1c", 71: "\x1b", 72: "\x1f",
    75: "/", 77: "\x1e", 78: "-", 81: "=",
    82: "0", 83: "1", 84: "2", 85: "3", 86: "4", 87: "5", 88: "6", 89: "7", 91: "8", 92: "9",
    96: "\x10", 97: "\x10", 98: "\x10", 99: "\x10", 100: "\x10", 101: "\x10", 103: "\x10",
    105: "\x10", 106: "\x10", 107: "\x10", 109: "\x10", 111: "\x10", 113: "\x10",
    114: "\x05", 115: "\x01", 116: "\x0b", 117: "\x7f", 118: "\x10", 119: "\x04",
    120: "\x10", 121: "\x0c", 122: "\x10", 123: "\x1c", 124: "\x1d", 125: "\x1f", 126: "\x1e",
}

# control characters of the US layout for Control + key
MAC_CONTROL = {
    50: "`", 18: "1", 19: "2", 20: "\x1b", 21: "\x1c", 23: "\x1d", 22: "\x1e",
    26: "\x1f", 28: "\x7f", 25: "9", 29: "0", 27: "\x1f", 24: "=", 33: "\x1b",
    30: "\x1d", 41: ";", 39: "'", 42: "\x1c", 43: ",", 47: ".", 44: "/", 10: "\x1c",
}
for _letter, _code in zip("abcdefghijklmnopqrstuvwxyz",
                          [0, 11, 8, 2, 14, 3, 5, 4, 34, 38, 40, 37, 46, 45, 31, 35,
                           12, 15, 1, 17, 32, 9, 13, 7, 16, 6]):
    MAC_CONTROL[_code] = chr(ord(_letter) - 96)


def xml_out(s):
    return "".join("&#x%04X;" % ord(c) if not (c.isascii() and c.isalnum()) else c for c in s)


def mac_maps(keys):
    """Index 0 base, 1 Shift, 2 Caps Lock, 3 Option, 4 Shift+Option, 5 Caps Lock+Option, 6 Control,
    7 Caps Lock+Shift, 8 Caps Lock+Shift+Option: Caps Lock with Shift gives lowercase letters, as on Windows."""
    maps = [dict() for _ in range(9)]
    for sc, (_xkb, code) in KEYS.items():
        if sc not in keys:
            continue
        cap, (base, shift, altgr, shaltgr) = keys[sc]
        caps = shift if cap in (1, 5) else base
        caps_alt = shaltgr if cap == 5 else altgr
        caps_shift = base if cap in (1, 5) else shift
        caps_shalt = altgr if cap == 5 else shaltgr
        for i, c in enumerate([base, shift, caps, altgr, shaltgr, caps_alt, None, caps_shift, caps_shalt]):
            if c is not None:
                maps[i][code] = c
    for code, c in MAC_CONTROL.items():
        maps[6][code] = c
    for m in maps:
        for code, c in MAC_SPECIAL.items():
            m.setdefault(code, c)
    return maps


def keylayout(keys, num, desc, layout_id):
    maps = mac_maps(keys)
    out = ['<?xml version="1.1" encoding="UTF-8"?>',
           '<!DOCTYPE keyboard SYSTEM "file://localhost/System/Library/DTDs/KeyboardLayout.dtd">',
           '<!-- %s: tools/generate.py bilan variant*/ *.klc fayllaridan yasalgan -->' % desc,
           '<keyboard group="126" id="%d" name="%s" maxout="1">' % (layout_id, desc),
           '    <layouts>',
           '        <layout first="0" last="255" mapSet="ANSI" modifiers="Modifiers"/>',
           '    </layouts>',
           '    <modifierMap id="Modifiers" defaultIndex="0">',
           '        <keyMapSelect mapIndex="0">',
           '            <modifier keys="command?"/>',
           '        </keyMapSelect>',
           '        <keyMapSelect mapIndex="1">',
           '            <modifier keys="anyShift command?"/>',
           '        </keyMapSelect>',
           '        <keyMapSelect mapIndex="2">',
           '            <modifier keys="caps command?"/>',
           '        </keyMapSelect>',
           '        <keyMapSelect mapIndex="3">',
           '            <modifier keys="anyOption command?"/>',
           '        </keyMapSelect>',
           '        <keyMapSelect mapIndex="4">',
           '            <modifier keys="anyShift anyOption command?"/>',
           '        </keyMapSelect>',
           '        <keyMapSelect mapIndex="5">',
           '            <modifier keys="caps anyOption command?"/>',
           '        </keyMapSelect>',
           '        <keyMapSelect mapIndex="6">',
           '            <modifier keys="anyControl anyShift? anyOption? caps? command?"/>',
           '        </keyMapSelect>',
           '        <keyMapSelect mapIndex="7">',
           '            <modifier keys="anyShift caps command?"/>',
           '        </keyMapSelect>',
           '        <keyMapSelect mapIndex="8">',
           '            <modifier keys="anyShift anyOption caps command?"/>',
           '        </keyMapSelect>',
           '    </modifierMap>',
           '    <keyMapSet id="ANSI">']
    for i, m in enumerate(maps):
        out.append('        <keyMap index="%d">' % i)
        for code in sorted(m):
            out.append('            <key code="%d" output="%s"/>' % (code, xml_out(m[code])))
        out.append('        </keyMap>')
    out += ['    </keyMapSet>', '</keyboard>', '']
    return "\n".join(out)


MAC_BUNDLE_ID = "com.apple.keyboardlayout.uzbl"


def mac_source_id(desc):
    # macOS names the input source <bundle id>.keylayout.<layout name without spaces and punctuation>
    return MAC_BUNDLE_ID + ".keylayout." + "".join(c for c in desc if c.isalnum() or c in "-\u02bb")


def write_macos(variants):
    bundle = os.path.join(ROOT, "macos", "Uzbek Latin.bundle", "Contents")
    res = os.path.join(bundle, "Resources")
    os.makedirs(res, exist_ok=True)
    plist_layouts = []
    for num, keys, _xkb, desc in variants:
        name = "Uzbek Latin %d" % num
        with open(os.path.join(res, name + ".keylayout"), "w", encoding="utf-8", newline="\n") as f:
            f.write(keylayout(keys, num, desc, -28330 - num))
        plist_layouts += ['\t<key>KLInfo_%s</key>' % desc,
                          '\t<dict>',
                          '\t\t<key>TISInputSourceID</key>',
                          '\t\t<string>%s</string>' % mac_source_id(desc),
                          '\t\t<key>TISIntendedLanguage</key>',
                          '\t\t<string>uz-Latn</string>',
                          '\t</dict>']
    plist = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">',
             '<plist version="1.0">',
             '<dict>',
             '\t<key>CFBundleIdentifier</key>',
             '\t<string>%s</string>' % MAC_BUNDLE_ID,
             '\t<key>CFBundleName</key>',
             '\t<string>Uzbek Latin</string>',
             '\t<key>CFBundleVersion</key>',
             '\t<string>1.0</string>'] + plist_layouts + ['</dict>', '</plist>', '']
    with open(os.path.join(bundle, "Info.plist"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(plist))


def main():
    variants = []
    for num, klc, xkbname, desc in VARIANTS:
        variants.append((num, parse_klc(os.path.join(ROOT, klc)), xkbname, desc))
    write_linux(variants)
    write_macos(variants)


if __name__ == "__main__":
    main()
