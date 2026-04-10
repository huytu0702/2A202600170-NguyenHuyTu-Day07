# Báo Cáo Lab 7: Embedding & Vector Store

**Họ tên:** [Điền họ tên]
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
> Trình bày phép tính: `ceil((10000 - 50) / (500 - 50)) = ceil(9950 / 450) = ceil(22.11)`
> Đáp án: `23` chunks

**Nếu overlap tăng lên 100, chunk count thay đổi thế nào? Tại sao muốn overlap nhiều hơn?**
> Khi overlap tăng lên 100 thì số chunks là `ceil((10000 - 100) / (500 - 100)) = ceil(9900 / 400) = 25`, tức là tăng từ 23 lên 25 chunks. Overlap lớn hơn giúp giữ ngữ cảnh chạy qua ranh giới chunk, giảm nguy cơ mất thông tin quan trọng nằm ở đầu hoặc cuối đoạn.

---

## 2. Document Selection — Nhóm (10 điểm)

### Domain & Lý Do Chọn

**Domain:** VinUni student and admissions knowledge base

**Tại sao nhóm chọn domain này?**
> Nhóm dùng bộ `vinuni-md` làm knowledge base chung, gồm các tài liệu VinUni về giới thiệu trường, tuyển sinh, học phí, chương trình đào tạo, campus services, tốt nghiệp, và cổng thông tin sinh viên. Domain này phù hợp cho benchmark RAG vì câu hỏi trải trên nhiều nguồn khác nhau, đồng thời metadata theo `site` và `topic` giúp kiểm tra filtered retrieval.

### Data Inventory

| # | Tên tài liệu | Nguồn | Số ký tự | Metadata đã gán |
|---|--------------|-------|----------|-----------------|
| 1 | vinuni_01_why_vinuni.md | vinuni.edu.vn | 2324 | source_url, site=vinuni, topic=overview, audience=general |
| 2 | vinuni_02_academics_dao-tao.md | vinuni.edu.vn | 2914 | source_url, site=vinuni, topic=academics, audience=general |
| 3 | vinuni_03_admission_tuyen-sinh-faq.md | admissions.vinuni.edu.vn | 4800 | source_url, site=admissions, topic=admission_faq, audience=prospective_student |
| 4 | vinuni_04_admission_hoc-phi-hoc-bong.md | admissions.vinuni.edu.vn | 4928 | source_url, site=admissions, topic=tuition_scholarship, audience=prospective_student |
| 5 | vinuni_05_admission_chuong-trinh-dao-tao.md | admissions.vinuni.edu.vn | 1380 | source_url, site=admissions, topic=programs, audience=prospective_student |

### Metadata Schema

| Trường metadata | Kiểu | Ví dụ giá trị | Tại sao hữu ích cho retrieval? |
|----------------|------|---------------|-------------------------------|
| `source_url` | str | `https://admissions.vinuni.edu.vn/...` | Dùng để đối chiếu đúng nguồn khi chấm benchmark và grounding |
| `site` / `topic` | str | `admissions`, `graduation`, `campus_services` | Hỗ trợ metadata filtering cho các query cần giới hạn theo nguồn hoặc chủ đề |

> Ngoài metadata tầng tài liệu, mỗi chunk benchmark còn được gắn `chunk_index`, `total_chunks`, `chunking_strategy=recursive`, `source_file`, và `doc_id`.

---

## 3. Chunking Strategy — Cá nhân chọn, nhóm so sánh (15 điểm)

### Baseline Analysis

Chạy `ChunkingStrategyComparator().compare()` trên 2-3 tài liệu:

| Tài liệu | Strategy | Chunk Count | Avg Length | Preserves Context? |
|-----------|----------|-------------|------------|-------------------|
| | FixedSizeChunker (`fixed_size`) | | | |
| | SentenceChunker (`by_sentences`) | | | |
| | RecursiveChunker (`recursive`) | | | |

