"""Sinh tools/ojad.json: trọng âm (và mã âm thanh) của từng thẻ từ vựng, lấy từ OJAD
(Online Japanese Accent Dictionary, Đại học Tokyo — https://www.gavo.t.u-tokyo.ac.jp/ojad/).
OJAD dành cho học tập, giáo dục, không dùng cho mục đích thương mại (https://www.gavo.t.u-tokyo.ac.jp/ojad/pages/notes).
Chỉ lưu SỐ trọng âm và MÃ âm thanh; file mp3 không chép vào repo, trang phát thẳng từ máy chủ OJAD.

    python3 -I tools/ojad.py CACHE_DIR [--fetch]

CACHE_DIR chứa pages/ (danh sách giáo trình みんなの日本語, 74 trang) và q/ (tra từng từ). Thiếu thì chỉ tải khi có --fetch,
mỗi yêu cầu cách nhau 2 giây. Bộ nhớ tạm này không nằm trong repo.

ojad.json: { id thẻ: {"a": số trọng âm (hoặc danh sách nếu OJAD ghi nhiều cách nhấn), "s": "731_2_1" (nếu có âm thanh)} }
Số a: 0 = bằng (heiban); 1 = hạ ngay sau mora đầu; n = hạ sau mora thứ n (mora = nhịp, ゃゅょ đi với chữ trước).
Với tính từ な, bỏ な cuối. Chỉ ghi khi kana khớp đúng và mọi mục trùng kana (cùng chữ Hán nếu có) cho cùng một số; còn lại bỏ, không đoán.
"""
import collections, hashlib, html, json, os, re, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "nihongo-journey personal study (non-commercial)"
BASE = "https://www.gavo.t.u-tokyo.ac.jp/ojad/search/index/"


def hira(t):
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in t)


def parse(h):
    out = []
    for blk in re.split(r'<tr id="word_', h)[1:]:
        m = re.search(r'<p class="midashi_word">(.*?)</p>', blk, re.S)
        if not m:
            continue
        mid = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        forms = {}
        for tdm in re.finditer(r'<td class="katsuyo katsuyo_(\w+?)_js">(.*?)</td>', blk, re.S):
            name, td = tdm.groups()
            variants = []
            for vb in td.split('<div class="katsuyo_proc">')[1:]:     # một ô có thể có nhiều cách nhấn
                if "accented_word" not in vb:
                    continue
                moras = [(c, "".join(re.findall(r'<span class="char">([^<]*)</span>', inner)))
                         for c, inner in re.findall(r'<span class="([^"]*?)mola_-?\d+">\s*<span class="inner">((?:\s*<span class="char">[^<]*</span>)+)', vb, re.S)]
                kana, top = "", None
                for i, (cls, ch) in enumerate(moras):
                    kana += ch
                    if "accent_top" in cls:
                        top = i + 1
                aud = re.findall(r'id="(\d+_\d+_\d+)_female"', vb)
                variants.append(dict(kana=kana, acc=top or 0, audio=aud[0] if aud else None))
            if variants and len({v["kana"] for v in variants}) == 1:
                accs = list(dict.fromkeys(v["acc"] for v in variants))
                forms[name] = dict(kana=variants[0]["kana"], accs=accs, audio=next((v["audio"] for v in variants if v["audio"]), None))
        out.append(dict(midashi=mid, forms=forms))
    return out


def get(url, path, fetch):
    if os.path.exists(path) and os.path.getsize(path) > 5000:
        return open(path, encoding="utf-8", errors="replace").read()
    if not fetch:
        return None
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for _ in range(3):
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40).read()
            open(path, "wb").write(d)
            time.sleep(2)
            return d.decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            print("lỗi", url, e)
            time.sleep(5)
    return None


SZ_URL = "https://www.gavo.t.u-tokyo.ac.jp/ojad/phrasing/index"
SZ_FORM = {"data[Phrasing][curve]": "advanced", "data[Phrasing][accent]": "advanced", "data[Phrasing][accent_mark]": "all",
           "data[Phrasing][estimation]": "crf", "data[Phrasing][analyze]": "true", "data[Phrasing][phrase_component]": "invisible",
           "data[Phrasing][param]": "invisible", "data[Phrasing][subscript]": "visible", "data[Phrasing][jeita]": "invisible", "_method": "POST"}


def sz_fetch(text, cache, fetch):
    path = os.path.join(cache, "sz", hashlib.md5(text.encode()).hexdigest() + ".html")
    if os.path.exists(path) and os.path.getsize(path) > 5000:
        return open(path, encoding="utf-8", errors="replace").read()
    if not fetch:
        return None
    os.makedirs(os.path.dirname(path), exist_ok=True)
    body = urllib.parse.urlencode({**SZ_FORM, "data[Phrasing][text]": text}).encode()
    for _ in range(3):
        try:
            d = urllib.request.urlopen(urllib.request.Request(SZ_URL, data=body, headers={"User-Agent": UA}), timeout=60).read()
            open(path, "wb").write(d)
            time.sleep(2)
            return d.decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            print("lỗi Suzuki-kun", text, e)
            time.sleep(5)
    return None


