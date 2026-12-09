# Novel

A lightweight novel browser and reader for Noctalia — **Browse**, **Library**
and a distraction-free **Reader**, with multiple sources. Colors come from the
active Noctalia palette, so it always matches your theme.

Ported from a Quickshell/QML panel to the Noctalia v5 (Luau) plugin system.

## Panels

| Panel    | Command                                    |
| -------- | ------------------------------------------ |
| `reader` | `noctalia msg panel-toggle gigi/novel:reader` |

## Features

- **Browse** — Hot / Latest lists and full-text search, cover grid.
- **Sources** — FreeWebNovel, Chikari, NovelArrow (switch live from the panel).
- **Detail** — cover, author, status, genres, description, filterable and
  sortable chapter list, Continue / Next Chapter.
- **Library** — saved novels with last-read chapter; stored in the plugin's own
  data directory.
- **Reader** — clean paragraphs, adjustable text size, progress bar, prev/next
  chapter, paragraph-level highlighting.

## Keyboard

Reader:

| Key       | Action              |
| --------- | ------------------- |
| `b`       | Back (to detail/list/close) |
| `j` / `k` | Move down / up through paragraphs (wraps to next/previous chapter at the ends) |
| `m`       | Highlight / unhighlight the focused paragraph |
| `n` / `p` | Next / previous chapter |
| `l`       | Toggle library       |
| `+` / `-` | Larger / smaller text |

Clicking a paragraph also toggles its highlight. Highlights are saved per
chapter in the plugin's data directory (`highlights.json`).

Detail:

| Key | Action                  |
| --- | ----------------------- |
| `b` | Back to the list        |
| `l` | Toggle library          |
| `s` | Start from chapter 1    |
| `c` | Continue last read      |
| `n` | Read the next chapter   |

## Requirements

- Noctalia v5 with plugin API 43 or newer
- `python3`
- Python packages: `Pillow` (cover resizing) and `curl_cffi` (preferred HTTP
  client for some sources)

Install them system-wide or in a virtualenv:

```sh
python3 -m venv ~/.venvs/novel
~/.venvs/novel/bin/pip install curl_cffi pillow
```

If you use a venv, point the plugin's **Python executable** setting at the
venv's absolute path. Relative paths and `~` are not expanded:

```toml
[plugin_settings."gigi/novel"]
python = "/home/you/.venvs/novel/bin/python"
```

On Arch, `Pillow` is `python-pillow`; `curl_cffi` is in the AUR or installable
with `pip`.

## Backend

The Python backend (`novel_server/`) is started on demand and listens on
`127.0.0.1:5151`. It shuts itself down after 15 minutes of inactivity
(`NOVEL_IDLE_SECONDS` to override), so it uses no RAM while the panel is closed.

Resource use is kept small on purpose:

- covers are downscaled server-side to the width the panel asks for
  (`?w=240`) and re-encoded as JPEG;
- the in-memory image cache is tiny (24 entries) and covers are cached on disk
  (trimmed to 120 files);
- the freewebnovel chapter-list cache keeps only the 20 newest files.

## Install

Clone straight into your Noctalia plugins directory:

```sh
git clone https://github.com/<your-github-username>/noctalia-novel-plugin \
  ~/.local/share/noctalia/plugins/novel

noctalia msg plugins enable gigi/novel
noctalia msg panel-toggle gigi/novel:reader
```

The plugin directory must be named `novel`. If
`~/.local/share/noctalia/plugins/novel` already exists, remove or rename it
first; you can also copy these files there manually.

Bind it to a key. For niri:

```kdl
Mod+Shift+N { spawn "noctalia" "msg" "panel-toggle" "gigi/novel:reader"; }
```

## Uninstall

```sh
noctalia msg plugins disable gigi/novel
rm -rf ~/.local/share/noctalia/plugins/novel
```

## License

MIT — see [LICENSE](LICENSE).