> Chờ chạy baseline trên bộ tài liệu thật của nhóm.

### Strategy Của Tôi

**Loại:** RecursiveChunker

**Mô tả cách hoạt động:**
> Tôi dùng `RecursiveChunker(chunk_size=1500)` làm strategy cá nhân duy nhất. Chunker này ưu tiên tách theo separator lớn như đoạn và dòng, sau đó mới giảm dần xuống câu, khoảng trắng, và fallback cắt cứng nếu cần. Với dữ liệu Markdown/FAQ như VinUni, cách làm này giữ ngữ cảnh tốt hơn các lát cắt cố định thuần túy.

**Tại sao tôi chọn strategy này cho domain nhóm?**
> Tài liệu `vinuni-md` có cấu trúc Markdown rõ ràng: title, source, heading, paragraph, FAQ entries. `RecursiveChunker` khai thác được cấu trúc này để giữ tính coherent của chunk, giảm nguy cơ tách vỡ các cặp hỏi-đáp hay các danh sách điều kiện tuyển sinh.

**Code snippet (nếu custom):**
```python
# Không dùng custom strategy.
# Benchmark cá nhân dùng RecursiveChunker + ChromaDB + text-embedding-3-small + gpt-4o-mini.
```

### So Sánh: Strategy của tôi vs Baseline

| Tài liệu | Strategy | Chunk Count | Avg Length | Retrieval Quality? |
|-----------|----------|-------------|------------|--------------------|
| | best baseline | | | |
| | **của tôi** | | | |

> Chờ benchmark trên bộ tài liệu nhóm.

### So Sánh Với Thành Viên Khác

| Thành viên | Strategy | Retrieval Score (/10) | Điểm mạnh | Điểm yếu |
|-----------|----------|----------------------|-----------|----------|
| Tôi | | | | |
| [Tên] | | | | |
| [Tên] | | | | |

**Strategy nào tốt nhất cho domain này? Tại sao?**
> Chờ so sánh kết quả thật giữa các thành viên trong nhóm.

---

## 4. My Approach — Cá nhân (10 điểm)

Giải thích cách tiếp cận của bạn khi implement các phần chính trong package `src`.

### Chunking Functions

**`SentenceChunker.chunk`** — approach:
> Tôi dùng regex `(?<=[.!?])(?:\s+|\n+)` để tách ở ranh giới câu sau dấu chấm, chấm than, hoặc chấm hỏi. Sau khi split, tôi `strip()` từng câu, bỏ phần rỗng, rồi gom lại theo `max_sentences_per_chunk`. Cách này xử lý tốt input rỗng và tránh sinh chunk chỉ chứa khoảng trắng.

**`RecursiveChunker.chunk` / `_split`** — approach:
> `RecursiveChunker` thử các separator theo thứ tự ưu tiên: đoạn, dòng, câu, khoảng trắng, rồi fallback cắt cứng. Base case là khi text đã nhỏ hơn hoặc bằng `chunk_size`, hoặc khi không còn separator nào để thử. Nếu một mảnh sau khi split vẫn quá dài, hàm sẽ gọi đệ quy với danh sách separator còn lại để tiếp tục chia nhỏ.

### EmbeddingStore

**`add_documents` + `search`** — approach:
> Mỗi `Document` được chuẩn hóa thành một record gồm `id`, `content`, `metadata`, và `embedding`, trong đó `metadata` luôn được bổ sung `doc_id` để phục vụ delete và filter. Tôi lưu record trong in-memory list và đồng bộ sang ChromaDB nếu backend đó khả dụng. Khi search, query được embed một lần rồi so điểm bằng dot product với từng embedding đã lưu, sau đó sort giảm dần theo score.

