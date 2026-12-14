# Trạng thái dự án và việc còn lại

Đọc `CLAUDE.md` (quy trình soạn bài) và `NOTES.md` (chi tiết kỹ thuật từng giai đoạn). Mọi thứ dưới đây đã nằm trên `main`.

## Đã làm
- Minna bài 1–50 (tệp bài 12–61; tệp bài n = Minna n−11), kèm bảng chữ cái. Mẫu câu 50 bài đã so với bảng JF; từ vựng 2652/2652 (`tools/check_vocab_coverage.py`, đối chiếu MinnaNoDS chỉ để kiểm tra).
- 2409 thẻ ôn: thẻ ảnh (Wikimedia Commons) cho 369 từ mới, thẻ chữ cho 104 từ không tìm được ảnh đúng nghĩa và từ chức năng.
- Đối chiếu từ điển mở (`tools/verify_dict.py`): 251 chữ Hán vs KANJIDIC2; 1450 cặp (cách đọc, chữ viết) vs JMdict, 1386 khớp, 64 không khớp là tên riêng, viết tắt, câu giao tiếp, cụm đếm, vài dạng chia.
- Câu ví dụ Tatoeba (CC BY 2.0 FR): 931 mục, đã đọc từng câu, kèm furigana do Tatoeba tạo (`tools/tatoeba_furi.py`). Bản dịch chỉ có tiếng Anh.
- Bảng đối chiếu từng bài với giáo trình (`reference/doi-chieu/`, `tools/doi_chieu.py`), liên kết Tae Kim đúng mục (`tools/taekim_map.py`), đề thử kiểu JLPT N5/N4 tự sinh từ từ vựng đã đối chiếu JMdict (`jlpt.html`).
- Đã so nghĩa tiếng Việt của 2651 từ với gloss tiếng Anh/Pháp của MinnaNoDS (không phải sách giấy); sửa コピーします, いい, ～さん. Đã xoá tên trường hư cấu "みんなの がっこう"; checker bỏ qua mục sách ghi "fictive".
- Ghi nguồn: EDRDG, KanjiVG, Wikimedia Commons, Tatoeba ở trang ghi nguồn, README, NOTES.

## Chưa có nguồn hoặc chưa đối chiếu (nói rõ khi báo cáo với người học)
- Đối chiếu từng bài với sách Minna: `tools/source_status.json` trống. Chỉ ghi `{"<bài Minna>": {"verified": "YYYY-MM-DD"}}` khi người học đã so xong bài đó.
- Khoảng 1650 mục còn dùng câu ví dụ tự soạn. Mục nhiều từ (／) và mục ngữ pháp (～) chưa có câu Tatoeba. Furigana của Tatoeba không có chuyên gia duyệt.
- Nghĩa tiếng Việt, hội thoại, giải thích ngữ pháp, việc chọn chữ Hán: do người soạn tự viết, chưa có nguồn.
- Hán Việt của 着 lấy từ Wiktionary, nên đối chiếu thêm từ điển Hán Việt giấy.
- Đề thử JLPT chỉ là đề tự sinh (từ vựng/chữ Hán), không phải đề chính thức. Chưa có chặng N3 trở lên.
- Chưa có người Nhật kiểm tra câu ví dụ.
- 104 từ còn thẻ chữ: xem danh sách ở mục "Việc còn lại" bên dưới.

## Quy trình sau mỗi thay đổi (theo `CLAUDE.md`)
```
python3 -I tools/check_vocab_coverage.py     # phải thoát 0
python3 -I tools/build.py                    # sinh lại trang và sw.js
```
Rồi mở thử các trang: không lỗi JS, không tràn ngang, không hỏng link. Khi báo cáo, ghi rõ **đã so cái gì với nguồn nào** và cái gì **chưa so**.

