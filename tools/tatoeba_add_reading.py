"""Thêm trường "kana" (cách đọc) vào các câu có chữ Hán trong tatoeba_ex.json — chỉ khi hai nguồn độc lập trùng nhau:
(1) cách đọc ghép từ từ vựng khoá học (tools/tatoeba_reading.py), (2) bộ phân tích hình thái SudachiPy (từ điển Sudachi).
Câu hai bên không trùng thì để trống (không đoán).

    python3 -m venv ENV && ENV/bin/pip install sudachipy sudachidict_core
    ENV/bin/python tools/tatoeba_add_reading.py tools/tatoeba_ex.json   # sửa tại chỗ
SudachiPy chỉ là công cụ kiểm tra, không phải phụ thuộc của trang web.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tatoeba_reading import reading, _KANJI
from sudachipy import dictionary, tokenizer

_TOK = dictionary.Dictionary().create()


def hira(s):
    s = "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in s)
    return re.sub(r"[。、！？!?,.\s「」…～〜?]", "", s)


def sudachi_reading(t):
    r = "".join(m.reading_form() for m in _TOK.tokenize(t, tokenizer.Tokenizer.SplitMode.C))
    return hira(r.replace("ワタクシ", "ワタシ").replace("ヲ", "オ")).replace("を", "お")


def main(path):
    m = json.load(open(path, encoding="utf-8"))
    ok = bad = 0
    for k, v in m.items():
        v.pop("kana", None)
        if not _KANJI.search(v["jp"]):
            continue
        ours = reading(v["jp"], int(k.split("|")[1]))
        if ours and hira(ours.replace(" ", "")).replace("を", "お") == sudachi_reading(v["jp"]):
            v["kana"] = ours.replace(" ", "")
            ok += 1
        else:
            bad += 1
    json.dump(m, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print(f"có chữ Hán: {ok + bad} | hai nguồn trùng, đã ghi cách đọc: {ok} | để trống: {bad}")


if __name__ == "__main__":
    main(sys.argv[1])
