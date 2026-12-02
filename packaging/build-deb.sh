#!/bin/sh
# Build amharica_<version>_all.deb in the current directory. Usage: packaging/build-deb.sh 0.1.0
set -eu
VERSION=${1:?usage: build-deb.sh VERSION}
ROOT=$(mktemp -d)
trap 'rm -rf "$ROOT"' EXIT
chmod 755 "$ROOT"

make install DESTDIR="$ROOT" PREFIX=/usr VERSION="$VERSION"
install -Dm644 LICENSE "$ROOT/usr/share/doc/amharica/copyright"
install -Dm644 README.md "$ROOT/usr/share/doc/amharica/README.md"

mkdir -p "$ROOT/DEBIAN"
cat > "$ROOT/DEBIAN/control" <<EOF
Package: amharica
Version: $VERSION
Architecture: all
Maintainer: serdesiyont <serdesiyont@users.noreply.github.com>
Depends: ibus, python3, python3-gi, gir1.2-ibus-1.0
Section: utils
Priority: optional
Homepage: https://github.com/serdesiyont/amharica
Description: Amharic input method for IBus
 Type Amharic in the Ethiopic script with a Latin keyboard. Type a
 consonant, then a vowel key to pick the form; x types the አ row, y selects
 the 5th order, and Ctrl+digits type Ethiopic numerals.
EOF

dpkg-deb --root-owner-group --build "$ROOT" "amharica_${VERSION}_all.deb"
