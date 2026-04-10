# Báo Cáo Lab 7: Embedding & Vector Store

**Họ tên:** Nguyễn Huy Tú (2A202600170)
**Nhóm:** [Điền tên nhóm]
**Ngày:** 2026-04-10

---

## 1. Warm-up (5 điểm)

### Cosine Similarity (Ex 1.1)

**High cosine similarity nghĩa là gì?**

- Về toán học: Góc giữa 2 vector xấp xỉ bằng 0.  
- Về bản chất: Nó đo lường sự tương đồng về ngữ nghĩa (semantic), bất kể độ dài văn bản ngắn hay dài.

**Ví dụ HIGH similarity:**

- Sentence A: "Python is a programming language."
- Sentence B: "Python is used to build software."
- Tại sao tương đồng: Cả hai đều nói về Python trong bối cảnh lập trình và sử dụng phần mềm.

**Ví dụ LOW similarity:**

- Sentence A: "The cat sleeps on the sofa."
- Sentence B: "Vector databases store embeddings."
- Tại sao khác: Hai câu thuộc hai domain hoàn toàn khác nhau, một câu về đời sống thường ngày và một câu về hệ thống truy hồi dữ liệu.

**Tại sao cosine similarity được ưu tiên hơn Euclidean distance cho text embeddings?**

> Cosine similarity tập trung vào hướng của vector thay vì độ lớn, nên phù hợp hơn với embeddings vì ý nghĩa ngữ nghĩa thường nằm ở hướng. Điều này giúp so sánh ổn định hơn ngay cả khi độ dài hoặc biên độ vector khác nhau.

### Chunking Math (Ex 1.2)

**Document 10,000 ký tự, chunk_size=500, overlap=50. Bao nhiêu chunks?**

> Trình bày phép tính: `(10000 - 50) / (500 - 50) = 9950 / 450 = 22.11`
> Đáp án: `23` chunks

**Nếu overlap tăng lên 100, chunk count thay đổi thế nào? Tại sao muốn overlap nhiều hơn?**

> Khi overlap tăng lên 100 thì số chunks là `(10000 - 100) / (500 - 100) = 9900 / 400 = 25`, tức là tăng từ 23 lên 25 chunks. Overlap lớn hơn giúp giữ ngữ cảnh chạy qua ranh giới chunk, giảm nguy cơ mất thông tin quan trọng nằm ở đầu hoặc cuối đoạn.

---

## 2. Document Selection — Nhóm (10 điểm)

### Domain & Lý Do Chọn

**Domain:** VinUni student and admissions knowledge base

**Tại sao nhóm chọn domain này?**

> Nhóm dùng bộ `vinuni-md` làm knowledge base chung, gồm các tài liệu VinUni về giới thiệu trường, tuyển sinh, học phí, chương trình đào tạo, campus services, tốt nghiệp, và cổng thông tin sinh viên. Domain này phù hợp cho benchmark RAG vì câu hỏi trải trên nhiều nguồn khác nhau, đồng thời metadata theo `site` và `topic` giúp kiểm tra filtered retrieval.

### Data Inventory


| #   | Tên tài liệu                                | Nguồn                    | Số ký tự | Metadata đã gán                                                                      |
| --- | ------------------------------------------- | ------------------------ | -------- | ------------------------------------------------------------------------------------ |
| 1   | vinuni_01_why_vinuni.md                     | vinuni.edu.vn            | 2322     | source_url, site=vinuni, topic=overview, audience=general                            |
| 2   | vinuni_02_academics_dao-tao.md              | vinuni.edu.vn            | 2218     | source_url, site=vinuni, topic=academics, audience=general                           |
| 3   | vinuni_03_admission_tuyen-sinh-faq.md       | admissions.vinuni.edu.vn | 3819     | source_url, site=admissions, topic=admission_faq, audience=prospective_student       |
| 4   | vinuni_04_admission_hoc-phi-hoc-bong.md     | admissions.vinuni.edu.vn | 3901     | source_url, site=admissions, topic=tuition_scholarship, audience=prospective_student |
| 5   | vinuni_05_admission_chuong-trinh-dao-tao.md | admissions.vinuni.edu.vn | 1107     | source_url, site=admissions, topic=programs, audience=prospective_student            |
| 6   | vinuni_06_campus_services.md                | vinuni.edu.vn            | 2609     | source_url, site=vinuni, topic=campus_services, audience=current_student             |
| 7   | vinuni_07_registrar_tot-nghiep.md           | registrar.vinuni.edu.vn  | 2811     | source_url, site=registrar, topic=graduation, audience=current_student               |
| 8   | vinuni_08_student_portal.md                 | vinuni.edu.vn            | 2953     | source_url, site=vinuni, topic=student_portal, audience=current_student              |


