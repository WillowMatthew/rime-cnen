#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 ECDICT 的 OpenCC 文本 (word<Tab>gloss) 生成 Rime 英文词库（词 -> 词，两列）。

用法:
    python build_en_dict.py <ecdict_opencc.txt> <输出.dict.yaml>

ecdict_opencc.txt 是 ECDICT 转成的 OpenCC 文本词典（每行 word<Tab>gloss），
可用 fork 仓库的 others/script/build_dict_opencc.py 从 ECDICT 生成：
    https://github.com/harry10086/rime-ice/blob/main/others/script/build_dict_opencc.py

注意：Rime 词条第三列是「权重」(数字)，放注释会报 invalid entry definition，
所以这里只输出两列（词 -> 词），中文注释由 lua/dict_comment_filter.lua 运行时查 ECDICT 添加。
"""
import sys

HEADER = (
    '# Rime dictionary\n'
    '# encoding: utf-8\n'
    '# 自动生成自 ECDICT：英文词 -> 英文词\n'
    '---\n'
    'name: en_full\n'
    'version: "2026-12-01"\n'
    '...\n'
)


def main(src: str, dst: str) -> None:
    count = 0
    seen = set()
    with open(src, encoding='utf-8') as fin, open(dst, 'w', encoding='utf-8') as fout:
        fout.write(HEADER)
        for line in fin:
            line = line.rstrip('\n').rstrip('\r')
            if not line or line.startswith('#') or '\t' not in line:
                continue
            word = line.split('\t', 1)[0].strip().lower()
            if len(word) < 2 or not word.isascii() or not word.isalnum() or ' ' in word:
                continue
            if word in seen:
                continue
            seen.add(word)
            fout.write(f"{word}\t{word}\n")
            count += 1
    print(f"OK {count} entries -> {dst}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
