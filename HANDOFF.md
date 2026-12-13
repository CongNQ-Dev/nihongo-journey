# Trạng thái dự án và việc còn lại

Nhánh: `claude/busy-hopper-o86n4r` (repo `CongNQ-Dev/nihongo-journey`), PR #6 vào `main` (chưa gộp). Đọc thêm `CLAUDE.md` (quy trình soạn bài) và `NOTES.md` (chi tiết kỹ thuật từng giai đoạn).

## Đã làm

**Nội dung**
- Minna bài 1–50 (tệp bài 12–61; tệp bài n = Minna n−11), kèm bảng chữ cái 0001–0011.
- Mẫu câu của 50 bài đã so với bảng chính thức của Japan Foundation. Từ vựng: `tools/check_vocab_coverage.py` báo **2652/2652** (đối chiếu bộ MinnaNoDS, chỉ để kiểm tra, không chép vào repo).
- 2409 thẻ ôn: thẻ ảnh cho 369 từ mới (Wikimedia Commons, ghi công ở trang nguồn ảnh) và thẻ chữ cho từ không có ảnh đúng nghĩa (104 từ) và từ chức năng.
- Bảng đối chiếu từng bài với giáo trình: `reference/doi-chieu/bai-NN.md` (sinh bằng `tools/doi_chieu.py`), nhãn nguồn trên từng bài.

**Đối chiếu nguồn mở**
- Kanji: 251 chữ so với KANJIDIC2 (On/Kun/Hán Việt/nghĩa), sửa 絵, 政, 中, 着.
- Từ vựng: 1450 cặp (cách đọc, chữ viết) so với JMdict, 1386 khớp; 64 không khớp là tên riêng, viết tắt, câu giao tiếp, cụm đếm, vài dạng chia (không phải lỗi). Công cụ: `tools/verify_dict.py`.
- Câu ví dụ: 931 mục dùng câu Tatoeba (CC BY 2.0 FR), đã đọc lại từng câu (xét khớp từ và nghĩa), chọn bằng `tools/tatoeba_match.py` vào `tools/tatoeba_ex.json` (849 câu từ lượt đầu + 82 câu bổ sung bằng `--missing`, chỉ lấy mục một từ, bỏ mục nhiều từ và mục ngữ pháp).
- Cách đọc (furigana dạng chữ) cho 737/846 câu có chữ Hán: chỉ ghi khi cách đọc ghép từ từ vựng khoá học trùng SudachiPy (`tools/tatoeba_add_reading.py`); 109 câu hai bên không trùng nên để trống.
- Ghi nguồn: EDRDG (CC BY-SA 4.0), KanjiVG (CC BY-SA 3.0), Wikimedia Commons, Tatoeba ở trang ghi nguồn, README, NOTES.

## Chưa có nguồn hoặc chưa đối chiếu (nói rõ khi báo cáo với người học)

- Đối chiếu từng bài với sách Minna: `tools/source_status.json` đang trống. Chỉ ghi `{"<bài Minna>": {"verified": "YYYY-MM-DD"}}` khi người học đã so xong bài đó.
- Khoảng 1650 mục còn dùng câu ví dụ tự soạn. Câu Tatoeba chỉ có bản dịch tiếng Anh; cách đọc chỉ có ở 737 câu, và hiển thị dạng "Đọc: ..." chứ chưa phải furigana trên chữ Hán.
- Nghĩa tiếng Việt của từ vựng, hội thoại, giải thích ngữ pháp, việc chọn chữ Hán đưa vào bài: do người soạn tự viết.
- Hán Việt của 着 ghi "(chưa xác minh)".
- Mục "Nguồn nên đọc" của bài 11–50 mới chỉ trỏ tới mục lục Tae Kim.
- Chưa có người Nhật kiểm tra câu ví dụ.
- Chưa có đề luyện JLPT N5/N4 và chặng N3 trở lên.

## Việc tiếp theo gợi ý

1. Người học so từng bài với sách bằng `reference/doi-chieu/`, báo chỗ sai để sửa ở `tools/minna_*.py`, rồi ghi trạng thái vào `source_status.json`.
2. Mục nhiều từ (có ／) và mục ngữ pháp (có ～) vẫn chưa có câu Tatoeba. Nếu thêm, phải đọc lại bằng mắt.
3. Tìm ảnh đúng nghĩa cho 104 từ còn thẻ chữ.
4. Gộp PR #6 vào `main` khi bạn thấy đủ.

## Quy trình sau mỗi thay đổi (theo `CLAUDE.md`)

```
python3 -I tools/check_vocab_coverage.py     # phải thoát 0
python3 -I tools/build.py                    # sinh lại trang và sw.js
```
Rồi mở thử các trang: không lỗi JS, không tràn ngang, không hỏng link. Khi báo cáo, ghi rõ **đã so cái gì với nguồn nào** và cái gì **chưa so**.

## Công cụ và nguồn
- `tools/verify_dict.py DIR [kanji|words|all]`: DIR chứa `kanjidic2.xml` và `JMdict_e` (tải từ `https://www.edrdg.org/kanjidic/kanjidic2.xml.gz` và `https://www.edrdg.org/pub/Nihongo/JMdict_e.gz`, giải nén; không lưu vào repo).
- `tools/tatoeba_match.py DIR OUT.json`: DIR chứa `jpn_sentences_detailed.tsv`, `jpn-eng_links.tsv`, `eng_sentences.tsv` (từ `downloads.tatoeba.org/exports/per_language/`).
- `tools/tatoeba_add_reading.py FILE.json`: cần SudachiPy (`python3 -m venv ENV && ENV/bin/pip install sudachipy sudachidict_core`), chỉ là công cụ kiểm tra, không phải phụ thuộc của trang web.
- Nguồn: JF Sentence Patterns (mẫu câu), MinnaNoDS (chỉ kiểm tra từ vựng), KANJIDIC2/JMdict (EDRDG), KanjiVG, Wikimedia Commons (ảnh), Tatoeba (câu ví dụ).
- Môi trường cloud chặn Wikimedia (429); tải ảnh nên làm trên máy cá nhân.