### Metadata Schema


| Trường metadata  | Kiểu | Ví dụ giá trị                                 | Tại sao hữu ích cho retrieval?                                              |
| ---------------- | ---- | --------------------------------------------- | --------------------------------------------------------------------------- |
| `source_url`     | str  | `https://admissions.vinuni.edu.vn/...`        | Dùng để đối chiếu đúng nguồn khi chấm benchmark và grounding                |
| `site` / `topic` | str  | `admissions`, `graduation`, `campus_services` | Hỗ trợ metadata filtering cho các query cần giới hạn theo nguồn hoặc chủ đề |


> Ngoài metadata tầng tài liệu, mỗi chunk benchmark còn được gắn `chunk_index`, `total_chunks`, `chunking_strategy=recursive`, `source_file`, `doc_id`, và `language=vi`. Bộ benchmark cá nhân dùng 8 tài liệu với tổng 21.740 ký tự.

---

## 3. Chunking Strategy — Cá nhân chọn, nhóm so sánh (15 điểm)

### Baseline Analysis

Chạy `ChunkingStrategyComparator().compare()` với `chunk_size=1500` trên toàn bộ 8 tài liệu trong thư mục `vinuni-md`:


| Tài liệu                                      | Strategy                         | Chunk Count | Avg Length | Preserves Context?                                                     |
| --------------------------------------------- | -------------------------------- | ----------- | ---------- | ---------------------------------------------------------------------- |
| `vinuni_01_why_vinuni.md`                     | FixedSizeChunker (`fixed_size`)  | 2           | 1236.0     | Trung bình; ít chunk nhưng vẫn cắt giữa section                        |
| `vinuni_01_why_vinuni.md`                     | SentenceChunker (`by_sentences`) | 6           | 385.0      | Có một phần; giữ câu tốt nhưng vẫn gộp heading và list                 |
| `vinuni_01_why_vinuni.md`                     | RecursiveChunker (`recursive`)   | 2           | 1159.5     | Có; tách gần ranh giới section tự nhiên                                |
| `vinuni_02_academics_dao-tao.md`              | FixedSizeChunker (`fixed_size`)  | 2           | 1184.0     | Trung bình; chunk lớn nhưng có cắt giữa mục đào tạo                    |
| `vinuni_02_academics_dao-tao.md`              | SentenceChunker (`by_sentences`) | 5           | 441.2      | Có một phần; bám câu nhưng hơi chia vụn nội dung                       |
| `vinuni_02_academics_dao-tao.md`              | RecursiveChunker (`recursive`)   | 2           | 1107.5     | Có; giữ khối thông tin theo mục tốt hơn                                |
| `vinuni_03_admission_tuyen-sinh-faq.md`       | FixedSizeChunker (`fixed_size`)  | 3           | 1373.0     | Trung bình thấp; dễ cắt giữa cặp hỏi đáp                               |
| `vinuni_03_admission_tuyen-sinh-faq.md`       | SentenceChunker (`by_sentences`) | 2           | 1907.0     | Thấp; FAQ dài và ít dấu câu nên chunk quá lớn                          |
| `vinuni_03_admission_tuyen-sinh-faq.md`       | RecursiveChunker (`recursive`)   | 3           | 1271.3     | Có; giữ từng cụm FAQ tự nhiên hơn                                      |
| `vinuni_04_admission_hoc-phi-hoc-bong.md`     | FixedSizeChunker (`fixed_size`)  | 3           | 1400.3     | Trung bình thấp; chunk lớn nhưng vẫn cắt giữa mục học bổng             |
| `vinuni_04_admission_hoc-phi-hoc-bong.md`     | SentenceChunker (`by_sentences`) | 4           | 972.2      | Trung bình; giữ câu nhưng chunk quá dài vì Markdown FAQ ít dấu kết câu |
| `vinuni_04_admission_hoc-phi-hoc-bong.md`     | RecursiveChunker (`recursive`)   | 3           | 1298.7     | Có; giữ cụm FAQ và danh sách tốt hơn                                   |
| `vinuni_05_admission_chuong-trinh-dao-tao.md` | FixedSizeChunker (`fixed_size`)  | 1           | 1107.0     | Có; tài liệu ngắn nên không bị cắt                                     |
| `vinuni_05_admission_chuong-trinh-dao-tao.md` | SentenceChunker (`by_sentences`) | 3           | 367.3      | Có một phần; vẫn chia nhỏ hơn cần thiết                                |
| `vinuni_05_admission_chuong-trinh-dao-tao.md` | RecursiveChunker (`recursive`)   | 1           | 1106.0     | Có; tài liệu ngắn nên giữ nguyên gần như toàn bộ                       |
| `vinuni_06_campus_services.md`                | FixedSizeChunker (`fixed_size`)  | 2           | 1379.5     | Trung bình; còn cắt giữa các nhóm dịch vụ                              |
| `vinuni_06_campus_services.md`                | SentenceChunker (`by_sentences`) | 3           | 867.3      | Trung bình; giữ câu nhưng trộn nhiều mục dịch vụ                       |
| `vinuni_06_campus_services.md`                | RecursiveChunker (`recursive`)   | 2           | 1303.0     | Có; gom theo cụm dịch vụ hợp lý hơn                                    |
| `vinuni_07_registrar_tot-nghiep.md`           | FixedSizeChunker (`fixed_size`)  | 2           | 1480.5     | Trung bình thấp; cắt ngang phần sau của section tốt nghiệp             |
| `vinuni_07_registrar_tot-nghiep.md`           | SentenceChunker (`by_sentences`) | 2           | 1403.0     | Trung bình; giữ câu nhưng gom gần như cả trang vào 2 chunk             |
| `vinuni_07_registrar_tot-nghiep.md`           | RecursiveChunker (`recursive`)   | 2           | 1404.0     | Có; vẫn bám được ranh giới nội dung tốt hơn fixed size                 |
| `vinuni_08_student_portal.md`                 | FixedSizeChunker (`fixed_size`)  | 3           | 1084.3     | Trung bình thấp; cắt ngang các bước thao tác                           |
| `vinuni_08_student_portal.md`                 | SentenceChunker (`by_sentences`) | 1           | 2951.0     | Thấp; gần như không chunk được tài liệu                                |
| `vinuni_08_student_portal.md`                 | RecursiveChunker (`recursive`)   | 3           | 982.7      | Có; giữ được các cụm hướng dẫn theo bước                               |


