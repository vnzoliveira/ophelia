# Ophelia for JetBrains IDEs

**Ophelia Midnight** is dark, **Ophelia Matinee** is light. Each colours the whole IDE and brings its own editor scheme. Needs version 2026.1 or newer.

## Build

```sh
python3 jetbrains/build.py
```

This reads `palette/ophelia.json`, writes `themes/` and packs `ophelia-jetbrains-<version>.jar`. Do not edit `themes/` by hand. The version comes from `META-INF/plugin.xml`.

## Install the file

Settings, Plugins, the gear icon, Install Plugin from Disk, and pick the `.jar`. Then choose a theme in Settings, Appearance & Behavior, Appearance.

## Licence

MIT, except the logo (`META-INF/pluginIcon.svg`): © 2026 Vinicius Pessonio de Oliveira, all rights reserved.
