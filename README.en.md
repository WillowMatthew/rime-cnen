English | [简体中文](README.md)

# rime-cnen

A [Rime](https://rime.im/) (Weasel / Squirrel) input configuration for **annotated Chinese-English input**.

As you type, **Chinese candidates show English glosses** and **English candidates show Chinese glosses**, plus a pure "typewriter" mode for coding — fully offline.

## Three modes

| # | Mode | How to enter | Effect |
|---|---|---|---|
| ① | Typewriter | `Ctrl+Space` | Raw pass-through, no candidates (coding) |
| ② | Chinese → English | Type pinyin (雾凇拼音) | Chinese candidates + English glosses |
| ③ | English → Chinese | Type English (英文 scheme) | English candidates + Chinese glosses |
| ⇄ | Switch ②↔③ | `Shift+Space` | Toggle between the two schemes |

> Key idea: mode ③ is **not** the English you reach via `Ctrl+Space` (that's the typewriter) — it's typing English words inside the 英文 scheme.

## Hotkeys

| Key | Action | Scope |
|---|---|---|
| `Ctrl+Space` | Toggle typewriter (Chinese/English) | both schemes |
| `Shift+Space` | Toggle 雾凇拼音 ⇄ 英文 | both schemes |
| `Ctrl+m` | Toggle full/half-width punctuation | 雾凇拼音 only |
| `Ctrl+Shift+E` | Toggle English glosses | 雾凇拼音 only |
| `F4` / `` Ctrl+` `` | Scheme menu | — |

## Features

- **Bidirectional glosses**: Chinese candidates show English (CC-CEDICT); English candidates show Chinese (ECDICT), via `lua/dict_comment_filter.lua` + OpenCC dictionaries.
- **Half-width punctuation by default**: `, . ! ?` stay half-width; `Ctrl+m` toggles full-width.
- **Only Chinese + English**: `Shift` doesn't switch languages; only `Ctrl+Space` does; just two schemes.
- **Offline**: all dictionaries are local.

## Installation

1. Install a Rime frontend (Weasel on Windows, Squirrel on macOS).
2. Open the Rime user directory (Weasel: right-click the tray icon → "User folder"; default `%APPDATA%\Rime`).
3. Copy all files from this repo (except `.git`) into it, overwriting.
4. Redeploy (Weasel: right-click the tray icon → "Redeploy").
5. Add the input method in your OS settings and switch to it.

> Tip: on Windows, `WeaselSetup.exe /userdir:<path>` can point the user directory anywhere.

## Directory structure

```
.
├── default.yaml              # global config: schemes, hotkeys, half-width punctuation
├── rime_ice.schema.yaml      # 雾凇拼音 scheme (Chinese → English glosses)
├── melt_eng.schema.yaml      # English scheme (English → Chinese glosses)
├── weasel.yaml / squirrel.yaml   # Weasel / Squirrel appearance
├── lua/dict_comment_filter.lua   # bidirectional gloss filter
├── opencc/                       # CC-CEDICT / ECDICT dictionaries (OpenCC ocd2)
├── cn_dicts/                     # Chinese dictionaries (雾凇拼音)
├── en_dicts/                     # English dictionaries (incl. 90k-word en_full)
└── tools/build_en_dict.py        # generates the English wordlist from ECDICT
```

## How the glosses work

`dict_comment_filter.lua` looks up each candidate's text in an OpenCC dictionary and writes the result into the candidate's comment field.

- Chinese candidates → `opencc/cedict.ocd2` (CC-CEDICT) → English glosses.
- English candidates → `opencc/ecdict.ocd2` (ECDICT) → Chinese glosses.

Dictionary entries only contain `word → word` (the third column is the *weight*, not a comment — putting a comment there triggers `invalid entry definition`), so glosses are added at runtime by the filter.

## Sources & license

Based on the following open-source projects (see [NOTICES.md](NOTICES.md)):

| Project | License | Used for |
|---|---|---|
| [rime-ice](https://github.com/iDvel/rime-ice) | GPL-3.0 | config & dictionaries base |
| [harry10086/rime-ice](https://github.com/harry10086/rime-ice) | GPL-3.0 | the gloss filter |
| [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cedict) | CC BY-SA 4.0 | Chinese → English glosses |
| [ECDICT](https://github.com/skywind3000/ECDICT) | MIT | English → Chinese glosses, English wordlist |

The project is released under **GPL-3.0** (see [LICENSE](LICENSE)).
