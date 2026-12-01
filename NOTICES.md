# 第三方来源与许可证（Third-Party Notices）

本项目包含或派生自以下开源项目，特此致谢并注明许可。

## rime-ice（雾凇拼音）

- 来源：<https://github.com/iDvel/rime-ice>
- 许可证：GPL-3.0
- 用途：配置与词库的基础。`default.yaml`、`rime_ice.schema.yaml`、`melt_eng.schema.yaml`、`radical_pinyin.*`、`weasel.yaml`、`squirrel.yaml`、`symbols_*.yaml`、`cn_dicts/`、`en_dicts/en*.dict.yaml`、`lua/` 等大部分文件源自此项目。

## 中英释义滤镜（harry10086/rime-ice fork）

- 来源：<https://github.com/harry10086/rime-ice>
- 许可证：GPL-3.0
- 用途：`lua/dict_comment_filter.lua` 以及 CC-CEDICT / ECDICT → OpenCC 词典的生成思路（`others/script/build_dict_opencc.py`）。

## CC-CEDICT

- 来源：<https://www.mdbg.net/chinese/dictionary?page=cedict>
- 许可证：CC BY-SA 4.0
- 用途：中文 → 英文释义词典，`opencc/cedict.ocd2`。

## ECDICT

- 来源：<https://github.com/skywind3000/ECDICT>
- 许可证：MIT
- 用途：英文 → 中文释义词典 `opencc/ecdict.ocd2`，以及英文词库 `en_dicts/en_full.dict.yaml`（由 `tools/build_en_dict.py` 从 ECDICT 生成）。

---

各上游项目的具体许可条款以其各自仓库中的 LICENSE 文件为准。