> Tổng hợp trên toàn corpus `vinuni-md`: `FixedSizeChunker` tạo `18` chunks với trung bình `1291.1` ký tự/chunk, `SentenceChunker` tạo `26` chunks với trung bình `833.8` ký tự/chunk, còn `RecursiveChunker` tạo `18` chunks với trung bình `1206.2` ký tự/chunk.
>
> Với `chunk_size=1500`, số chunk giảm mạnh ở cả `fixed_size` và `recursive`. Tuy vậy, `FixedSizeChunker` vẫn có xu hướng cắt giữa câu hoặc giữa section khi chạm ngưỡng ký tự, còn `SentenceChunker` không đổi vì chỉ phụ thuộc số câu và tiếp tục bị kém phù hợp với dữ liệu Markdown/FAQ. `RecursiveChunker` vẫn giữ ngữ cảnh tốt nhất vì chia tại các ranh giới tự nhiên như heading, đoạn và danh sách trước khi fallback sang cắt cứng.

### Strategy Của Tôi

**Loại:** RecursiveChunker

**Mô tả cách hoạt động:**

> Tôi dùng `RecursiveChunker(chunk_size=1500)` làm strategy cá nhân duy nhất. Chunker này ưu tiên tách theo separator lớn như đoạn và dòng, sau đó mới giảm dần xuống câu, khoảng trắng, và fallback cắt cứng nếu cần. Với dữ liệu Markdown/FAQ như VinUni, cách làm này giữ ngữ cảnh tốt hơn các lát cắt cố định thuần túy.

**Tại sao tôi chọn strategy này cho domain nhóm?**

> Tài liệu `vinuni-md` có cấu trúc Markdown rõ ràng: title, source, heading, paragraph, FAQ entries. `RecursiveChunker` khai thác được cấu trúc này để giữ tính coherent của chunk, giảm nguy cơ tách vỡ các cặp hỏi-đáp hay các danh sách điều kiện tuyển sinh.

