#!/usr/bin/env bash
# Ophelia theme installer. Works in your home folder only; never uses sudo.
#   ./install.sh            Midnight, the dark one
#   ./install.sh matinee    Matinee, the light one
#   ./install.sh remove     take the files out again
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
data="${XDG_DATA_HOME:-$HOME/.local/share}"; conf="${XDG_CONFIG_HOME:-$HOME/.config}"
have() { command -v "$1" >/dev/null 2>&1; }
say() { printf '  %s\n' "$*"; }
editors=(code code-oss codium)
# earlier versions copied the theme here, where VS Code does not see it
old_copies=("$HOME/.vscode/extensions/ophelia-theme" "$HOME/.vscode-oss/extensions/ophelia-theme")

if [[ "${1:-}" == remove ]]; then
  rm -rf "$data"/icons/Ophelia-{Midnight,Matinee} "$data"/icons/Ophelia-Icons-{Midnight,Matinee}
  rm -f "$data"/color-schemes/Ophelia{Midnight,Matinee}.colors "$data"/konsole/Ophelia{Midnight,Matinee}.colorscheme \
    "$conf"/btop/themes/ophelia-{midnight,matinee}.theme \
    "$conf"/nvim/colors/ophelia-{midnight,matinee}.lua "$conf"/kitty/ophelia-{midnight,matinee}.conf \
    "$conf"/alacritty/ophelia-{midnight,matinee}.toml "$conf"/starship/ophelia-{midnight,matinee}.toml "$conf"/ghostty/themes/ophelia-{midnight,matinee} \
    "$conf"/bat/themes/Ophelia\ {Midnight,Matinee}.tmTheme
  rm -rf "${old_copies[@]}"
  for e in "${editors[@]}"; do
    if have "$e"; then "$e" --uninstall-extension vnzoliveira.ophelia-theme >/dev/null 2>&1 || true; fi
  done
  for g in gtk-3.0 gtk-4.0; do
    f="$conf/$g/gtk.css"
    if [[ -f "$f" ]] && head -1 "$f" | grep -q Ophelia; then
      rm "$f"; [[ -e "$f.before-ophelia" ]] && mv "$f.before-ophelia" "$f"
    fi
  done
  echo "Ophelia is gone. Now pick another theme in your desktop's settings."
  exit 0
fi

case "${1:-midnight}" in
  midnight) v=midnight V=Midnight mode=prefer-dark ;;
  matinee) v=matinee V=Matinee mode=prefer-light ;;
  *) echo "Usage: ./install.sh [midnight|matinee|remove]" >&2; exit 1 ;;
esac
desk="${XDG_CURRENT_DESKTOP:-}"; kde=0; [[ "$desk" == *KDE* ]] && kde=1

echo "Copying Ophelia $V"
mkdir -p "$data"/{icons,color-schemes,konsole}
for t in Ophelia-Midnight Ophelia-Matinee; do rm -rf "$data/icons/$t"; cp -a "cursors/$t" "$data/icons/"; done
for t in Ophelia-Icons-Midnight Ophelia-Icons-Matinee; do
  rm -rf "$data/icons/$t"; cp -a "icons/$t" "$data/icons/"
  # icons Ophelia does not draw come from the desktop's own set
  if ((kde)); then
    base=breeze; [[ $t == *Midnight ]] && base=breeze-dark
    sed -i "s/^Inherits=.*/Inherits=$base,breeze,hicolor/" "$data/icons/$t/index.theme"
  fi
done
cp kde/*.colors "$data/color-schemes/"; cp konsole/*.colorscheme "$data/konsole/"

rm -rf "${old_copies[@]}"
for e in "${editors[@]}"; do
  have "$e" || continue
  # a .vsix is a zip with the extension in a folder called "extension"
  tmp="$(mktemp -d)"; cp -a vscode "$tmp/extension"
  if (cd "$tmp" && python3 -m zipfile -c ophelia.vsix extension) >/dev/null 2>&1 &&
    "$e" --install-extension "$tmp/ophelia.vsix" --force >/dev/null 2>&1; then
    say "VS Code ($e): choose Ophelia $V under Color Theme"
  else
    say "VS Code ($e): could not install the theme (this step needs python3)"
  fi
  rm -rf "$tmp"
done
if have btop; then mkdir -p "$conf/btop/themes"; cp btop/*.theme "$conf/btop/themes/"; say "btop: Esc, Options, Color theme, ophelia-$v"; fi
if have bat; then mkdir -p "$conf/bat/themes"; cp bat/*.tmTheme "$conf/bat/themes/"; bat cache --build >/dev/null; say "bat: --theme='Ophelia $V'"; fi
if have nvim; then mkdir -p "$conf/nvim/colors"; cp nvim/colors/*.lua "$conf/nvim/colors/"; say "Neovim: :colorscheme ophelia-$v"; fi
if have kitty; then mkdir -p "$conf/kitty"; cp kitty/*.conf "$conf/kitty/"; say "kitty: add 'include ophelia-$v.conf' to kitty.conf"; fi
if have ghostty; then mkdir -p "$conf/ghostty/themes"; cp ghostty/* "$conf/ghostty/themes/"; say "Ghostty: theme = ophelia-$v"; fi
if have alacritty; then mkdir -p "$conf/alacritty"; cp alacritty/*.toml "$conf/alacritty/"; say "Alacritty: import ophelia-$v.toml"; fi
if have starship; then mkdir -p "$conf/starship"; cp starship/*.toml "$conf/starship/"; say "Starship: set STARSHIP_CONFIG to $conf/starship/ophelia-$v.toml before 'starship init'"; fi

if ((kde)); then
  echo "Applying to KDE Plasma"
  plasma-apply-colorscheme "Ophelia$V" >/dev/null || say "Colours: choose them in System Settings, Colors"
  plasma-apply-cursortheme "Ophelia-$V" >/dev/null || say "Cursor: choose it in System Settings, Cursors"
  done_icons=0
  for c in /usr/lib/plasma-changeicons /usr/libexec/plasma-changeicons /usr/lib64/libexec/plasma-changeicons /usr/lib/*/libexec/plasma-changeicons; do
    if [[ -x "$c" ]] && "$c" "Ophelia-Icons-$V" >/dev/null 2>&1; then done_icons=1; break; fi
  done
  ((done_icons)) || say "Icons: choose Ophelia-Icons-$V in System Settings, Icons"
  say "Konsole: Settings, Edit Current Profile, Appearance, Ophelia $V"
else
  echo "Applying to GTK"
  for g in gtk-3.0 gtk-4.0; do
    f="$conf/$g/gtk.css"; mkdir -p "$conf/$g"
    if [[ -e "$f" || -L "$f" ]] && ! head -1 "$f" 2>/dev/null | grep -q Ophelia; then mv "$f" "$f.before-ophelia"; say "Kept your old $g/gtk.css as gtk.css.before-ophelia"; fi
    cp "gtk/ophelia-$v/gtk.css" "$f"
  done
  if have gsettings; then
    s=org.gnome.desktop.interface
    gsettings set $s icon-theme "Ophelia-Icons-$V" || true
    gsettings set $s cursor-theme "Ophelia-$V" || true
    gsettings set $s color-scheme "$mode" || true
  fi
fi
echo "Done. Close and reopen your apps to see all of it."
