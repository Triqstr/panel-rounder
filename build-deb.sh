#!/bin/sh
# Build panel-rounder_VERSION_all.deb in this folder. Needs dpkg-deb.
set -e
cd "$(dirname "$0")"
version=1.2
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
chmod 755 "$root"

install -Dm755 panel-rounder "$root/usr/bin/panel-rounder"
install -Dm644 data/panel-rounder.desktop "$root/usr/share/applications/panel-rounder.desktop"
install -Dm644 data/panel-rounder.svg "$root/usr/share/icons/hicolor/scalable/apps/panel-rounder.svg"
install -d "$root/DEBIAN" "$root/usr/share/doc/panel-rounder"
cat > "$root/usr/share/doc/panel-rounder/copyright" <<EOF
Copyright (C) 2026 Triqstr
Source: https://github.com/Triqstr/panel-rounder
License: GPL-3+
 On Debian systems, the full text is in /usr/share/common-licenses/GPL-3
EOF
chmod 644 "$root/usr/share/doc/panel-rounder/copyright"
cat > "$root/DEBIAN/control" <<EOF
Package: panel-rounder
Version: $version
Section: x11
Priority: optional
Architecture: all
Depends: python3, python3-gi, python3-gi-cairo, gir1.2-gtk-3.0, xfconf, xfce4-panel (>= 4.19)
Maintainer: Triqstr <Triqstr@users.noreply.github.com>
Homepage: https://github.com/Triqstr/panel-rounder
Description: Round the corners of individual Xfce panels
 A small settings window that rounds the corners of one or more Xfce
 panels without editing any files by hand.
EOF
dpkg-deb --root-owner-group -Zxz -b "$root" "panel-rounder_${version}_all.deb"