def sz_parse(h):
    """Suzuki-kun -> (kana, cờ từng mora): L thấp, H cao, T cao cuối cùng trước chỗ hạ. None nếu có nhiều dòng / lỗi."""
    rows = re.findall(r'<div class="phrasing_text">(.*?)</div>', h, re.S)
    if len(rows) != 1:
        return None
    kana, flags = "", ""
    for cls, inner in re.findall(r'<span class="([^"]*?)mola_\d+">\s*<span class="inner">((?:\s*<span class="char">[^<]*</span>)+)', rows[0], re.S):
        kana += "".join(re.findall(r'<span class="char">([^<]*)</span>', inner))
        flags += "T" if "accent_top" in cls else "H" if "accent_plain" in cls else "L"
    return (kana, flags) if kana else None


def sz_moras(kana):
    ms = []
    for ch in kana:
        if re.match(r"[ゃゅょぁぃぅぇぉャュョァィゥェォ]", ch) and ms:
            ms[-1] += ch
        else:
            ms.append(ch)
    return ms


CLEAN = lambda t: re.sub(r"\[.*?\]|［.*?］|[（(].*?[)）]|[～〜－。？！、]", "", t).strip()  # noqa: E731


# Từ trùng kana nhưng OJAD có nhiều mục nhấn khác nhau (nghĩa khác nhau) mà thẻ không có chữ Hán để chọn:
# chọn mục theo NGHĨA CỦA THẺ trong khoá này. Chỉ dùng khi tự động không phân biệt được.
PICK = {"あつい": "厚い", "かめ": "亀", "きしゃ": "汽車", "ここ": "ここ", "せき": "咳", "せんだい": "仙台",
        "のぞみ": "のぞみ(新幹線)", "は": "歯", "はし": "橋", "くらす": "クラス"}
# そう (đúng thế): OJAD chỉ có 沿う / 相 / 僧 / 層, không phải từ này → không chọn mục nào, để Suzuki-kun ước lượng.
NOT_IN_OJAD = {"そう"}


def parts_of(c):
    """Thẻ có thể gồm nhiều từ ngăn bằng ／ (ví dụ しろい／くろい): trả về [(kana, kanji hoặc "")] cho từng phần.
    Phần có dấu cách (cụm từ, câu) hoặc là đuôi đếm ～ thì để trống (OJAD là từ điển từ đơn, không có)."""
    ws = re.split(r"[／/]", c["word"])
    ks = re.split(r"[／/]", c.get("kanji") or "")
    ks = ks if len(ks) == len(ws) else [""] * len(ws)
    out = []
    for w, k in zip(ws, ks):
        ok = w.strip() and " " not in w.strip() and not re.match(r"\s*[～〜－]", w) and not re.search(r"[0-9０-９]", w)
        out.append((CLEAN(w), CLEAN(k)) if ok and CLEAN(w) else ("", ""))
    return out


def sz_worker(cache, k, n):
    todo = [l for l in open(os.path.join(cache, "need_sz.txt"), encoding="utf-8").read().split("\n") if l]
    for i, t in enumerate(todo):
        if i % n == k:
            sz_fetch(t, cache, True)
    print("xong", k)


