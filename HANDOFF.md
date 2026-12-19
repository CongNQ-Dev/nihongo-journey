# Trạng thái dự án và việc còn lại

Đọc `CLAUDE.md` (quy trình soạn bài) và `NOTES.md` (chi tiết kỹ thuật từng giai đoạn). Mọi thứ dưới đây đã nằm trên `main`.

## Đã làm
- Minna bài 1–50 (tệp bài 12–61; tệp bài n = Minna n−11), kèm bảng chữ cái. Mẫu câu 50 bài đã so với bảng JF; từ vựng 2652/2652 (`tools/check_vocab_coverage.py`, đối chiếu MinnaNoDS chỉ để kiểm tra).
- 2409 thẻ ôn: thẻ ảnh (Wikimedia Commons) cho đủ 707 từ chụp ảnh được; thẻ chữ chỉ còn cho từ chức năng / câu cố định.
- Đối chiếu từ điển mở (`tools/verify_dict.py`): 251 chữ Hán vs KANJIDIC2; 1450 cặp (cách đọc, chữ viết) vs JMdict, 1386 khớp, 64 không khớp là tên riêng, viết tắt, câu giao tiếp, cụm đếm, vài dạng chia.
- Câu ví dụ Tatoeba (CC BY 2.0 FR): 931 mục, đã đọc từng câu, kèm furigana do Tatoeba tạo (`tools/tatoeba_furi.py`). Bản dịch chỉ có tiếng Anh.
- Bảng đối chiếu từng bài với giáo trình (`reference/doi-chieu/`, `tools/doi_chieu.py`), liên kết Tae Kim đúng mục (`tools/taekim_map.py`), đề thử kiểu JLPT N5/N4 tự sinh từ từ vựng đã đối chiếu JMdict (`jlpt.html`).
- Ghi nguồn: EDRDG, KanjiVG, Wikimedia Commons, Tatoeba ở trang ghi nguồn, README, NOTES.

## Chưa có nguồn hoặc chưa đối chiếu (nói rõ khi báo cáo với người học)
- Đối chiếu từng bài với sách Minna: `tools/source_status.json` trống. Chỉ ghi `{"<bài Minna>": {"verified": "YYYY-MM-DD"}}` khi người học đã so xong bài đó.
- Khoảng 1650 mục còn dùng câu ví dụ tự soạn. Mục nhiều từ (／) và mục ngữ pháp (～) chưa có câu Tatoeba. Furigana của Tatoeba không có chuyên gia duyệt.
- Nghĩa tiếng Việt, hội thoại, giải thích ngữ pháp, việc chọn chữ Hán: do người soạn tự viết, chưa có nguồn.
- Hán Việt của 着 lấy từ Wiktionary, nên đối chiếu thêm từ điển Hán Việt giấy.
- Đề thử JLPT chỉ là đề tự sinh (từ vựng/chữ Hán và điền trợ từ を／へ／から／まで từ câu ví dụ), không phải đề chính thức. Dạng điền trợ từ có thể có câu khác cũng đúng. Chưa có đọc hiểu, chưa có chặng N3 trở lên.
- Chưa có người Nhật kiểm tra câu ví dụ.
- `tools/taekim_map.py` không còn được `minna_pages.py` import (link Tae Kim đã bỏ khỏi trang bài). Bài 34 và 42 không có mục Tae Kim khớp (đã tìm ngày 2026-12-19); bài 45 chỉ khớp phần 「のに」.
- Không nới điều kiện lọc Tatoeba: nới sẽ đưa vào câu có từ chưa học tới bài đó, trái quy tắc câu ví dụ trong `CLAUDE.md`.
- 104 từ trước đây còn thẻ chữ nay đã có ảnh. Một số ảnh chỉ minh hoạ tương đối (ví dụ 保険証, レポート, 村, 網棚) vì Commons ít ảnh đúng nghĩa; ảnh nào sai thì đổi chỉ số trong `tools/image_picks.json` rồi chạy `fetch_images.py download`.

## Quy trình sau mỗi thay đổi (theo `CLAUDE.md`)
```
python3 -I tools/check_vocab_coverage.py     # phải thoát 0
python3 -I tools/build.py                    # sinh lại trang và sw.js
```
Rồi mở thử các trang: không lỗi JS, không tràn ngang, không hỏng link. Khi báo cáo, ghi rõ **đã so cái gì với nguồn nào** và cái gì **chưa so**.

## Công cụ
- `tools/verify_dict.py DIR [kanji|words|all]`: DIR chứa `kanjidic2.xml`, `JMdict_e` (edrdg.org).
- `tools/tatoeba_match.py DIR OUT.json [--missing tatoeba_ex.json]` rồi `tools/tatoeba_furi.py DIR`: DIR chứa các tệp từ `downloads.tatoeba.org/exports/per_language/` (`jpn_sentences_detailed`, `jpn-eng_links`, `eng_sentences`, `jpn_transcriptions`). Không lưu dữ liệu Tatoeba nguyên bản vào repo.