**Số liệu thực tế từ benchmark cá nhân:**

> Với `chunk_size=1500`, bộ dữ liệu 8 tài liệu được chia thành `18` chunks, trung bình khoảng `1207.8` ký tự/chunk. Pipeline benchmark cá nhân dùng `text-embedding-3-small`, `gpt-4o-mini`, `top_k=3`, và collection `vinuni_recursive_personal`.

### So Sánh Với Thành Viên Khác


| Thành viên | Strategy                      | Retrieval Score (/10) | Điểm mạnh                                                                                              | Điểm yếu                                                                                                             |
| ---------- | ----------------------------- | --------------------- | ------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| Tôi        | RecursiveChunker              | 8 /10                 | Giữ nguyên cụm FAQ/section dài; ít chunk hơn; benchmark cá nhân có 5/5 expected-source hit trong top-3 | Câu 1 trả lời thiếu thông tin so với ground truth do retrieve chưa đầy đủ các chunk                                  |
| Trung      | SentenceChunker               | 9/10                  | Lấy top k = 5, chunk theo 3 sentence nên bao phủ được context, trả lời đẩy đủ câu 1.                   | Có thể kém hiệu quả đi nếu knowledge base lớn hơn nhiều so với bây giờ do không giữ được ngữ nghĩa, cấu trúc đề mục. |
| Vương      | StructureAwareMarkdownChunker | 6/10                  | Chia chunk theo header nên giữ được cấu trúc tốt                                                       | Để chunk size = 200 bé, top k = 5 nên retrieve và nhận câu trả lời chưa tốt                                          |
| Anh        | StructureAwareMarkdownChunker | 6/10                  | Chia chunk theo header nên giữ được cấu trúc tốt                                                       | Để chunk size = 150 bé, top k = 5 nên retrieve và nhận câu trả lời chưa tốt                                          |


**Strategy nào tốt nhất cho domain này? Tại sao?**

> Với domain VinUni dạng Markdown/FAQ, `RecursiveChunker` là strategy phù hợp nhất và cũng là lựa chọn hợp lý nhất để kết luận trong báo cáo này. Lý do là dữ liệu có heading, đoạn mô tả, danh sách, và nhiều cặp hỏi-đáp; `RecursiveChunker` tách theo ranh giới tự nhiên trước khi fallback sang cắt cứng nên giữ được trọn ý tốt hơn `FixedSizeChunker` và ổn định hơn `SentenceChunker` trên các tài liệu FAQ ít dấu câu. Kết quả thực tế trong báo cáo cũng ủng hộ lựa chọn này: baseline cho thấy `recursive` nhất quán hơn về context preservation trên toàn bộ 8 tài liệu, còn benchmark cá nhân vẫn đạt `5/5` expected-source hit trong top-3. Mặc dù `SentenceChunker` của một thành viên có retrieval score cao hơn trong lần chạy nhóm, kết quả đó còn chịu ảnh hưởng bởi cấu hình `top_k=5` và cách gom câu, nên hợp lý hơn khi xem đó là lợi thế của setup benchmark cụ thể chứ không phải strategy tốt nhất cho chính domain dữ liệu.

---

## 4. My Approach — Cá nhân (10 điểm)

Giải thích cách tiếp cận của bạn khi implement các phần chính trong package `src`.

### Chunking Functions

`**SentenceChunker.chunk`** — approach:

> Tôi dùng regex `(?<=[.!?])(?:\s+|\n+)` để tách ở ranh giới câu sau dấu chấm, chấm than, hoặc chấm hỏi. Sau khi split, tôi `strip()` từng câu, bỏ phần rỗng, rồi gom lại theo `max_sentences_per_chunk`. Cách này xử lý tốt input rỗng và tránh sinh chunk chỉ chứa khoảng trắng.

`**RecursiveChunker.chunk` / `_split`** — approach:

> `RecursiveChunker` thử các separator theo thứ tự ưu tiên: đoạn, dòng, câu, khoảng trắng, rồi fallback cắt cứng. Base case là khi text đã nhỏ hơn hoặc bằng `chunk_size`, hoặc khi không còn separator nào để thử. Nếu một mảnh sau khi split vẫn quá dài, hàm sẽ gọi đệ quy với danh sách separator còn lại để tiếp tục chia nhỏ.

