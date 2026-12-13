"""Thay câu ví dụ tự soạn bằng câu Tatoeba (CC BY 2.0 FR) nếu có trong tools/tatoeba_ex.json.

File json do `tools/tatoeba_match.py` sinh ra; khoá: "VOCAB|<bài>|<kana>" hoặc "words|<bài>|<kana>".
Trường "kana" (nếu có) là cách đọc của câu, chỉ ghi khi hai nguồn độc lập trùng nhau (xem tatoeba_add_reading.py).
Bản dịch kèm theo là tiếng Anh của Tatoeba (không có tiếng Việt), ghi rõ số câu và tác giả để truy nguồn.
"""
import json, os

_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tatoeba_ex.json")
try:
    _D = json.load(open(_PATH, encoding="utf-8"))
except FileNotFoundError:
    _D = {}


def override(src, n, kana, ex, exvn):
    r = _D.get(f"{src}|{n}|{kana}")
    if not r:
        return ex, exvn
    doc = f'Đọc: {r["kana"]} · ' if r.get("kana") else ""
    return r["jp"], f'{doc}{r["en"]} (Tatoeba #{r["id"]}, {r["user"]}, CC BY 2.0 FR)'


def is_tatoeba(src, n, kana):
    return f"{src}|{n}|{kana}" in _D