def main():
    cache = sys.argv[1]
    fetch = "--fetch" in sys.argv
    if "--sz-worker" in sys.argv:
        k, n = sys.argv[sys.argv.index("--sz-worker") + 1:][:2]
        return sz_worker(cache, int(k), int(n))
    s = open(os.path.join(ROOT, "assets", "cards.js"), encoding="utf-8").read()
    cards = [c for c in json.loads(s[s.index("window.CARDS = ") + 15:].rstrip().rstrip(";")) if c["type"] == "vocab"]
    entries = []
    for p in range(1, 75):
        h = get(BASE + "textbook:1/order:name" + (f"/page:{p}" if p > 1 else ""), os.path.join(cache, "pages", f"p{p}.html"), fetch)
        entries += parse(h) if h else []

    def build(entries):
        idx = collections.defaultdict(list)
        for w in entries:
            head = re.sub(r"\[.*?\]", "", w["midashi"].split("・")[0]).strip()
            for rank, name in enumerate(("jisho", "masu", "te", "ta", "nai")):
                f = w["forms"].get(name)
                if f:
                    kana = f["kana"]
                    if "[な]" in w["midashi"] and name == "jisho" and kana.endswith("な"):
                        kana = kana[:-1]          # tính từ な: OJAD ghi cả な, thẻ chỉ có phần gốc
                    idx[hira(kana)].append((head, tuple(f["accs"]), f["audio"], rank))
        return idx

    idx = build(entries)
    queried, need = set(), []
    for c in cards:
        for kana, kj in parts_of(c):
            q = kj or kana
            if not q or q in queried:
                continue
            # chỉ tra thêm khi chưa có trong danh sách giáo trình hoặc đã tra (thẻ có kanji vẫn tra theo kanji như trước)
            path = os.path.join(cache, "q", hashlib.md5(q.encode()).hexdigest() + ".html")
            cand = idx.get(hira(kana))
            if cand and not os.path.exists(path) and (not kj or len({x[1] for x in cand if x[3] == min(y[3] for y in cand)}) == 1):
                continue                      # đã có, không cần tra thêm (chỉ tra theo chữ Hán khi các mục trùng kana nhấn khác nhau)
            queried.add(q)
            if not fetch and not os.path.exists(path):
                need.append(q)
            h = get(BASE + "word:" + urllib.parse.quote(q), path, fetch)
            entries += parse(h) if h else []
    idx = build(entries)

    def look(kana, kj):
        cand = idx.get(hira(kana), [])
        if not cand:
            return None, "miss"
        best = min(x[3] for x in cand)
        cand = [x for x in cand if x[3] == best]        # ưu tiên dạng từ điển / ます hơn て, た, ない
        pick = [x for x in cand if kj and x[0] == kj] or cand
        if len({x[1] for x in pick}) != 1 and hira(kana) in PICK:
            pick = [x for x in cand if x[0] == PICK[hira(kana)]] or pick
        if hira(kana) in NOT_IN_OJAD:
            return None, "miss"
        if len({x[1] for x in pick}) != 1:
            if os.environ.get("OJAD_DEBUG"):
                print("AMB", kana, kj, [(x[0], x[1]) for x in pick])
            return None, "amb"
        return pick[0], "ok"

    def estimate(c, i, kana, kj):
        """Phần mà OJAD (từ điển) không có: nhờ Suzuki-kun của OJAD ước lượng. Chỉ nhận khi cách đọc máy trả về khớp đúng kana của thẻ."""
        raw = re.split(r"[／/]", c["word"])[i]
        if not raw.strip() or re.search(r"[～〜－0-9０-９A-Za-z…]", raw):
            return None
        want = hira(re.sub(r"[\s。、？！]", "", CLEAN(raw)))
        kt = re.sub(r"[\s。、？！]", "", CLEAN(raw))                 # giữ katakana như thẻ
        # máy phân tích tốt hơn khi có chữ Hán; nếu nó đọc khác kana của thẻ (何階 → なんかい) thì thử lại bằng chính kana của thẻ
        for text in dict.fromkeys([t for t in (kj, kt) if t]):
            h = sz_fetch(text, cache, fetch)
            if h is None and not fetch:
                need_sz.append(text)
                return None
            r = sz_parse(h) if h else None
            if r and hira(r[0]) == want and len(sz_moras(r[0])) == len(r[1]):
                return r[1]
        sz_bad.append(c["word"])
        return None

    res, amb, miss, need_sz, sz_bad = {}, [], [], [], []
    n_est = 0
    for c in cards:
        parts = parts_of(c)
        raws = re.split(r"[／/]", c["word"])
        got = [look(k, j) if k else (None, "skip") for k, j in parts]
        ps = []
        for i, ((x, st), (k, j)) in enumerate(zip(got, parts)):
            if st == "ok":
                ps.append(x[1][0] if len(x[1]) == 1 else list(x[1]))
            elif st == "amb":
                amb.append(c["word"]); ps.append(None)
            else:
                e = estimate(c, i, k, j)
                n_est += e is not None
                ps.append(e)
        if all(p is None for p in ps):
            miss.append(c["word"]); continue
        if len(parts) == 1:
            x, st = got[0]
            res[c["id"]] = {"a": ps[0], **({"s": x[2]} if st == "ok" and x[2] else {})}
        else:
            res[c["id"]] = {"p": ps}
    json.dump(res, open(os.path.join(ROOT, "tools", "ojad.json"), "w", encoding="utf-8"), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    print(f"thẻ từ vựng {len(cards)}: có trọng âm OJAD {len(res)} (nhiều phần {sum(1 for v in res.values() if 'p' in v)}, phần do Suzuki-kun ước lượng {n_est}, có âm thanh {sum(1 for v in res.values() if 's' in v)}), mơ hồ {len(amb)}, OJAD không có {len(miss)}")
    print("MƠ HỒ:", " ".join(amb[:60]))
    open(os.path.join(cache, "need_sz.txt"), "w", encoding="utf-8").write("\n".join(dict.fromkeys(need_sz)))
    open(os.path.join(cache, "sz_bad.txt"), "w", encoding="utf-8").write("\n".join(sz_bad))
    open(os.path.join(cache, "need.txt"), "w", encoding="utf-8").write("\n".join(need))
    open(os.path.join(cache, "miss.txt"), "w", encoding="utf-8").write("\n".join(miss))


main()