### EmbeddingStore

`**add_documents` + `search`** — approach:

> Mỗi `Document` được chuẩn hóa thành một record gồm `id`, `content`, `metadata`, và `embedding`, trong đó `metadata` luôn được bổ sung `doc_id` để phục vụ delete và filter. Tôi lưu record trong in-memory list và đồng bộ sang ChromaDB nếu backend đó khả dụng. Khi search, query được embed một lần rồi so điểm bằng dot product với từng embedding đã lưu, sau đó sort giảm dần theo score.

`**search_with_filter` + `delete_document`** — approach:

> Với `search_with_filter`, tôi filter record trước dựa trên tất cả cặp key/value trong `metadata_filter`, sau đó mới chạy similarity search trên tập con này. `delete_document` xóa toàn bộ record có `metadata["doc_id"]` khớp với document cần xóa và trả về `True` nếu thực sự có dữ liệu bị xóa. Nếu ChromaDB đang dùng, thao tác xóa cũng được đồng bộ theo danh sách `id` nội bộ.

### KnowledgeBaseAgent

`**answer`** — approach:

> `KnowledgeBaseAgent.answer()` lấy top-k chunks liên quan từ `EmbeddingStore`, rồi dựng prompt gồm instruction ngắn, câu hỏi, và phần context đã đánh số. Tôi inject trực tiếp nội dung các chunk vào block `Context` để LLM có grounding rõ ràng trước khi trả lời. Nếu retrieval không trả gì, prompt vẫn được tạo với câu báo thiếu context để giữ giao diện gọi LLM ổn định.

### Test Results

```
============================= test session starts =============================
platform win32 -- Python 3.12.6, pytest-9.0.3, pluggy-1.6.0
collected 42 items

tests/test_solution.py ..........................................       [100%]

============================= 42 passed in 0.07s ==============================
```

**Số tests pass:** 42 / 42

---

## 5. Similarity Predictions — Cá nhân (5 điểm)


| Pair | Sentence A                                     | Sentence B                                            | Dự đoán | Actual Score | Đúng? |
| ---- | ---------------------------------------------- | ----------------------------------------------------- | ------- | ------------ | ----- |
| 1    | Python is a programming language.              | Python is used to build software.                     | high    | -0.0774      | Không |
| 2    | Machine learning learns from data.             | Neural networks are a kind of machine learning model. | high    | 0.0755       | Có    |
| 3    | The cat sleeps on the sofa.                    | Vector databases store embeddings.                    | low     | 0.0282       | Không |
| 4    | I reset my password from the login page.       | Billing errors can be fixed by contacting support.    | low     | -0.2231      | Có    |
| 5    | Chunking splits documents into smaller pieces. | Sentence chunking preserves sentence boundaries.      | high    | 0.0295       | Có    |


**Kết quả nào bất ngờ nhất? Điều này nói gì về cách embeddings biểu diễn nghĩa?**

> Kết quả bất ngờ nhất là pair 1 có nội dung khá gần nhau nhưng score lại âm, trong khi pair 3 khác nghĩa rõ ràng mà vẫn hơi dương. Điều này cho thấy backend mock embedding trong lab là deterministic fallback để test pipeline chứ không thực sự mã hóa ngữ nghĩa mạnh như model embedding thật. Vì vậy, khi phân tích retrieval quality cần tách bạch giữa logic hệ thống và chất lượng semantic của embedding backend.

---

## 6. Results — Cá nhân (10 điểm)

### Benchmark Queries & Gold Answers (nhóm thống nhất)


