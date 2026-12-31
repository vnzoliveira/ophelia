<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/hero-midnight.webp">
  <img src="docs/hero-matinee.webp" alt="Ophelia: a smiling pink flower in a cartoon garden" width="100%">
</picture>

<h3>Soft cartoon colours for your desktop, terminal and editor.</h3>

<img alt="dark: Midnight" src="https://img.shields.io/badge/dark-Midnight-f7a4c4?style=flat-square&labelColor=2b333e">
<img alt="light: Matinee" src="https://img.shields.io/badge/light-Matinee-94c9f2?style=flat-square&labelColor=2b333e">
<img alt="colours: 15" src="https://img.shields.io/badge/colours-15-a0e1ba?style=flat-square&labelColor=2b333e">
<img alt="licence: MIT" src="https://img.shields.io/badge/licence-MIT-f1e09f?style=flat-square&labelColor=2b333e">

**[Gallery](#gallery)** · **[Install](#install)** · **[Ports](#ports)** · **[Palette](#palette)** · **[Licence](#licence)**

</div>

<br>

Ophelia is one small palette with two moods. **Midnight** is for when the house lights go down, **Matinee** is for the afternoon show. Both use the same fifteen names, so pink is always a keyword and green is always a string, wherever you are.

| 🌙 Midnight | ☀️ Matinee |
|:---:|:---:|
| ![Neovim in Midnight](docs/ophelia-midnight-nvim.webp) | ![Neovim in Matinee](docs/ophelia-matinee-nvim.webp) |

## Gallery

<div align="center">

**VS Code**

<img src="docs/vscode.webp" alt="SQL and TypeScript files in VS Code with Ophelia Midnight" width="100%">

**JetBrains IDEs**

<img src="docs/jetbrains.webp" alt="A C# file in Rider, with Midnight on the left and Matinee on the right" width="100%">

**Terminal**

<img src="docs/kitty.webp" alt="The terminal colours in kitty, with Midnight on the left and Matinee on the right" width="100%">

**Icons and cursors**

<img src="docs/icons.webp" alt="Folder icons, app icons and cursors, with Midnight on the left and Matinee on the right" width="100%">

</div>

## Install

On Linux, from this folder:

```sh
./install.sh            # Midnight
./install.sh matinee    # Matinee
./install.sh remove     # take it out again
```

It works in your home folder and never asks for a password. On KDE Plasma it sets the colours, icons and cursor. On GNOME and other GTK desktops it sets the icons, cursor and GTK colours, and keeps your old `gtk.css`. For terminals and editors it copies the theme and tells you what to choose.

Only want the editor theme? The [latest release](https://github.com/vnzoliveira/ophelia/releases/latest) has a `.vsix` for VS Code and a `.jar` for JetBrains IDEs, ready to install from file.

## Ports

| Folder | For |
|---|---|
| `kde`, `konsole` | KDE Plasma colours, Konsole |
| `gtk`, `qt6ct` | GTK 3 and 4, Qt outside KDE |
| `icons`, `cursors` | Folders, files, a few apps, every pointer |
| `vscode`, `nvim`, `bat` | VS Code, Neovim, bat |
| `jetbrains` | IntelliJ IDEA, Rider and the other JetBrains IDEs, 2026.1 or newer |
| `alacritty`, `kitty`, `ghostty`, `zsh`, `starship`, `btop` | Terminals and what runs in them |
| `niri`, `dms` | niri, DankMaterialShell |
| `web` | CSS variables and a Tailwind 4 block |

By hand:

- niri: merge `niri/ophelia-midnight.kdl` into `~/.config/niri/config.kdl`, then run `niri validate`.
- DankMaterialShell: Settings, Theme & Colors, Custom, and pick `dms/ophelia.json`.
- Qt outside KDE: copy `qt6ct/*.conf` to `~/.config/qt6ct/colors/` and choose it in qt6ct with the Fusion style.
- zsh with powerlevel10k: source `zsh/ophelia-midnight.zsh` at the end of `~/.zshrc`.
- Starship: copy `starship/*.toml` to `~/.config/starship/` and point `STARSHIP_CONFIG` at the one you like, before `starship init`. To keep your own prompt, copy only the palette, as the top of the file explains.

## Palette

<img src="docs/palette.svg" alt="The fifteen colours as flowers, Midnight above and Matinee below" width="100%">

Eight neutrals set the stage and seven flowers do the talking. The values are also in [`palette/ophelia.json`](palette/ophelia.json), to make a port of your own.

<details>
<summary><b>All the hex values, and what each colour is for</b></summary>

<br>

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

</details>

## Licence

[MIT](LICENSE). Copyright © 2026 Vinicius Pessonio de Oliveira.

The licence covers the files here, except the logo in `vscode/icon.png` and `jetbrains/META-INF/pluginIcon.svg` and the artwork in `docs/hero-midnight.webp` and `docs/hero-matinee.webp` (all rights reserved), and not the name. If you publish a changed version, please give it a name of its own. “Based on Ophelia” is fine.
