# IRIQODE for Zed

**A spectral dark theme for Zed.**

IRIQODE uses a deep near-black foundation, quiet layered surfaces, and a controlled syntax spectrum: coral, rose, pink, violet, indigo, electric blue, and cyan. Color is assigned by semantic role rather than decoration.

## Palette

| Role | Color |
|---|---|
| Editor background | `#090B10` |
| Base surface | `#11151D` |
| Elevated surface | `#171C26` |
| Borders | `#252936` |
| Selection | `#30344A` |
| Foreground | `#E8EAF0` |
| Variables | `#FF806B` |
| Parameters | `#F39A86` |
| Properties | `#E995B9` |
| Constants | `#C18BDF` |
| Keywords | `#A58BFF` |
| Functions | `#72C9FF` |
| Types | `#64D9DC` |
| Strings | `#E6A5C7` |
| Numbers | `#F2B879` |
| Comments | `#737C8D` |

## Install locally

Copy the theme file into Zed's local themes directory:

```bash
mkdir -p ~/.config/zed/themes
cp themes/IRIQODE.json ~/.config/zed/themes/IRIQODE.json
```

Open the Theme Selector with `Ctrl+K`, then `Ctrl+T`, and choose **IRIQODE Dark**. Restart Zed if the theme does not appear immediately.

## Semantic highlighting

Zed's Tree-sitter syntax highlighting is styled by this theme. Zed's semantic tokens are disabled by default; enable combined mode to let language servers refine distinctions such as variables, parameters, properties, functions, and types:

```json
{
  "semantic_tokens": "combined"
}
```

Add that setting to your Zed `settings.json`. Languages and language servers expose different token coverage, so exact highlighting varies by language.

## Theme extension

This repository follows Zed's theme-extension layout:

- `extension.toml` — extension metadata
- `themes/IRIQODE.json` — IRIQODE theme family
- `scripts/validate.py` — validates the theme against Zed's published JSON schema

The theme can be installed locally as a JSON theme. Catalog distribution can follow after the repository meets Zed's extension publishing requirements.

## Design parity

This is a native Zed implementation of the IRIQODE color system, not a copy of the VS Code or Neovim theme files. Zed's own interface model and Tree-sitter capture names are used. Terminal window decorations and operating-system chrome remain outside the theme's control.

## Related themes

- [IRIQODE for VS Code](https://github.com/icrmahin/IRIQODE)
- [IRIQODE.nvim](https://github.com/icrmahin/IRIQODE.nvim)

## License

All rights reserved. See [LICENSE](LICENSE).
