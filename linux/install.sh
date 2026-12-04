#!/bin/sh
# Oʻzbekcha (lotin yozuvi) klaviatura terilmasini oʻrnatadi.
#
#   sudo ./install.sh          butun tizim uchun (X11 va Wayland)
#   ./install.sh --user        faqat shu foydalanuvchi uchun (faqat Wayland:
#                              GNOME 45+, KDE Plasma 6 va boshqalar)
#   sudo ./install.sh --remove / ./install.sh --user --remove   olib tashlaydi
#
# Tizim boʻyicha oʻrnatilganda xkeyboard-config paketi yangilansa,
# skriptni qayta ishga tushiring.
set -e

HERE=$(cd "$(dirname "$0")" && pwd)
MODE=system
ACTION=install
for a in "$@"; do
    case "$a" in
        --user) MODE=user ;;
        --remove) ACTION=remove ;;
        *) echo "Nomaʼlum parametr: $a" >&2; exit 2 ;;
    esac
done

BEGIN='<!-- uzbl begin -->'
END='<!-- uzbl end -->'

# removes the uzbl block from an XML file
remove_block() {
    [ -f "$1" ] || return 0
    awk -v b="$BEGIN" -v e="$END" '
        index($0, b) { skip = 1; next }
        index($0, e) { skip = 0; next }
        !skip' "$1" > "$1.uzbl-tmp"
    cat "$1.uzbl-tmp" > "$1"
    rm -f "$1.uzbl-tmp"
}

# adds the uzbl layout before </layoutList>
add_block() {
    remove_block "$1"
    awk -v b="$BEGIN" -v e="$END" -v f="$HERE/uzbl.xml" '
        !done && index($0, "</layoutList>") {
            print "    " b
            while ((getline line < f) > 0) print "    " line
            print "    " e
            done = 1
        }
        { print }
        END { if (!done) exit 1 }' "$1" > "$1.uzbl-tmp" || {
        rm -f "$1.uzbl-tmp"; echo "$1 da </layoutList> topilmadi" >&2; exit 1; }
    cat "$1.uzbl-tmp" > "$1"
    rm -f "$1.uzbl-tmp"
}

if [ "$MODE" = system ]; then
    XKB=${XKB_DIR:-/usr/share/X11/xkb}
    if [ ! -w "$XKB/symbols" ]; then
        echo "$XKB ga yozib boʻlmaydi: sudo bilan ishga tushiring." >&2
        exit 1
    fi
    # evdev.xml and base.xml can be the same file (a link)
    FILES=""
    for f in "$XKB/rules/evdev.xml" "$XKB/rules/base.xml"; do
        [ -f "$f" ] || continue
        r=$(readlink -f "$f")
        case " $FILES " in *" $r "*) ;; *) FILES="$FILES $r" ;; esac
    done
    if [ "$ACTION" = remove ]; then
        rm -f "$XKB/symbols/uzbl"
        for f in $FILES; do remove_block "$f"; done
        echo "Olib tashlandi."
    else
        cp "$HERE/uzbl" "$XKB/symbols/uzbl"
        chmod 644 "$XKB/symbols/uzbl"
        for f in $FILES; do add_block "$f"; done
        echo "Oʻrnatildi. Tizimdan chiqib qayta kiring va sozlamalarda"
        echo "\"Oʻzbekcha (lotin yozuvi)\" tartibini qoʻshing."
    fi
else
    XKB=${XDG_CONFIG_HOME:-$HOME/.config}/xkb
    if [ "$ACTION" = remove ]; then
        rm -f "$XKB/symbols/uzbl"
        remove_block "$XKB/rules/evdev.xml"
        echo "Olib tashlandi."
    else
        mkdir -p "$XKB/symbols" "$XKB/rules"
        cp "$HERE/uzbl" "$XKB/symbols/uzbl"
        if [ ! -f "$XKB/rules/evdev.xml" ]; then
            cat > "$XKB/rules/evdev.xml" <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE xkbConfigRegistry SYSTEM "xkb.dtd">
<xkbConfigRegistry version="1.1">
  <layoutList>
  </layoutList>
</xkbConfigRegistry>
EOF
        fi
        add_block "$XKB/rules/evdev.xml"
        echo "Oʻrnatildi ($XKB). Tizimdan chiqib qayta kiring va sozlamalarda"
        echo "\"Oʻzbekcha (lotin yozuvi)\" tartibini qoʻshing."
    fi
fi