## Công cụ
- `tools/verify_dict.py DIR [kanji|words|all]`: DIR chứa `kanjidic2.xml`, `JMdict_e` (edrdg.org).
- `tools/tatoeba_match.py DIR OUT.json [--missing tatoeba_ex.json]` rồi `tools/tatoeba_furi.py DIR`: DIR chứa các tệp từ `downloads.tatoeba.org/exports/per_language/` (`jpn_sentences_detailed`, `jpn-eng_links`, `eng_sentences`, `jpn_transcriptions`). Không lưu dữ liệu Tatoeba nguyên bản vào repo.

## Việc còn lại: 104 thẻ chữ chưa có ảnh (làm trên Mac)
Danh sách lấy từ `tools/minna_vocab.py` (những từ có `vocab_id` chưa nằm trong `IMAGES`; build in dòng "CHƯA CÓ ẢNH"). Ảnh phải lấy từ Wikimedia Commons, đúng nghĩa từ, ghi tác giả và giấy phép; không dùng ảnh nếu không chắc đúng.
Wikimedia trả 429 cho IP cloud, nên chạy trên Mac (Remote Control). Cột "Query" là từ khoá tìm hiện có trong `VOCAB`, có thể cần đổi.

Cách làm: mở `tools/fetch_images.py` và `tools/candidates.json`, tìm ứng viên cho từng từ, chọn ảnh, chạy `python3 -I tools/fetch_images.py`, rồi `check_vocab_coverage.py` và `build.py`. Từ nào không có ảnh đúng (từ trừu tượng, từ chức năng) thì để thẻ chữ.

