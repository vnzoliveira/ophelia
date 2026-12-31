# Ophelia

Soft cartoon colours for your desktop, terminal and editor. **Midnight** is dark, **Matinee** is light.

![The fifteen colours, Midnight above and Matinee below](docs/palette.svg)

| Midnight | Matinee |
|---|---|
| ![Neovim in Midnight](docs/ophelia-midnight-nvim.webp) | ![Neovim in Matinee](docs/ophelia-matinee-nvim.webp) |

## Install

On Linux, from this folder:

```sh
./install.sh            # Midnight
./install.sh matinee    # Matinee
./install.sh remove     # take it out again
```

It works in your home folder and never asks for a password. On KDE Plasma it sets the colours, icons and cursor. On GNOME and other GTK desktops it sets the icons, cursor and GTK colours, and keeps your old `gtk.css`. For terminals and editors it copies the theme and tells you what to choose.

## Ports

| Folder | For |
|---|---|
| `kde`, `konsole` | KDE Plasma colours, Konsole |
| `gtk`, `qt6ct` | GTK 3 and 4, Qt outside KDE |
| `icons`, `cursors` | Folders, files, a few apps, every pointer |
| `vscode`, `nvim`, `bat` | VS Code, Neovim, bat |
| `jetbrains` | IntelliJ IDEA, Rider and the other JetBrains IDEs, 2026.1 or newer |
| `alacritty`, `kitty`, `ghostty`, `zsh`, `btop` | Terminals and what runs in them |
| `niri`, `dms` | niri, DankMaterialShell |
| `web` | CSS variables and a Tailwind 4 block |

By hand:

- niri: merge `niri/ophelia-midnight.kdl` into `~/.config/niri/config.kdl`, then run `niri validate`.
- DankMaterialShell: Settings, Theme & Colors, Custom, and pick `dms/ophelia.json`.
- Qt outside KDE: copy `qt6ct/*.conf` to `~/.config/qt6ct/colors/` and choose it in qt6ct with the Fusion style.
- zsh with powerlevel10k: source `zsh/ophelia-midnight.zsh` at the end of `~/.zshrc`.

## Palette

Also in [`palette/ophelia.json`](palette/ophelia.json), to make a port of your own.

| Name | Midnight | Matinee | For |
|---|---|---|---|
| stage | `#242b35` | `#ffffff` | Behind everything |
| set | `#2b333e` | `#f4f8fc` | Editor and panel background |
| drape | `#37404e` | `#e7f0f7` | Active line, raised surfaces |
| seam | `#4b5869` | `#c9dcec` | Selection, borders |
| hush | `#8d9eb2` | `#617284` | Comments, line numbers |
| aside | `#b3bfcc` | `#4b596c` | Punctuation, secondary text |
| verse | `#e1e7ed` | `#2d394a` | Default text |
| lead | `#ffffff` | `#171e2b` | Headings |
| peony | `#f7a4c4` | `#c53377` | Accent, keywords |
| clover | `#a0e1ba` | `#0d7f50` | Strings, success |
| bluebell | `#94c9f2` | `#2a73b0` | Functions, links |
| frost | `#afdee4` | `#187a84` | Types |
| blush | `#f5ced1` | `#a45862` | Numbers |
| daisy | `#f1e09f` | `#8f6807` | Warnings |
| poppy | `#f57f85` | `#d12b3c` | Errors |

## Licence

[MIT](LICENSE). Copyright © 2026 Vinicius Pessonio de Oliveira.

The licence covers the files here, except the logo in `vscode/icon.png` and `jetbrains/META-INF/pluginIcon.svg` (all rights reserved), and not the name. If you publish a changed version, please give it a name of its own. “Based on Ophelia” is fine.
