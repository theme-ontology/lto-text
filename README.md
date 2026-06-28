# LTO Text

A Sublime Text package for `.st.txt` and `.th.txt` Literary Theme Ontology text files that uses Aethra-inspired light and dark color schemes.

## Included files

- `LTO Text.sublime-syntax`
- `LTO Text (Light).sublime-color-scheme`
- `LTO Text (Dark).sublime-color-scheme`
- `LTO Text.sublime-settings`

## Installation

1. In Sublime Text, open **Preferences → Browse Packages…**.
2. Open the `User` folder.
3. Copy all three files into `User`.
4. Open a `.st.txt` or `.th.txt` file. Sublime should automatically assign the `LTO Text` syntax from the file extension.

The settings file uses automatic switching:

```json
{
    "color_scheme": "auto",
    "light_color_scheme": "Packages/User/LTO Text (Light).sublime-color-scheme",
    "dark_color_scheme": "Packages/User/LTO Text (Dark).sublime-color-scheme"
}
```

You can also manually select either color scheme through `Preferences > Select Color Scheme`.