| Bài Minna | Kana | Kanji | Nghĩa | Query | Id thẻ |
|---|---|---|---|---|---|
| 11 | はがき |  | bưu thiếp | postcard Japan | `v-hagaki` |
| 14 | ちず | 地図 | bản đồ | paper map | `v-chizu` |
| 15 | カタログ |  | ca-ta-lô | product catalog | `v-katarogu` |
| 15 | ちゅうしゃじょう | 駐車場 | bãi đỗ xe | parking lot Japan | `v-chuushajou` |
| 17 | ほけんしょう | 保険証 | thẻ bảo hiểm y tế | Japanese health insurance card | `v-hokenshou` |
| 17 | レポート |  | báo cáo, bài tiểu luận | report paper stapled documents | `v-repooto` |
| 18 | にっき | 日記 | nhật ký | diary notebook pen | `v-nikki` |
| 20 | ビザ |  | visa | visa stamp passport page | `v-biza` |
| 20 | サラリーマン |  | nhân viên văn phòng | salaryman Tokyo commuters | `v-sarariiman` |
| 21 | しゅしょう | 首相 | thủ tướng | Prime Minister of Japan official | `v-shushou` |
| 22 | コート |  | áo khoác | winter coat | `v-kooto` |
| 22 | スーツ |  | bộ com-lê | business suit | `v-suutsu` |
| 22 | おしいれ | 押し入れ | tủ âm tường | oshiire closet Japanese room | `v-oshiire` |
| 23 | しんごう | 信号 | đèn giao thông | traffic light crosswalk Japan | `v-shingou` |
| 24 | ホームステイ |  | ở nhà dân (homestay) | homestay host family dinner | `v-hoomusutei` |
| 24 | おじいさん |  | ông | elderly Japanese grandfather | `v-ojiisan` |
| 24 | おばあさん |  | bà | elderly Japanese grandmother | `v-obaasan` |
| 26 | ごみ |  | rác | Japanese garbage collection point | `v-gomi` |
| 26 | ちこく | 遅刻 | việc đi muộn | late for work running Tokyo | `v-chikoku` |
| 28 | ドラマ |  | phim truyền hình | TV drama filming | `v-dorama` |
| 28 | きゅうりょう | 給料 | lương | salary envelope yen bills | `v-kyuuryou` |
| 28 | ばんぐみ | 番組 | chương trình TV | television program studio | `v-bangumi` |
| 29 | コップ |  | cốc | drinking glass cup | `v-koppu` |
| 29 | わすれもの | 忘れ物 | đồ bỏ quên | lost and found items station | `v-wasuremono` |
| 30 | ポスター |  | áp phích | poster on wall | `v-posutaa` |
| 30 | かべ | 壁 | bức tường | white wall room | `v-kabe` |
| 31 | だいがくいん | 大学院 | cao học | graduate school university | `v-daigakuin` |
| 31 | むら | 村 | làng | Japanese village countryside | `v-mura` |
| 32 | インフルエンザ |  | bệnh cúm | influenza flu patient | `v-infuruenza` |
| 32 | おうしざ | 牡牛座 | cung Kim Ngưu | Taurus zodiac constellation | `v-oushiza` |
| 33 | けいさつ | 警察 | cảnh sát | Japanese police officer | `v-keisatsu` |
| 33 | いりぐち | 入口 | lối vào | entrance sign Japan | `v-iriguchi` |
| 34 | たまねぎ |  | hành tây | onion | `v-tamanegi` |
| 35 | おくじょう | 屋上 | sân thượng | rooftop terrace city | `v-okujou` |
| 35 | ハイキング |  | đi bộ đường dài | hiking trail mountain | `v-haikingu` |
| 36 | ショパン |  | Chopin | Frederic Chopin portrait | `v-shopan` |
| 37 | どろぼう | 泥棒 | kẻ trộm | thief burglar | `v-dorobou` |
| 37 | せかいいさん | 世界遺産 | di sản thế giới | UNESCO World Heritage site Japan | `v-sekaiisan` |
| 38 | はんこ |  | con dấu | hanko seal stamp | `v-hanko` |
| 39 | おみあい | お見合い | buổi xem mắt | omiai arranged meeting kimono | `v-omiai` |
| 39 | かいじょう | 会場 | hội trường | event hall venue | `v-kaijou` |
| 39 | おとな | 大人 | người lớn | adults crowd walking | `v-otona` |
| 39 | あせ | 汗 | mồ hôi | sweat forehead | `v-ase` |
| 40 | てんきよほう | 天気予報 | dự báo thời tiết | weather forecast TV map Japan | `v-tenkiyohou` |
| 40 | ぼうねんかい | 忘年会 | tiệc tất niên | bonenkai year-end party izakaya | `v-bounenkai` |
| 40 | コンテスト |  | cuộc thi | speech contest stage | `v-kontesuto` |
| 40 | ばくだん | 爆弾 | quả bom | old bomb museum | `v-bakudan` |
| 40 | はんにん | 犯人 | thủ phạm | criminal police arrest | `v-hannin` |
| 40 | せんだい | 仙台 | Sendai | Sendai city Japan | `v-sendai` |
| 41 | おひめさま | お姫様 | công chúa | princess illustration Japanese tale | `v-ohimesama` |
| 42 | のしぶくろ | のし袋 | phong bì tiền mừng | noshibukuro money envelope | `v-noshibukuro` |
| 42 | そろばん |  | bàn tính | soroban abacus | `v-soroban` |
| 42 | ローン |  | khoản vay | loan bank | `v-roon` |
| 42 | ろんぶん | 論文 | luận văn | thesis academic paper | `v-ronbun` |
| 43 | パンフレット |  | tờ rơi, cuốn giới thiệu | pamphlet brochure | `v-panfuretto` |
| 44 | なみだ | 涙 | nước mắt | tears crying eye | `v-namida` |
| 44 | わしょく | 和食 | món ăn Nhật | washoku Japanese meal | `v-washoku` |
| 44 | ようしょく | 洋食 | món ăn Tây | Western food yoshoku Japan | `v-youshoku` |
| 44 | おかず |  | món ăn kèm | side dishes okazu | `v-okazu` |
| 44 | カット |  | cắt tóc | haircut salon Japan | `v-katto` |
| 44 | ショート |  | tóc ngắn | short hair style | `v-shooto` |
| 45 | りょうしゅうしょ | 領収書 | biên lai | receipt Japan ryoshusho | `v-ryoushuusho` |
| 45 | かかりいん | 係員 | nhân viên phụ trách | staff guide uniform Japan | `v-kakariin` |
| 45 | レバー |  | cần gạt | lever handle | `v-rebaa` |
| 46 | たくはいびん | 宅配便 | dịch vụ giao hàng tận nhà | takuhaibin delivery truck Japan | `v-takuhaibin` |
| 46 | ベル |  | chuông | bell ring | `v-beru` |
| 46 | システム |  | hệ thống | computer system server | `v-shisutemu` |
| 47 | だいとうりょう | 大統領 | tổng thống | president podium flags | `v-daitouryou` |
| 47 | はかせ | 博士 | tiến sĩ | doctor scientist PhD | `v-hakase` |
| 47 | じんこう | 人口 | dân số | crowded Tokyo crossing population | `v-jinkou` |
| 48 | じゅく | 塾 | trường học thêm | juku cram school Japan students | `v-juku` |
| 48 | せいと | 生徒 | học sinh | students classroom Japan | `v-seito` |
| 48 | しゅうじ | 習字 | thư pháp | shodo calligraphy children | `v-shuuji` |
| 48 | スケジュール |  | lịch trình | schedule planner calendar | `v-sukejuuru` |
| 49 | こうえんかい | 講演会 | buổi thuyết trình | lecture hall speaker | `v-kouenkai` |
| 49 | さっか | 作家 | nhà văn | Japanese writer author desk | `v-sakka` |
| 49 | いがくぶ | 医学部 | khoa y | medical school students | `v-igakubu` |
| 50 | ガイド |  | hướng dẫn viên | tour guide Japan flag | `v-gaido` |
| 50 | こうがい | 郊外 | ngoại ô | suburbs Japan houses | `v-kougai` |
| 50 | しょうきん | 賞金 | tiền thưởng giải | prize money check | `v-shoukin` |
| 2 | ラジオ |  | radio | portable radio | `v-rajio` |
| 3 | ネクタイ |  | cà vạt | necktie | `v-nekutai` |
| 7 | ワープロ |  | máy đánh chữ | word processor typewriter Japanese | `v-waapuro` |
| 7 | ヨーロッパ |  | châu Âu | European city Europe | `v-yooroppa` |
| 8 | やま | 山 | núi | mountain landscape Japan | `v-yama` |
| 8 | りょう | 寮 | ký túc xá | student dormitory Japan | `v-ryou` |
| 10 | エーティーエム | ATM | máy rút tiền ATM | ATM cash machine Japan | `v-eetiiemu` |
| 10 | ナンプラー |  | nước mắm Thái (nam pla) | fish sauce bottle nam pla | `v-nanpuraa` |
| 11 | きって | 切手 | con tem | Japanese postage stamps | `v-kitte` |
| 15 | プレイガイド |  | quầy bán vé (nhà hát, hoà nhạc) | ticket agency counter | `v-pureigaido` |
| 16 | フエ |  | Huế (Việt Nam) | Hue imperial city Vietnam | `v-fue` |
| 23 | おゆ | お湯 | nước nóng | hot water kettle steam | `v-oyu` |
| 23 | きかい | 機械 | máy móc | industrial machine | `v-kikai` |
| 23 | つまみ |  | núm vặn | volume knob dial | `v-tsumami` |
| 23 | ほうりゅうじ | 法隆寺 | chùa Horyuji | Horyuji temple Nara | `v-houryuuji` |
| 26 | うんどうかい | 運動会 | hội thao | Japanese school sports day | `v-undoukai` |
| 26 | しんぶんしゃ | 新聞社 | toà soạn báo | newspaper office building | `v-shinbunsha` |
| 27 | ドラえもん |  | Doraemon | Doraemon statue | `v-doraemon` |
| 27 | まんが | 漫画 | truyện tranh | manga books shelf | `v-manga` |
| 28 | たいいくかん | 体育館 | nhà thi đấu | gymnasium school Japan | `v-taiikukan` |
| 29 | あみだな | 網棚 | giá để đồ trên tàu | train overhead luggage rack | `v-amidana` |
| 30 | かびん | 花瓶 | bình hoa | flower vase | `v-kabin` |
| 30 | かがみ | 鏡 | gương | mirror wall | `v-kagami` |
| 30 | ミュージカル |  | nhạc kịch | musical theatre Broadway stage | `v-myuujikaru` |