**`search_with_filter` + `delete_document`** — approach:
> Với `search_with_filter`, tôi filter record trước dựa trên tất cả cặp key/value trong `metadata_filter`, sau đó mới chạy similarity search trên tập con này. `delete_document` xóa toàn bộ record có `metadata["doc_id"]` khớp với document cần xóa và trả về `True` nếu thực sự có dữ liệu bị xóa. Nếu ChromaDB đang dùng, thao tác xóa cũng được đồng bộ theo danh sách `id` nội bộ.

### KnowledgeBaseAgent

**`answer`** — approach:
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

| Pair | Sentence A | Sentence B | Dự đoán | Actual Score | Đúng? |
|------|-----------|-----------|---------|--------------|-------|
| 1 | Python is a programming language. | Python is used to build software. | high | -0.0774 | Không |
| 2 | Machine learning learns from data. | Neural networks are a kind of machine learning model. | high | 0.0755 | Có |
| 3 | The cat sleeps on the sofa. | Vector databases store embeddings. | low | 0.0282 | Không |
| 4 | I reset my password from the login page. | Billing errors can be fixed by contacting support. | low | -0.2231 | Có |
| 5 | Chunking splits documents into smaller pieces. | Sentence chunking preserves sentence boundaries. | high | 0.0295 | Có |

**Kết quả nào bất ngờ nhất? Điều này nói gì về cách embeddings biểu diễn nghĩa?**
> Kết quả bất ngờ nhất là pair 1 có nội dung khá gần nhau nhưng score lại âm, trong khi pair 3 khác nghĩa rõ ràng mà vẫn hơi dương. Điều này cho thấy backend mock embedding trong lab là deterministic fallback để test pipeline chứ không thực sự mã hóa ngữ nghĩa mạnh như model embedding thật. Vì vậy, khi phân tích retrieval quality cần tách bạch giữa logic hệ thống và chất lượng semantic của embedding backend.

---

## 6. Results — Cá nhân (10 điểm)

Chạy 5 benchmark queries của nhóm trên implementation cá nhân của bạn trong package `src`. **5 queries phải trùng với các thành viên cùng nhóm.**

### Benchmark Queries & Gold Answers (nhóm thống nhất)

| # | Query | Gold Answer |
|---|-------|-------------|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |

> Bộ benchmark cá nhân dùng đúng 5 query đã chốt trong `vinuni-md/benchmark_queries.json`.

### Kết Quả Của Tôi

| # | Query | Top-1 Retrieved Chunk (tóm tắt) | Score | Relevant? | Agent Answer (tóm tắt) |
|---|-------|--------------------------------|-------|-----------|------------------------|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

**Bao nhiêu queries trả về chunk relevant trong top-3?** Chờ chạy benchmark với bộ queries chung của nhóm.

---

## 7. What I Learned (5 điểm — Demo)

**Điều hay nhất tôi học được từ thành viên khác trong nhóm:**
> Chờ hoạt động nhóm và demo.

**Điều hay nhất tôi học được từ nhóm khác (qua demo):**
> Chờ hoạt động demo liên nhóm.

**Nếu làm lại, tôi sẽ thay đổi gì trong data strategy?**
> Sau khi chạy xong benchmark nhóm, tôi muốn đánh giá lại metadata schema và cân nhắc chunking theo section hoặc heading để tăng grounding quality cho các query cần bối cảnh dài. Hiện tại đây mới là giả định trước khi có dữ liệu thực nghiệm.

---

## Tự Đánh Giá

| Tiêu chí | Loại | Điểm tự đánh giá |
|----------|------|-------------------|
| Warm-up | Cá nhân | / 5 |
| Document selection | Nhóm | / 10 |
| Chunking strategy | Nhóm | / 15 |
| My approach | Cá nhân | / 10 |
| Similarity predictions | Cá nhân | / 5 |
| Results | Cá nhân | / 10 |
| Core implementation (tests) | Cá nhân | / 30 |
| Demo | Nhóm | / 5 |
| **Tổng** | | **/ 100** |
