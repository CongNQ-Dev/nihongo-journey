"""Ghi cách đọc (kana) cho câu Tatoeba có chữ Hán, dùng chính cách đọc của từ vựng khoá học (đã so JMdict).

Câu được tách bằng từ vựng/ngữ pháp đã học tới bài đó; mỗi từ chữ Hán lấy cách đọc kana của mục từ vựng tương ứng.
Câu nào có đoạn chữ Hán không tra được cách đọc thì không ghi (trả về None), không đoán.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tatoeba_match import FUNC, ENDINGS_POLITE, PUNCT, VOCAB, LESSONS

_KANJI = re.compile(r"[一-龯々]")
_CACHE = {}


def _clean(s):
    return re.sub(r"[\[［].*?[\]］]|[（(].*?[）)]", "", s or "").strip("－～-ー ")


def _pairs(kana, kanji):
    """[(chữ viết, cách đọc)] của một mục: kana-kana và kanji-kana (chỉ khi đối ứng rõ ràng)."""
    ks = [_clean(x) for x in re.split(r"[／、,]", kana) if _clean(x)]
    js = [_clean(x) for x in re.split(r"[／、,]", kanji or "") if _clean(x)]
    out = [(k, k) for k in ks]
    if js and len(ks) == 1:
        out += [(j, ks[0]) for j in js]
    elif js and len(js) == len(ks):
        out += list(zip(js, ks))
    return out


def reads_for(n):
    if n in _CACHE:
        return _CACHE[n]
    r = {}
    for lo, ws in FUNC.items():
        if lo <= n:
            for w in ws.split():
                r[w] = w
    items = [(v[0], v[1], v[2]) for v in VOCAB] + [(m, w[0], w[1]) for m, L in LESSONS.items() for w in L["words"]]
    for m, kana, kanji in items:
        if m > n:
            continue
        for form, rd in _pairs(kana, kanji):
            r.setdefault(form, rd)
            if form.endswith("ます") and len(form) > 2 and rd.endswith("ます"):
                st, sk = form[:-2], rd[:-2]
                ends = list(ENDINGS_POLITE) + (["て"] if n >= 25 else []) + (["た"] if n >= 31 else [])
                for e in ends:
                    r.setdefault(st + e, sk + e)
    _CACHE[n] = r
    return r


def reading(sentence, n):
    """Cách đọc kana của cả câu (giữ dấu câu), hoặc None nếu có chữ Hán không tra được."""
    r = reads_for(n)
    mx = max(map(len, r))
    out = []
    for chunk in re.split(r"([。、！？!?,.\s「」…～〜]+)", sentence):
        if not chunk:
            continue
        if chunk[0] in PUNCT or chunk.isspace():
            out.append(chunk)
            continue
        # DP: ít đoạn nhất
        INF = 10 ** 9
        best = [(INF, None)] * (len(chunk) + 1)
        best[0] = (0, None)
        for i in range(len(chunk)):
            if best[i][0] >= INF:
                continue
            for j in range(i + 1, min(len(chunk), i + mx) + 1):
                if chunk[i:j] in r and best[i][0] + 1 < best[j][0]:
                    best[j] = (best[i][0] + 1, i)
        if best[len(chunk)][0] >= INF:
            return None
        segs, j = [], len(chunk)
        while j > 0:
            i = best[j][1]
            segs.append(r[chunk[i:j]]); j = i
        out.append("".join(reversed(segs)))
    return "".join(out)


if __name__ == "__main__":
    import json
    m = json.load(open(sys.argv[1], encoding="utf-8"))
    ok = bad = 0
    for k, v in m.items():
        n = int(k.split("|")[1])
        if not _KANJI.search(v["jp"]):
            continue
        rd = reading(v["jp"], n)
        if rd:
            ok += 1
            if ok <= 12: print(v["jp"], "→", rd)
        else:
            bad += 1
    print("có chữ Hán:", ok + bad, "| ghi được cách đọc:", ok, "| không ghi được:", bad)