| #   | Query                                                                                                          | Gold Answer                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| --- | -------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Điều kiện tiếng Anh, GPA khuyến nghị và 3 kỳ tuyển sinh đại học của VinUni là gì?                              | Ứng viên bậc đại học cần tốt nghiệp THPT hoặc tương đương; tiếng Anh theo một trong các chuẩn sau: IELTS từ 6.5, không kỹ năng nào dưới 6.0; hoặc TOEFL iBT tối thiểu 79; hoặc PTE Academic tối thiểu 58; hoặc CAE tối thiểu 176. GPA được khuyến nghị từ 8.0 trở lên. Ba kỳ tuyển sinh gồm: kỳ sớm 15/10–15/01, kỳ thường 15/02–15/05, và kỳ cuối 15/06–15/08.                                                                                                                  |
| 2   | Học phí niêm yết mỗi năm của Điều dưỡng và các ngành khác là bao nhiêu? Sau hỗ trợ 35% còn khoảng bao nhiêu?   | Học phí niêm yết là khoảng 349.650.000 VND/năm cho ngành Điều dưỡng và khoảng 815.850.000 VND/năm cho các ngành khác. Sau khi áp dụng Hỗ trợ Phát triển Giáo dục 35%, mức còn lại khoảng 227 triệu VND/năm cho Điều dưỡng và khoảng 530 triệu VND/năm cho các chương trình khác.                                                                                                                                                                                                 |
| 3   | VinUni cho phép những hình thức học liên ngành/sinh viên có thể học như thế nào, và có thể học rút ngắn không? | VinUni cho phép sinh viên học theo các hình thức: ngành đơn, ngành kép trong cùng một Viện, ngành chính – ngành phụ (minor có thể liên viện), bằng kép/song bằng trong cùng một Viện hoặc giữa hai Viện, và bằng tích hợp tại trường đối tác. Do đào tạo theo hệ thống tín chỉ, sinh viên có thể chủ động tích lũy tín chỉ để rút ngắn từ 4 năm xuống còn 3.5 năm.                                                                                                               |
| 4   | Điều kiện tốt nghiệp cử nhân tại VinUni là gì? GPA tối thiểu bao nhiêu?                                        | Để được công nhận tốt nghiệp và cấp bằng cử nhân, sinh viên cần hoàn thành số tín chỉ tối thiểu trong thời gian đào tạo quy định; hoàn thành yêu cầu về Giáo dục Đại cương/VinCore và năng lực tiếng Anh; hoàn tất toàn bộ môn bắt buộc của ngành; xử lý hết điểm I – Chưa hoàn thành ở các môn bắt buộc; đạt GPA tích lũy tối thiểu 2.00/4.00; không vi phạm pháp luật hoặc có án tích hình sự đến thời điểm xét tốt nghiệp; đồng thời đáp ứng các yêu cầu khác của nhà trường. |
| 5   | Sinh viên năm nhất có bắt buộc ở ký túc xá không? Dịch vụ y tế và tham vấn tâm lý nằm ở đâu, hotline nào?      | Tại VinUni, tất cả sinh viên năm nhất đều phải sống trong ký túc xá. Dịch vụ Y tế ở phòng I119, tầng 1 nhà I, hotline (+84) 866 200 019. Dịch vụ Tham vấn tâm lý ở phòng I118, tầng 1 tòa nhà I, hotline (+84) 868 900 016.                                                                                                                                                                                                                                                      |


> Bộ benchmark cá nhân dùng đúng 5 query đã chốt trong `vinuni-md/benchmark_queries.json`.

### Kết Quả Của Tôi


| #   | Query                                                   | Top-1 Retrieved Chunk (tóm tắt)                                                                                      | neg_distance | Relevant? | Agent Answer (tóm tắt)                                                                                                                     |
| --- | ------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ------------ | --------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Điều kiện tiếng Anh, GPA khuyến nghị và 3 kỳ tuyển sinh | FAQ tuyển sinh: điều kiện ứng tuyển, IELTS/TOEFL/PTE/CAE, GPA 8.0+, 3 kỳ tuyển sinh                                  | -0.5779      | Có        | Trả lời đúng IELTS 6.5+, GPA 8.0+, và có 3 kỳ tuyển sinh; câu trả lời còn tóm lược, chưa bung hết các chuẩn tương đương và mốc ngày cụ thể |
| 2   | Học phí Điều dưỡng và các ngành khác sau hỗ trợ 35%     | FAQ học phí: 349.650.000 VND cho Điều dưỡng, 815.850.000 VND cho ngành khác, còn 227M và 530M sau hỗ trợ             | -0.8437      | Có        | Trả lời đúng số học phí niêm yết và học phí sau hỗ trợ 35%                                                                                 |
| 3   | Các hình thức học liên ngành và khả năng học rút ngắn   | FAQ chương trình: ngành đơn, ngành kép, major-minor, song bằng, bằng tích hợp; có thể rút từ 4 năm xuống 3.5 năm     | -0.6773      | Có        | Trả lời đúng các hình thức học và khả năng rút ngắn thời gian học                                                                          |
| 4   | Điều kiện tốt nghiệp cử nhân và GPA tối thiểu           | Registrar: điều kiện xét tốt nghiệp, xử lý điểm I, hoàn thành VinCore/tiếng Anh, GPA tối thiểu 2.00/4.00             | -0.6859      | Có        | Trả lời đúng các điều kiện chính và GPA tối thiểu 2.00/4.00                                                                                |
| 5   | Ở ký túc xá năm nhất, địa điểm và hotline y tế/tâm lý   | Campus services: năm nhất ở KTX; y tế phòng I119 hotline 866 200 019; tham vấn tâm lý phòng I118 hotline 868 900 016 | -0.8731      | Có        | Trả lời đúng yêu cầu ở KTX và đầy đủ vị trí, hotline của hai dịch vụ                                                                       |


