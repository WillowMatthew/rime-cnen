[English](README.en.md) | 简体中文

# rime-cnen

基于 [Rime](https://rime.im/)（小狼毫 Weasel / 鼠须管 Squirrel）的**中英对照输入法**配置。

打字时，**中文候选旁显示英文释义**，**英文候选旁显示中文释义**，另保留一个纯「打字机」模式给写代码——全程离线，不联网。

## 三种模式

| # | 模式 | 怎么进 | 效果 |
|---|---|---|---|
| ① | 打字机 | `Ctrl+Space` | 纯透传，无候选无注释（写代码） |
| ② | 中文 → 英文 | 雾凇拼音打拼音 | 中文候选 + 英文释义 |
| ③ | 英文 → 中文 | 「英文」方案打英文 | 英文候选 + 中文释义 |
| ⇄ | ②③ 之间切换 | `Shift+Space` | 在雾凇拼音 / 英文两方案间切换 |

> 关键理解：模式③ **不是** `Ctrl+Space` 切到的英文（那是打字机），而是留在「英文」方案里直接敲英文单词。

## 快捷键

| 按键 | 作用 | 生效范围 |
|---|---|---|
| `Ctrl+Space` | 中/英打字机切换 | 两个方案 |
| `Shift+Space` | 雾凇拼音 ⇄ 英文 方案切换 | 两个方案 |
| `Ctrl+m` | 全角/半角标点切换 | 仅雾凇拼音 |
| `Ctrl+Shift+E` | 开/关英文释义 | 仅雾凇拼音 |
| `F4` / `` Ctrl+` `` | 方案选单 | — |

## 特性

- **中英双向释义**：中文候选显示英文（CC-CEDICT），英文候选显示中文（ECDICT），由 `lua/dict_comment_filter.lua` + OpenCC 词典实现。
- **半角标点默认**：中文模式下 `, . ! ?` 等默认半角，`Ctrl+m` 一键切全角。
- **只保留中英文**：`Shift` 不切中英，只有 `Ctrl+Space` 切换；方案只有雾凇拼音 + 英文两个。
- **离线**：词库、释义词典全部本地，断网照用。

## 安装

1. 安装 Rime 前端（Windows 用小狼毫 [Weasel](https://github.com/rime/weasel/releases)，macOS 用鼠须管 Squirrel）。
2. 打开 Rime 用户目录（小狼毫：右键托盘图标 →「用户文件夹」；默认 `%APPDATA%\Rime`）。
3. 把本仓库的所有文件（除 `.git`）复制进去，覆盖同名文件。
4. 重新部署（小狼毫：右键托盘 →「重新部署」）。
5. 在系统输入法里加入「小狼毫 / 鼠须管」，切换到它即可。

> 提示：小狼毫可用 `WeaselSetup.exe /userdir:<路径>` 把用户目录指到任意位置。

## 目录结构

```
.
├── default.yaml              # 全局配置：方案列表、Ctrl+Space/Shift+Space、半角标点
├── rime_ice.schema.yaml      # 雾凇拼音方案（中文 → 英文释义）
├── melt_eng.schema.yaml      # 英文方案（英文 → 中文释义）
├── weasel.yaml / squirrel.yaml   # 小狼毫 / 鼠须管外观
├── lua/dict_comment_filter.lua   # 中英双向释义滤镜
├── opencc/                       # CC-CEDICT / ECDICT 词典（OpenCC ocd2）
├── cn_dicts/                     # 中文词库（雾凇拼音）
├── en_dicts/                     # 英文词库（含 9 万词 en_full）
└── tools/build_en_dict.py        # 从 ECDICT 生成英文词库的脚本
```

## 原理简述

中英释义的核心是 `dict_comment_filter.lua`：它把候选词作为 key，到 OpenCC 词典里查释义，写进候选的 comment（注释）字段。

- 中文候选 → 查 `opencc/cedict.ocd2`（CC-CEDICT 汉英词典）→ 英文释义。
- 英文候选 → 查 `opencc/ecdict.ocd2`（ECDICT 英汉词典）→ 中文释义。

词库条目只放 `词 → 词`（第三列是「权重」，放注释会报 `invalid entry definition`），注释一律由滤镜在运行时添加。

## 来源与许可证

本项目基于以下开源项目，详见 [NOTICES.md](NOTICES.md)：

| 项目 | 许可证 | 用途 |
|---|---|---|
| [rime-ice 雾凇拼音](https://github.com/iDvel/rime-ice) | GPL-3.0 | 配置与词库基础 |
| [harry10086/rime-ice](https://github.com/harry10086/rime-ice) | GPL-3.0 | 中英释义滤镜 |
| [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cedict) | CC BY-SA 4.0 | 中文→英文释义 |
| [ECDICT](https://github.com/skywind3000/ECDICT) | MIT | 英文→中文释义、英文词库 |

本项目整体以 **GPL-3.0** 发布（见 [LICENSE](LICENSE)）。