**Bao nhiêu queries trả về chunk relevant trong top-3?** `5/5` queries có `expected source` xuất hiện trong top-3.

> Ngoài benchmark thường, file JSON còn ghi nhận 5 ví dụ `search_with_filter`. Cả 5/5 truy vấn có metadata filter theo `site` hoặc `topic` đều trả đúng nhóm tài liệu mục tiêu ở top-1, cho thấy schema metadata hiện tại hỗ trợ filtered retrieval tốt.

---

## 7. What I Learned (5 điểm — Demo)

**Điều hay nhất tôi học được từ thành viên khác trong nhóm:**

> Điều tôi học được rõ nhất từ các thành viên khác là retrieval quality không phụ thuộc duy nhất vào loại chunker, mà còn phụ thuộc mạnh vào cách cấu hình toàn pipeline. Trong so sánh nhóm, `SentenceChunker` có thể cho kết quả trả lời rất tốt khi đi kèm `top_k=5` và cách gom câu hợp lý, dù baseline context preservation không tốt bằng `RecursiveChunker`. Từ đó tôi rút ra rằng khi đánh giá RAG, cần nhìn cả strategy chia chunk, kích thước chunk, overlap, `top_k`, và cách prompt thay vì kết luận từ một biến số duy nhất.

**Điều hay nhất tôi học được từ nhóm khác (qua demo):**

> Qua demo, điều tôi thấy hữu ích nhất là cách các nhóm khác nhìn bài toán theo hướng đo lường thực nghiệm thay vì chỉ mô tả cài đặt. Có nhóm nhấn mạnh việc đối chiếu query, nguồn chunk retrieved, và chất lượng answer cuối cùng để xem hệ thống sai ở bước nào. Cách nhìn này giúp tôi hiểu rằng một hệ RAG tốt không chỉ trả về chunk có vẻ đúng, mà còn phải grounding được answer đầy đủ và nhất quán với gold answer.

**Nếu làm lại, tôi sẽ thay đổi gì trong data strategy?**

> Nếu làm lại, tôi sẽ điều chỉnh data strategy theo ba hướng. Thứ nhất, tôi sẽ làm metadata chi tiết hơn ở mức section/chunk, ví dụ thêm `section_title`, `faq_question`, hoặc `entity` để filter và rerank tốt hơn. Thứ hai, tôi sẽ chạy benchmark theo nhiều cấu hình `chunk_size` và `top_k` thay vì chốt sớm một setup, vì cả câu 1 cho thấy retrieve đúng nguồn nhưng answer vẫn còn thiếu ý. Thứ ba, tôi muốn thử thêm hướng chunk theo section/heading cho các trang FAQ dài, rồi so sánh trực tiếp với `RecursiveChunker` để xem khi nào structure-aware chunking thực sự có lợi cho domain VinUni.

---

## Tự Đánh Giá


| Tiêu chí                    | Loại    | Điểm tự đánh giá |
| --------------------------- | ------- | ---------------- |
| Warm-up                     | Cá nhân | 5 / 5            |
| Document selection          | Nhóm    | 10 / 10          |
| Chunking strategy           | Nhóm    | 15 / 15          |
| My approach                 | Cá nhân | 10 / 10          |
| Similarity predictions      | Cá nhân | 5 / 5            |
| Results                     | Cá nhân | 10 / 10          |
| Core implementation (tests) | Cá nhân | 30 / 30          |
| Demo                        | Nhóm    | 5 / 5            |
| **Tổng**                    |         | 100 / 100        |


