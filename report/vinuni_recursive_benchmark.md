# VinUni Recursive Benchmark

- Collection: `vinuni_recursive_personal`
- Chunk size: `1500`
- Top-k: `3`
- Embedding model: `text-embedding-3-small`
- Chat model: `gpt-4o-mini`
- Chroma persist dir: `./chroma_data`
- Indexed chunks: `18`

## Queries

### q1: Điều kiện tiếng Anh, GPA khuyến nghị và 3 kỳ tuyển sinh đại học của VinUni là gì?

- Expected sources: https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/
- Relevant source in top-3: `True`
- Top-1 source: `https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/`
- Top-1 neg_distance (`=-distance`): `-0.5779`
- Agent answer: Điều kiện tiếng Anh để ứng tuyển vào VinUni là **IELTS 6.5 trở lên**, không có kỹ năng nào dưới **6.0**. GPA khuyến nghị là **8.0 trở lên**. VinUni có **3 kỳ tuyển sinh** trong năm.

**Top-3 retrieved chunks**

1. neg_distance=-0.5779 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/

```text
# Tuyển sinh - FAQ Đại học VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/

## Các Viện và chương trình

### Viện Kinh doanh Quản trị
Cử nhân Quản trị Kinh doanh với 6 chuyên ngành:
- Tài chính (4 năm)
- Marketing (4 năm)
- Quản lý chuỗi Cung ứng và Vận hành (4 năm)
- Quản trị Khách sạn (4 năm)
- Khởi nghiệp (4 năm)
- Phân tích kinh doanh (4 năm)

### Viện Khoa học Sức khỏe
- Bác sĩ y khoa (6 năm)
- Cử nhân Điều dưỡng (4 năm)

### Viện Kỹ thuật và Khoa học Máy tính
- Cử nhân Khoa học máy tính (4 năm)
- Cử nhân Kỹ thuật điện (4 năm)
- Cử nhân Kỹ thuật cơ khí (4 năm)

### Viện Khoa học và Giáo dục Khai phóng
- Chương trình GenEd hướng tới 6 yếu tố thành công trong DNA của sinh viên tốt nghiệp VinUni
- Cử nhân Khoa học Xã hội và Hành vi với 3 chuyên ngành:
  - Tâm lý học
  - Truyền thông
  - Kinh tế học

## Điều kiện ứng tuyển

- Tốt nghiệp THPT hoặc có chứng chỉ tương đương (A Level/IB…)
- Tiếng Anh: **IELTS 6.5 trở lên**, không có kỹ năng nào dưới 6.0
- **GPA 8.0 trở lên** (khuyến nghị)
- Tiêu chuẩn **AACC**:
  - Aspiration – Đam mê
  - Ability – Năng lực học thuật
  - Creativity – Sáng tạo
  - Commitment – Cam kết

### Chấp nhận các chứng chỉ tiếng Anh tương đương
- **TOEFL iBT:** tối thiểu 79; ít nhất 20 viết, 18 nói, 15 đọc, 15 nghe
- **PTE Academic:** tổng điểm tối thiểu 58, không kỹ năng giao tiếp nào dưới 50
- **Cambridge CAE:** tối thiểu 176, không kỹ năng nào dưới 169
```

2. neg_distance=-0.7302 source=https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/

```text
- Có thể nộp đơn xin **Giấy xác nhận tốt nghiệp tạm thời** để phục vụ cho việc xin học hoặc xin visa
- Sau khi có **Quyết định công nhận tốt nghiệp chính thức**, sinh viên được cấp **Bằng tốt nghiệp tạm thời**
- **Bằng chính thức và bảng điểm cuối cùng** thường phát hành **sau khoảng một tháng**

## Hạng tốt nghiệp

VinUni phân loại bằng cử nhân dựa trên GPA tích lũy:

- **Xuất sắc:** 3.60 – 4.00
- **Giỏi:** 3.20 – 3.59
- **Khá:** 2.50 – 3.19
- **Trung bình:** 2.00 – 2.49

## Hội đồng xét tốt nghiệp

Hội đồng Xét tốt nghiệp do Hiệu trưởng chủ trì (hoặc người được ủy quyền), với sự tham gia của:
- Phó Hiệu trưởng Học thuật
- Phó Hiệu trưởng Vận hành Học thuật
- Viện trưởng / Phó viện trưởng / Giám đốc chương trình
- Đại diện Phòng Quản lý Đào tạo
- Đại diện Phòng Công tác sinh viên

Hội đồng đề xuất danh sách sinh viên đủ điều kiện tốt nghiệp để Hiệu trưởng ra quyết định chính thức.

## Chính sách liên quan

- Academic Regulations for Full-Time Undergraduate Programs – Chương V
- Procedure for Undergraduate Graduation Review and Degree Conferral at VinUniversity
- English Language Proficiency Requirements For Graduation At VinUniversity

## Thông tin hỗ trợ

- **Điện thoại:** +84 – 2471 089 779 (máy lẻ: 9004)
- **Văn phòng:** Phòng I114, Tầng 1, Tòa nhà I
- **Giờ làm việc:** Thứ Hai – Thứ Sáu | 08:30 – 17:30 (GMT+7)
```

3. neg_distance=-0.7891 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

```text
# Học phí, Học bổng và Hỗ trợ Tài chính - FAQ VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

## Học phí niêm yết

- **Tất cả các ngành:** khoảng **815.850.000 VND (~35.000 USD) / năm**
- **Điều dưỡng:** **349.650.000 VND (~15.000 USD) / năm**

Mọi ứng viên trúng tuyển đều được hưởng **Hỗ trợ Phát triển Giáo dục 35%**. Vì vậy, mức học phí còn lại khoảng:

- **227 triệu VND / năm** cho chương trình Điều dưỡng
- **530 triệu VND / năm** cho các chương trình khác

Mức học phí thực tế cần thanh toán có thể tiếp tục thay đổi sau khi trừ học bổng và hỗ trợ tài chính.

## Hình thức đóng học phí

Có 2 hình thức đóng tiền:
- Quẹt thẻ Visa trực tiếp tại phòng Kế toán – Tài chính VinUni
- Chuyển tiền online qua cổng Salesforce

Sinh viên đóng học phí theo **hai đợt / năm** vào đầu học kỳ Mùa thu và học kỳ Mùa xuân.

## Học bổng và hỗ trợ tài chính

- Tất cả ứng viên đều có cơ hội ứng tuyển học bổng của VinUni
- Mọi ứng viên đều có cơ hội được nhận **hỗ trợ tài chính từ 50% học phí trở lên**
- Hỗ trợ tài chính được cộng dồn với học bổng nhưng **tổng mức không vượt quá 100% học phí**

## Duy trì học bổng

VinUni cung cấp học bổng cho **toàn bộ bốn năm học**, không chỉ năm nhất.

Điều kiện duy trì:
- **GPA tối thiểu 2.5** đối với học bổng **50% – 90%**
- **GPA tối thiểu 3.2** đối với học bổng **100% và toàn phần**
- Sinh viên cần có kỷ luật tốt và không vi phạm nghiêm trọng quy định của trường
```


### q2: Học phí niêm yết mỗi năm của Điều dưỡng và các ngành khác là bao nhiêu? Sau hỗ trợ 35% còn khoảng bao nhiêu?

- Expected sources: https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/
- Relevant source in top-3: `True`
- Top-1 source: `https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/`
- Top-1 neg_distance (`=-distance`): `-0.8437`
- Agent answer: Học phí niêm yết mỗi năm cho Điều dưỡng là **349.650.000 VND (~15.000 USD)** và cho các ngành khác là khoảng **815.850.000 VND (~35.000 USD)**. Sau khi được tài trợ 35%, mức học phí còn lại sẽ là **227 triệu VND/năm** cho chương trình Điều dưỡng và **530 triệu VND/năm** cho các chương trình khác.

**Top-3 retrieved chunks**

1. neg_distance=-0.8437 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

```text
## Học bổng Đặc biệt (được cộng dồn)

- **Special Academic Scholarship:** 5% học phí cho Điều dưỡng, Kỹ thuật cơ khí, Kỹ thuật điện
- **Woman in Tech Scholarship:** 5% học phí cho ứng viên nữ theo đuổi lĩnh vực khoa học công nghệ
- **Liên thông Vinschool-VinUni:** 5% học phí cho học sinh Vinschool trúng tuyển vào VinUni
- **Học bổng Gia đình Vingroup:** dành cho con của CBNV, CBLĐ Tập đoàn Vingroup

## Tài trợ 35% học phí
100% sinh viên nhập học từ **2025 đến 2030** tiếp tục được nhận **tài trợ 35% học phí** trong toàn bộ thời gian học tập.

## Xem xét tăng hỗ trợ tài chính trong quá trình học

Nếu sinh viên và gia đình gặp biến cố lớn ảnh hưởng đến điều kiện tài chính, sinh viên có thể nộp yêu cầu xem xét hỗ trợ tài chính.

Điều kiện cần đáp ứng:
- Nêu rõ lý do xin tăng hỗ trợ tài chính
- Duy trì xếp hạng học tập từ mức **Trung bình trở lên** (**GPA từ 2.0**)
- Thể hiện phẩm chất cá nhân tốt
- Chưa từng vi phạm nghiêm trọng nội quy sinh viên
```

2. neg_distance=-0.8521 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

```text
# Học phí, Học bổng và Hỗ trợ Tài chính - FAQ VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

## Học phí niêm yết

- **Tất cả các ngành:** khoảng **815.850.000 VND (~35.000 USD) / năm**
- **Điều dưỡng:** **349.650.000 VND (~15.000 USD) / năm**

Mọi ứng viên trúng tuyển đều được hưởng **Hỗ trợ Phát triển Giáo dục 35%**. Vì vậy, mức học phí còn lại khoảng:

- **227 triệu VND / năm** cho chương trình Điều dưỡng
- **530 triệu VND / năm** cho các chương trình khác

Mức học phí thực tế cần thanh toán có thể tiếp tục thay đổi sau khi trừ học bổng và hỗ trợ tài chính.

## Hình thức đóng học phí

Có 2 hình thức đóng tiền:
- Quẹt thẻ Visa trực tiếp tại phòng Kế toán – Tài chính VinUni
- Chuyển tiền online qua cổng Salesforce

Sinh viên đóng học phí theo **hai đợt / năm** vào đầu học kỳ Mùa thu và học kỳ Mùa xuân.

## Học bổng và hỗ trợ tài chính

- Tất cả ứng viên đều có cơ hội ứng tuyển học bổng của VinUni
- Mọi ứng viên đều có cơ hội được nhận **hỗ trợ tài chính từ 50% học phí trở lên**
- Hỗ trợ tài chính được cộng dồn với học bổng nhưng **tổng mức không vượt quá 100% học phí**

## Duy trì học bổng

VinUni cung cấp học bổng cho **toàn bộ bốn năm học**, không chỉ năm nhất.

Điều kiện duy trì:
- **GPA tối thiểu 2.5** đối với học bổng **50% – 90%**
- **GPA tối thiểu 3.2** đối với học bổng **100% và toàn phần**
- Sinh viên cần có kỷ luật tốt và không vi phạm nghiêm trọng quy định của trường
```

3. neg_distance=-0.9056 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

```text
VinUni xem xét lại kết quả học tập và kỷ luật mỗi năm để xác định khả năng tiếp tục nhận học bổng.

### Nếu không đáp ứng điều kiện duy trì
- Học bổng bị giảm **1 bậc (10%)**
- Ví dụ: từ học bổng toàn phần xuống 100%, từ 100% xuống 90%
- Nếu năm sau phục hồi kết quả học tập, sinh viên có thể được hưởng lại mức học bổng đã được trao

Tỷ lệ sinh viên bị hạ học bổng chỉ khoảng **2%**.

## SAT/ACT
Không bắt buộc phải có SAT hoặc ACT để được xét học bổng, nhưng điểm SAT/ACT cao là một lợi thế.

## Entry scholarship và các nguồn học bổng khác

- Học bổng tài năng được cấp khi nhập học áp dụng cho toàn bộ thời gian học và **không nâng cấp** trong quá trình học
- Tuy nhiên, sinh viên có thể tiếp cận các nguồn học bổng/hỗ trợ khác như:
  - **Học bổng Chủ tịch:** 80 triệu/suất (~10% học phí)
  - **Học bổng Hiệu trưởng:** 60 triệu VND/suất
  - **Học bổng Viện trưởng:** 40 triệu VND/suất
  - **Giải thưởng Change Maker:** 5–15–30 triệu VND/suất
  - Học bổng doanh nghiệp, mạnh thường quân

## Các loại học bổng chính

- **Học bổng Tài năng (Merit-based Scholarship):** từ 50% đến toàn phần
- **Học bổng Chủ tịch trường (President’s Excellence Scholarship):** 100% học phí hoặc toàn phần (bao gồm học phí và chi phí ăn ở)
- **Học bổng Hiệu trưởng (Provost’s Merit Scholarship):** 90% và 100% học phí
- **Học bổng Viện trưởng (Dean’s Distinction Scholarship):** 80% học phí
- **Học bổng Tài năng Chuyên ngành (Discipline’s Honor Scholarship):** 50%, 60%, 70% học phí
```


### q3: VinUni cho phép những hình thức học liên ngành/sinh viên có thể học như thế nào, và có thể học rút ngắn không?

- Expected sources: https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/chuong-trinh-dao-tao/
- Relevant source in top-3: `True`
- Top-1 source: `https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/chuong-trinh-dao-tao/`
- Top-1 neg_distance (`=-distance`): `-0.6773`
- Agent answer: VinUni cho phép sinh viên học theo nhiều hình thức liên ngành, bao gồm: 

1. Học ngành đơn
2. Học ngành kép (trong cùng 1 Viện)
3. Học ngành chính – ngành phụ (ngành phụ có thể học liên viện)
4. Học bằng kép/song bằng (trong cùng 1 Viện hoặc 2 Viện khác nhau)
5. Học bằng tích hợp tại trường đối tác.

Ngoài ra, sinh viên có thể học rút ngắn thời gian học từ 4 năm xuống còn 3.5 năm nhờ vào hệ thống tín chỉ.

**Top-3 retrieved chunks**

1. neg_distance=-0.6773 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/chuong-trinh-dao-tao/

```text
# Chương trình đào tạo - FAQ VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/chuong-trinh-dao-tao/

Chương trình giảng dạy của VinUni được **đồng thiết kế** và **xác thực chất lượng** bởi hai trường đại học top thế giới là **Cornell** và **Pennsylvania**.

Chương trình được xây dựng trên các tiêu chuẩn kiểm định của từng lĩnh vực, ví dụ:
- **AACSB** cho ngành kinh doanh – quản trị
- **ABET** cho ngành kỹ thuật và khoa học máy tính
- **ACEN** cho ngành điều dưỡng

## Các lựa chọn học tập tại VinUni

VinUni thúc đẩy đào tạo tích hợp liên ngành, vì vậy sinh viên có thể lựa chọn:

1. **Học ngành đơn**
2. **Học ngành kép** (trong cùng 1 Viện)
3. **Học ngành chính – ngành phụ** (ngành phụ có thể học liên viện)
4. **Học bằng kép / song bằng** (trong cùng 1 Viện hoặc 2 Viện khác nhau)
5. **Học bằng tích hợp** tại trường đối tác

## Hệ thống tín chỉ và rút ngắn thời gian học

VinUni đào tạo theo **hệ thống tín chỉ**, do đó sinh viên có thể chủ động lên kế hoạch tích lũy tín chỉ.

Sinh viên có thể học rút ngắn so với thời gian chuẩn, từ **4 năm xuống còn 3.5 năm**.
```

2. neg_distance=-0.7657 source=https://vinuni.edu.vn/vi/academics/dao-tao/

```text
Triết lý của VinUni được xây dựng trên nền tảng **học tập chủ động**, trong đó sinh viên tham gia thảo luận, dự án thực tế và các hoạt động giải quyết vấn đề nhằm phát triển vốn kiến thức toàn diện và tư duy phản biện.

VinUni nhấn mạnh **học tập qua trải nghiệm**, tạo cơ hội để sinh viên áp dụng lý thuyết vào thực tế.

Thông qua **học tập theo nhóm**, **tích hợp công nghệ vào chương trình giảng dạy**, và sử dụng các công cụ, nền tảng kỹ thuật số hiện đại, sinh viên được trang bị kiến thức, kỹ năng chuyên môn, kinh nghiệm thực tiễn và năng lực số để đóng góp tích cực cho xã hội.

## Dạy và Học tại VinUniversity

Các giảng viên chia sẻ cách họ xây dựng môi trường học tập lấy sinh viên làm trung tâm, sử dụng phản hồi, hợp tác và các phương pháp học tập tích cực để tạo nên lớp học năng động, thúc đẩy văn hóa xuất sắc trong giảng dạy và học tập.
```

3. neg_distance=-0.8429 source=https://vinuni.edu.vn/vi/cong-thong-tin-sinh-vien-vi/

```text
# Cổng Thông Tin Sinh Viên - VinUni

**Source:** https://vinuni.edu.vn/vi/cong-thong-tin-sinh-vien-vi/

Trang này là đầu mối tổng hợp các tài nguyên, chính sách, quy định và dịch vụ dành cho sinh viên của VinUni.

## Thông tin học thuật

- Các mốc thời gian quan trọng trong năm học
- Thông tin về khung chương trình đào tạo và yêu cầu
- Nguyên tắc, chính sách và kỳ vọng về liêm chính học thuật
- Kho tàng kiến thức, học liệu và các dịch vụ hỗ trợ
- Hỗ trợ về kết quả học tập, đăng ký môn và biểu mẫu giáo vụ
- Các quy định, chính sách và hướng dẫn

## Dành cho sinh viên đại học

- Các quy định, yêu cầu và kỳ vọng học thuật
- Thông tin về các môn học VinCore và yêu cầu học tập cốt lõi
- Các chuyên ngành phụ và tùy chọn học tập liên ngành
- Thời khóa biểu và thời gian học tập
- Lịch thi, quy tắc và hướng dẫn đánh giá

## Dành cho sinh viên sau đại học

- Yêu cầu tuyển sinh cho các chương trình Bác sĩ nội trú
- Yêu cầu tuyển sinh cho các chương trình sau đại học khác (thạc sĩ, tiến sĩ)
- Chính sách học thuật, yêu cầu và quy định đào tạo cho các chương trình thạc sĩ
- Chính sách học thuật, yêu cầu và quy định tiến độ cho các chương trình tiến sĩ
- Thông tin về các chương trình Thạc sĩ và Tiến sĩ của VinUni
- Học bổng tiến sĩ và nghiên cứu sinh sau tiến sĩ được tài trợ trong lĩnh vực sức khỏe thông minh

## Dành cho sinh viên quốc tế
```


### q4: Điều kiện tốt nghiệp cử nhân tại VinUni là gì? GPA tối thiểu bao nhiêu?

- Expected sources: https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/
- Relevant source in top-3: `True`
- Top-1 source: `https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/`
- Top-1 neg_distance (`=-distance`): `-0.6859`
- Agent answer: Điều kiện tốt nghiệp cử nhân tại VinUni bao gồm:

- Hoàn thành số tín chỉ tối thiểu trong thời gian đào tạo quy định của chương trình
- Hoàn thành các yêu cầu về Giáo dục Đại cương/VinCore và năng lực tiếng Anh
- Hoàn tất toàn bộ các môn học bắt buộc của ngành đào tạo
- Xử lý toàn bộ điểm I – Chưa hoàn thành đối với các môn học bắt buộc
- Đạt GPA tích lũy tối thiểu 2.00/4.00
- Không vi phạm pháp luật hoặc có án tích hình sự
- Đáp ứng các quy định và yêu cầu khác của Nhà trường. 

GPA tối thiểu để tốt nghiệp là 2.00 trên thang điểm 4.00.

**Top-3 retrieved chunks**

1. neg_distance=-0.6859 source=https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/

```text
- Có thể nộp đơn xin **Giấy xác nhận tốt nghiệp tạm thời** để phục vụ cho việc xin học hoặc xin visa
- Sau khi có **Quyết định công nhận tốt nghiệp chính thức**, sinh viên được cấp **Bằng tốt nghiệp tạm thời**
- **Bằng chính thức và bảng điểm cuối cùng** thường phát hành **sau khoảng một tháng**

## Hạng tốt nghiệp

VinUni phân loại bằng cử nhân dựa trên GPA tích lũy:

- **Xuất sắc:** 3.60 – 4.00
- **Giỏi:** 3.20 – 3.59
- **Khá:** 2.50 – 3.19
- **Trung bình:** 2.00 – 2.49

## Hội đồng xét tốt nghiệp

Hội đồng Xét tốt nghiệp do Hiệu trưởng chủ trì (hoặc người được ủy quyền), với sự tham gia của:
- Phó Hiệu trưởng Học thuật
- Phó Hiệu trưởng Vận hành Học thuật
- Viện trưởng / Phó viện trưởng / Giám đốc chương trình
- Đại diện Phòng Quản lý Đào tạo
- Đại diện Phòng Công tác sinh viên

Hội đồng đề xuất danh sách sinh viên đủ điều kiện tốt nghiệp để Hiệu trưởng ra quyết định chính thức.

## Chính sách liên quan

- Academic Regulations for Full-Time Undergraduate Programs – Chương V
- Procedure for Undergraduate Graduation Review and Degree Conferral at VinUniversity
- English Language Proficiency Requirements For Graduation At VinUniversity

## Thông tin hỗ trợ

- **Điện thoại:** +84 – 2471 089 779 (máy lẻ: 9004)
- **Văn phòng:** Phòng I114, Tầng 1, Tòa nhà I
- **Giờ làm việc:** Thứ Hai – Thứ Sáu | 08:30 – 17:30 (GMT+7)
```

2. neg_distance=-0.7124 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/

```text
# Tuyển sinh - FAQ Đại học VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/

## Các Viện và chương trình

### Viện Kinh doanh Quản trị
Cử nhân Quản trị Kinh doanh với 6 chuyên ngành:
- Tài chính (4 năm)
- Marketing (4 năm)
- Quản lý chuỗi Cung ứng và Vận hành (4 năm)
- Quản trị Khách sạn (4 năm)
- Khởi nghiệp (4 năm)
- Phân tích kinh doanh (4 năm)

### Viện Khoa học Sức khỏe
- Bác sĩ y khoa (6 năm)
- Cử nhân Điều dưỡng (4 năm)

### Viện Kỹ thuật và Khoa học Máy tính
- Cử nhân Khoa học máy tính (4 năm)
- Cử nhân Kỹ thuật điện (4 năm)
- Cử nhân Kỹ thuật cơ khí (4 năm)

### Viện Khoa học và Giáo dục Khai phóng
- Chương trình GenEd hướng tới 6 yếu tố thành công trong DNA của sinh viên tốt nghiệp VinUni
- Cử nhân Khoa học Xã hội và Hành vi với 3 chuyên ngành:
  - Tâm lý học
  - Truyền thông
  - Kinh tế học

## Điều kiện ứng tuyển

- Tốt nghiệp THPT hoặc có chứng chỉ tương đương (A Level/IB…)
- Tiếng Anh: **IELTS 6.5 trở lên**, không có kỹ năng nào dưới 6.0
- **GPA 8.0 trở lên** (khuyến nghị)
- Tiêu chuẩn **AACC**:
  - Aspiration – Đam mê
  - Ability – Năng lực học thuật
  - Creativity – Sáng tạo
  - Commitment – Cam kết

### Chấp nhận các chứng chỉ tiếng Anh tương đương
- **TOEFL iBT:** tối thiểu 79; ít nhất 20 viết, 18 nói, 15 đọc, 15 nghe
- **PTE Academic:** tổng điểm tối thiểu 58, không kỹ năng giao tiếp nào dưới 50
- **Cambridge CAE:** tối thiểu 176, không kỹ năng nào dưới 169
```

3. neg_distance=-0.7289 source=https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/

```text
# Tốt nghiệp - Registrar VinUni

**Source:** https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/

Trang này cung cấp thông tin về điều kiện xét tốt nghiệp, quy trình xét duyệt, phân loại bằng và các chính sách liên quan tại VinUni.

## Điều kiện xét tốt nghiệp

Để được công nhận tốt nghiệp và cấp bằng cử nhân tại VinUni, sinh viên cần đáp ứng tất cả các điều kiện sau:

- Hoàn thành số tín chỉ tối thiểu trong thời gian đào tạo quy định của chương trình
- Hoàn thành các yêu cầu về **Giáo dục Đại cương/VinCore** và **năng lực tiếng Anh**
- Hoàn tất toàn bộ các môn học bắt buộc của ngành đào tạo theo quy định của từng Khoa
- Xử lý toàn bộ điểm **I – Chưa hoàn thành** đối với các môn học bắt buộc
- Đạt **GPA tích lũy tối thiểu 2.00/4.00**
- Không vi phạm pháp luật hoặc có án tích hình sự cho đến thời điểm xét tốt nghiệp
- Đáp ứng các quy định và yêu cầu khác của Nhà trường

Nếu sinh viên không hoàn tất đủ điều kiện trong học kỳ dự kiến tốt nghiệp, cần nộp đơn lại vào đợt xét tiếp theo.

## Thời gian và quy trình xét tốt nghiệp

- **Nộp đơn tốt nghiệp:** khoảng **tháng 4** hàng năm
- **Lên kế hoạch học kỳ cuối:** ưu tiên hoàn thành các môn bắt buộc và dành thời gian cho đồ án tốt nghiệp hoặc luận văn
- **Xét tốt nghiệp:** thường diễn ra vào **tháng 8**
- **Cấp bằng:** bằng tốt nghiệp và bảng điểm chính thức thường phát hành vào **tháng 9**

## Sau khi đủ điều kiện tốt nghiệp

Khi sinh viên vượt qua vòng xét duyệt của Hội đồng Xét Tốt nghiệp:
```


### q5: Sinh viên năm nhất có bắt buộc ở ký túc xá không? Dịch vụ y tế và tham vấn tâm lý nằm ở đâu, hotline nào?

- Expected sources: https://vinuni.edu.vn/vi/campus-services-vi/
- Relevant source in top-3: `True`
- Top-1 source: `https://vinuni.edu.vn/vi/campus-services-vi/`
- Top-1 neg_distance (`=-distance`): `-0.8731`
- Agent answer: Sinh viên năm nhất bắt buộc phải sống trong ký túc xá của VinUni. Dịch vụ y tế được cung cấp tại phòng I119, tầng 1 nhà I, với hotline là (+84) 866 200 019. Dịch vụ tham vấn tâm lý được thực hiện tại phòng I118, tầng 1, tòa nhà I, và có hotline là (+84) 868 900 016.

**Top-3 retrieved chunks**

1. neg_distance=-0.8731 source=https://vinuni.edu.vn/vi/campus-services-vi/

```text
# Campus Services - VinUni

**Source:** https://vinuni.edu.vn/vi/campus-services-vi/

Chào mừng bạn đến với VinUniversity, nơi cuộc sống trong khuôn viên trường không chỉ là trải nghiệm học thuật mà còn là hành trình phát triển toàn diện. VinUni xây dựng một môi trường sống động và gắn kết, bắt đầu từ khu ký túc xá được thiết kế để khuyến khích sự tương tác và hợp tác.

Bên cạnh đó, nhà trường ưu tiên sự an lành của sinh viên thông qua các dịch vụ hỗ trợ toàn diện như y tế, tham vấn tâm lý và các hoạt động chăm sóc sức khỏe tinh thần.

## Cuộc sống ký túc xá

Tất cả **sinh viên năm nhất đều phải sống trong ký túc xá** của VinUni. Nhà trường nhấn mạnh rằng sống chung giúp sinh viên xây dựng các mối quan hệ xã hội, học hỏi lẫn nhau và tạo ra những gắn kết lâu dài.

## Vấn đề thường gặp

- **Khu phức hợp Thể thao** hoạt động từ **6:00 sáng đến 11:00 tối**
- Sinh viên có thể đăng ký cho người thân vào trường bằng đơn đăng ký tham quan
- Sinh viên có thể mang xe máy hoặc ô tô đến ký túc xá theo quy định
- Sinh viên năm nhất được phép về nhà hoặc ngủ ngoài ký túc xá nhưng phải thông báo cho Ban quản lý Ký túc xá
- Sinh viên có thể nhận hàng giao tại ký túc xá theo địa chỉ hướng dẫn của trường

## Dịch vụ Y tế

Dịch vụ y tế của VinUni hỗ trợ các vấn đề thường gặp như:
- Sơ cứu các vết thương không nghiêm trọng
- Cung cấp thuốc không kê đơn
- Tư vấn sức khỏe chung
- Tư vấn các biện pháp tránh thai và đánh giá nguy cơ mang thai
```

2. neg_distance=-0.9738 source=https://vinuni.edu.vn/vi/campus-services-vi/

```text
### Thông tin sử dụng
- **Không cần đặt hẹn**
- **Địa điểm:** phòng **I119**, tầng 1 nhà I
- **Email:** Clinic@vinuni.edu.vn
- **Hotline y tế:** **(+84) 866 200 019**

## Tham vấn tâm lý

Dịch vụ tham vấn tâm lý cung cấp không gian an toàn và bảo mật để trao đổi về:
- Căng thẳng
- Cảm giác trầm cảm hoặc lo âu
- Khó khăn trong các mối quan hệ
- Rối loạn ăn uống hoặc giấc ngủ
- Tự ti

### Thông tin liên hệ
- **Địa điểm:** phòng **I118**, tầng 1, tòa nhà I
- **Đặt lịch:** qua My Service trên trang Sinh viên Thành công
- **Email:** bewell@vinuni.edu.vn
- **Đường dây nóng:** **(+84) 868 900 016**

### Hỗ trợ đồng nghiệp
Nếu sinh viên ngần ngại khi nói chuyện với chuyên gia tư vấn, có thể tìm đến chương trình **Hỗ trợ đồng nghiệp**, nơi các sinh viên được đào tạo lắng nghe và hỗ trợ dưới sự giám sát của nhà tâm lý học chuyên nghiệp.

## Đời sống tinh thần

VinUni tổ chức nhiều hoạt động thúc đẩy sức khỏe tinh thần như:
- **Chăm sóc trong kỳ thi** với các gói hỗ trợ
- **Tuần lễ Sức khỏe Tâm thần**
- **Chuỗi Tăng cường Sức khỏe** với các chủ đề như chánh niệm, quản lý căng thẳng, thể dục và dinh dưỡng
- Các sự kiện cộng đồng và workshop chăm sóc sức khỏe
```

3. neg_distance=-0.9942 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/

```text
### Pathway English Program
Nếu chưa đạt IELTS 6.5 hoặc tương đương, ứng viên có thể thi English Placement Test để được xếp lớp học bổ sung thông qua **Pathway English Program** (thường học vào kỳ hè). Chi phí khoảng **50.000.000 VND (~2.000 USD)**.

## Yêu cầu bổ sung cho chương trình Bác sĩ Y khoa

### Tiếng Việt đối với sinh viên quốc tế
- Khi nhập học: đạt trình độ tiếng Việt **A2**
- Khi bước vào giai đoạn lâm sàng (Y4): đạt **B2** cho nghe & nói, **B1** cho đọc & viết
- Sinh viên cần tham gia kỳ thi đánh giá trình độ tiếng Việt trước khi bắt đầu học kỳ

### Yêu cầu về khoa học
Sinh viên phải hoàn thành các môn **Sinh học**, **Hóa học**, và một môn khoa học bổ sung (**Toán hoặc Vật lý**) ở bậc THPT.

## Các kỳ tuyển sinh

- **Kỳ tuyển sinh sớm:** 15/10 – 15/01
- **Kỳ tuyển sinh thường:** 15/02 – 15/05
- **Kỳ tuyển sinh cuối:** 15/06 – 15/08

### Đặc quyền kỳ tuyển sinh sớm
- Tỷ lệ cạnh tranh hồ sơ tương đối thấp
- Có thể được miễn **2.000.000 VND** phí hồ sơ nếu phụ huynh hoặc học sinh tham gia sự kiện do phòng tuyển sinh tổ chức
- Số lượng suất học bổng dồi dào

## Quy trình ứng tuyển

### Bước 1: Chuẩn bị hồ sơ
- Thông tin cá nhân
- CV 1 trang (mẫu VinUni)
- Hồ sơ học thuật: bảng điểm cấp 3, chứng chỉ tiếng Anh, các chứng chỉ học thuật khác (nếu có)
- Bài luận ngắn
- Hồ sơ ngoại khóa / thành tích
- Tất cả các thành tích, chứng chỉ khác nếu có
- Thông tin người giới thiệu

### Bước 2: Liên hệ tư vấn tuyển sinh
Liên hệ **HOTLINE 18008189** để được hướng dẫn tiếp.
```


## Filtered Retrieval Examples

### q1 with filter `{"site": "admissions"}`

- Agent answer: Điều kiện tiếng Anh của VinUni yêu cầu ứng viên có điểm IELTS **6.5 trở lên**, không có kỹ năng nào dưới **6.0**. Ngoài ra, GPA khuyến nghị là **8.0 trở lên**. VinUni có **3 kỳ tuyển sinh đại học** trong năm.

1. neg_distance=-0.5779 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/

```text
# Tuyển sinh - FAQ Đại học VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/tuyen-sinh/

## Các Viện và chương trình

### Viện Kinh doanh Quản trị
Cử nhân Quản trị Kinh doanh với 6 chuyên ngành:
- Tài chính (4 năm)
- Marketing (4 năm)
- Quản lý chuỗi Cung ứng và Vận hành (4 năm)
- Quản trị Khách sạn (4 năm)
- Khởi nghiệp (4 năm)
- Phân tích kinh doanh (4 năm)

### Viện Khoa học Sức khỏe
- Bác sĩ y khoa (6 năm)
- Cử nhân Điều dưỡng (4 năm)

### Viện Kỹ thuật và Khoa học Máy tính
- Cử nhân Khoa học máy tính (4 năm)
- Cử nhân Kỹ thuật điện (4 năm)
- Cử nhân Kỹ thuật cơ khí (4 năm)

### Viện Khoa học và Giáo dục Khai phóng
- Chương trình GenEd hướng tới 6 yếu tố thành công trong DNA của sinh viên tốt nghiệp VinUni
- Cử nhân Khoa học Xã hội và Hành vi với 3 chuyên ngành:
  - Tâm lý học
  - Truyền thông
  - Kinh tế học

## Điều kiện ứng tuyển

- Tốt nghiệp THPT hoặc có chứng chỉ tương đương (A Level/IB…)
- Tiếng Anh: **IELTS 6.5 trở lên**, không có kỹ năng nào dưới 6.0
- **GPA 8.0 trở lên** (khuyến nghị)
- Tiêu chuẩn **AACC**:
  - Aspiration – Đam mê
  - Ability – Năng lực học thuật
  - Creativity – Sáng tạo
  - Commitment – Cam kết

### Chấp nhận các chứng chỉ tiếng Anh tương đương
- **TOEFL iBT:** tối thiểu 79; ít nhất 20 viết, 18 nói, 15 đọc, 15 nghe
- **PTE Academic:** tổng điểm tối thiểu 58, không kỹ năng giao tiếp nào dưới 50
- **Cambridge CAE:** tối thiểu 176, không kỹ năng nào dưới 169
```

2. neg_distance=-0.7891 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

```text
# Học phí, Học bổng và Hỗ trợ Tài chính - FAQ VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

## Học phí niêm yết

- **Tất cả các ngành:** khoảng **815.850.000 VND (~35.000 USD) / năm**
- **Điều dưỡng:** **349.650.000 VND (~15.000 USD) / năm**

Mọi ứng viên trúng tuyển đều được hưởng **Hỗ trợ Phát triển Giáo dục 35%**. Vì vậy, mức học phí còn lại khoảng:

- **227 triệu VND / năm** cho chương trình Điều dưỡng
- **530 triệu VND / năm** cho các chương trình khác

Mức học phí thực tế cần thanh toán có thể tiếp tục thay đổi sau khi trừ học bổng và hỗ trợ tài chính.

## Hình thức đóng học phí

Có 2 hình thức đóng tiền:
- Quẹt thẻ Visa trực tiếp tại phòng Kế toán – Tài chính VinUni
- Chuyển tiền online qua cổng Salesforce

Sinh viên đóng học phí theo **hai đợt / năm** vào đầu học kỳ Mùa thu và học kỳ Mùa xuân.

## Học bổng và hỗ trợ tài chính

- Tất cả ứng viên đều có cơ hội ứng tuyển học bổng của VinUni
- Mọi ứng viên đều có cơ hội được nhận **hỗ trợ tài chính từ 50% học phí trở lên**
- Hỗ trợ tài chính được cộng dồn với học bổng nhưng **tổng mức không vượt quá 100% học phí**

## Duy trì học bổng

VinUni cung cấp học bổng cho **toàn bộ bốn năm học**, không chỉ năm nhất.

Điều kiện duy trì:
- **GPA tối thiểu 2.5** đối với học bổng **50% – 90%**
- **GPA tối thiểu 3.2** đối với học bổng **100% và toàn phần**
- Sinh viên cần có kỷ luật tốt và không vi phạm nghiêm trọng quy định của trường
```

3. neg_distance=-0.8963 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/chuong-trinh-dao-tao/

```text
# Chương trình đào tạo - FAQ VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/chuong-trinh-dao-tao/

Chương trình giảng dạy của VinUni được **đồng thiết kế** và **xác thực chất lượng** bởi hai trường đại học top thế giới là **Cornell** và **Pennsylvania**.

Chương trình được xây dựng trên các tiêu chuẩn kiểm định của từng lĩnh vực, ví dụ:
- **AACSB** cho ngành kinh doanh – quản trị
- **ABET** cho ngành kỹ thuật và khoa học máy tính
- **ACEN** cho ngành điều dưỡng

## Các lựa chọn học tập tại VinUni

VinUni thúc đẩy đào tạo tích hợp liên ngành, vì vậy sinh viên có thể lựa chọn:

1. **Học ngành đơn**
2. **Học ngành kép** (trong cùng 1 Viện)
3. **Học ngành chính – ngành phụ** (ngành phụ có thể học liên viện)
4. **Học bằng kép / song bằng** (trong cùng 1 Viện hoặc 2 Viện khác nhau)
5. **Học bằng tích hợp** tại trường đối tác

## Hệ thống tín chỉ và rút ngắn thời gian học

VinUni đào tạo theo **hệ thống tín chỉ**, do đó sinh viên có thể chủ động lên kế hoạch tích lũy tín chỉ.

Sinh viên có thể học rút ngắn so với thời gian chuẩn, từ **4 năm xuống còn 3.5 năm**.
```


### q2 with filter `{"topic": "tuition_scholarship"}`

- Agent answer: Học phí niêm yết mỗi năm là khoảng **815.850.000 VND (~35.000 USD)** cho tất cả các ngành và **349.650.000 VND (~15.000 USD)** cho ngành Điều dưỡng. Sau khi nhận hỗ trợ 35%, học phí còn lại sẽ là:

- **227 triệu VND / năm** cho chương trình Điều dưỡng
- **530 triệu VND / năm** cho các chương trình khác.

1. neg_distance=-0.8437 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

```text
## Học bổng Đặc biệt (được cộng dồn)

- **Special Academic Scholarship:** 5% học phí cho Điều dưỡng, Kỹ thuật cơ khí, Kỹ thuật điện
- **Woman in Tech Scholarship:** 5% học phí cho ứng viên nữ theo đuổi lĩnh vực khoa học công nghệ
- **Liên thông Vinschool-VinUni:** 5% học phí cho học sinh Vinschool trúng tuyển vào VinUni
- **Học bổng Gia đình Vingroup:** dành cho con của CBNV, CBLĐ Tập đoàn Vingroup

## Tài trợ 35% học phí
100% sinh viên nhập học từ **2025 đến 2030** tiếp tục được nhận **tài trợ 35% học phí** trong toàn bộ thời gian học tập.

## Xem xét tăng hỗ trợ tài chính trong quá trình học

Nếu sinh viên và gia đình gặp biến cố lớn ảnh hưởng đến điều kiện tài chính, sinh viên có thể nộp yêu cầu xem xét hỗ trợ tài chính.

Điều kiện cần đáp ứng:
- Nêu rõ lý do xin tăng hỗ trợ tài chính
- Duy trì xếp hạng học tập từ mức **Trung bình trở lên** (**GPA từ 2.0**)
- Thể hiện phẩm chất cá nhân tốt
- Chưa từng vi phạm nghiêm trọng nội quy sinh viên
```

2. neg_distance=-0.8521 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

```text
# Học phí, Học bổng và Hỗ trợ Tài chính - FAQ VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

## Học phí niêm yết

- **Tất cả các ngành:** khoảng **815.850.000 VND (~35.000 USD) / năm**
- **Điều dưỡng:** **349.650.000 VND (~15.000 USD) / năm**

Mọi ứng viên trúng tuyển đều được hưởng **Hỗ trợ Phát triển Giáo dục 35%**. Vì vậy, mức học phí còn lại khoảng:

- **227 triệu VND / năm** cho chương trình Điều dưỡng
- **530 triệu VND / năm** cho các chương trình khác

Mức học phí thực tế cần thanh toán có thể tiếp tục thay đổi sau khi trừ học bổng và hỗ trợ tài chính.

## Hình thức đóng học phí

Có 2 hình thức đóng tiền:
- Quẹt thẻ Visa trực tiếp tại phòng Kế toán – Tài chính VinUni
- Chuyển tiền online qua cổng Salesforce

Sinh viên đóng học phí theo **hai đợt / năm** vào đầu học kỳ Mùa thu và học kỳ Mùa xuân.

## Học bổng và hỗ trợ tài chính

- Tất cả ứng viên đều có cơ hội ứng tuyển học bổng của VinUni
- Mọi ứng viên đều có cơ hội được nhận **hỗ trợ tài chính từ 50% học phí trở lên**
- Hỗ trợ tài chính được cộng dồn với học bổng nhưng **tổng mức không vượt quá 100% học phí**

## Duy trì học bổng

VinUni cung cấp học bổng cho **toàn bộ bốn năm học**, không chỉ năm nhất.

Điều kiện duy trì:
- **GPA tối thiểu 2.5** đối với học bổng **50% – 90%**
- **GPA tối thiểu 3.2** đối với học bổng **100% và toàn phần**
- Sinh viên cần có kỷ luật tốt và không vi phạm nghiêm trọng quy định của trường
```

3. neg_distance=-0.9056 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/hoc-phi-hoc-bong-va-ho-tro-tai-chinh/

```text
VinUni xem xét lại kết quả học tập và kỷ luật mỗi năm để xác định khả năng tiếp tục nhận học bổng.

### Nếu không đáp ứng điều kiện duy trì
- Học bổng bị giảm **1 bậc (10%)**
- Ví dụ: từ học bổng toàn phần xuống 100%, từ 100% xuống 90%
- Nếu năm sau phục hồi kết quả học tập, sinh viên có thể được hưởng lại mức học bổng đã được trao

Tỷ lệ sinh viên bị hạ học bổng chỉ khoảng **2%**.

## SAT/ACT
Không bắt buộc phải có SAT hoặc ACT để được xét học bổng, nhưng điểm SAT/ACT cao là một lợi thế.

## Entry scholarship và các nguồn học bổng khác

- Học bổng tài năng được cấp khi nhập học áp dụng cho toàn bộ thời gian học và **không nâng cấp** trong quá trình học
- Tuy nhiên, sinh viên có thể tiếp cận các nguồn học bổng/hỗ trợ khác như:
  - **Học bổng Chủ tịch:** 80 triệu/suất (~10% học phí)
  - **Học bổng Hiệu trưởng:** 60 triệu VND/suất
  - **Học bổng Viện trưởng:** 40 triệu VND/suất
  - **Giải thưởng Change Maker:** 5–15–30 triệu VND/suất
  - Học bổng doanh nghiệp, mạnh thường quân

## Các loại học bổng chính

- **Học bổng Tài năng (Merit-based Scholarship):** từ 50% đến toàn phần
- **Học bổng Chủ tịch trường (President’s Excellence Scholarship):** 100% học phí hoặc toàn phần (bao gồm học phí và chi phí ăn ở)
- **Học bổng Hiệu trưởng (Provost’s Merit Scholarship):** 90% và 100% học phí
- **Học bổng Viện trưởng (Dean’s Distinction Scholarship):** 80% học phí
- **Học bổng Tài năng Chuyên ngành (Discipline’s Honor Scholarship):** 50%, 60%, 70% học phí
```


### q3 with filter `{"topic": "programs"}`

- Agent answer: VinUni cho phép học liên ngành thông qua các hình thức như học ngành đơn, ngành kép (trong cùng 1 Viện), ngành chính – ngành phụ (ngành phụ có thể học liên viện), học bằng kép/song bằng (trong cùng 1 Viện hoặc 2 Viện khác nhau), và học bằng tích hợp tại trường đối tác. Sinh viên cũng có thể học rút ngắn thời gian học từ 4 năm xuống còn 3.5 năm nhờ vào hệ thống tín chỉ.

1. neg_distance=-0.6781 source=https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/chuong-trinh-dao-tao/

```text
# Chương trình đào tạo - FAQ VinUni

**Source:** https://admissions.vinuni.edu.vn/vi/dai-hoc/cau-hoi-thuong-gap/chuong-trinh-dao-tao/

Chương trình giảng dạy của VinUni được **đồng thiết kế** và **xác thực chất lượng** bởi hai trường đại học top thế giới là **Cornell** và **Pennsylvania**.

Chương trình được xây dựng trên các tiêu chuẩn kiểm định của từng lĩnh vực, ví dụ:
- **AACSB** cho ngành kinh doanh – quản trị
- **ABET** cho ngành kỹ thuật và khoa học máy tính
- **ACEN** cho ngành điều dưỡng

## Các lựa chọn học tập tại VinUni

VinUni thúc đẩy đào tạo tích hợp liên ngành, vì vậy sinh viên có thể lựa chọn:

1. **Học ngành đơn**
2. **Học ngành kép** (trong cùng 1 Viện)
3. **Học ngành chính – ngành phụ** (ngành phụ có thể học liên viện)
4. **Học bằng kép / song bằng** (trong cùng 1 Viện hoặc 2 Viện khác nhau)
5. **Học bằng tích hợp** tại trường đối tác

## Hệ thống tín chỉ và rút ngắn thời gian học

VinUni đào tạo theo **hệ thống tín chỉ**, do đó sinh viên có thể chủ động lên kế hoạch tích lũy tín chỉ.

Sinh viên có thể học rút ngắn so với thời gian chuẩn, từ **4 năm xuống còn 3.5 năm**.
```


### q4 with filter `{"site": "registrar"}`

- Agent answer: Điều kiện tốt nghiệp cử nhân tại VinUni bao gồm:

- Hoàn thành số tín chỉ tối thiểu trong thời gian đào tạo quy định.
- Hoàn thành các yêu cầu về Giáo dục Đại cương/VinCore và năng lực tiếng Anh.
- Hoàn tất toàn bộ các môn học bắt buộc của ngành đào tạo.
- Xử lý điểm "I – Chưa hoàn thành" cho các môn học bắt buộc.
- Đạt GPA tích lũy tối thiểu 2.00/4.00.
- Không vi phạm pháp luật hoặc có án tích hình sự.
- Đáp ứng các quy định và yêu cầu khác của Nhà trường.

1. neg_distance=-0.6859 source=https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/

```text
- Có thể nộp đơn xin **Giấy xác nhận tốt nghiệp tạm thời** để phục vụ cho việc xin học hoặc xin visa
- Sau khi có **Quyết định công nhận tốt nghiệp chính thức**, sinh viên được cấp **Bằng tốt nghiệp tạm thời**
- **Bằng chính thức và bảng điểm cuối cùng** thường phát hành **sau khoảng một tháng**

## Hạng tốt nghiệp

VinUni phân loại bằng cử nhân dựa trên GPA tích lũy:

- **Xuất sắc:** 3.60 – 4.00
- **Giỏi:** 3.20 – 3.59
- **Khá:** 2.50 – 3.19
- **Trung bình:** 2.00 – 2.49

## Hội đồng xét tốt nghiệp

Hội đồng Xét tốt nghiệp do Hiệu trưởng chủ trì (hoặc người được ủy quyền), với sự tham gia của:
- Phó Hiệu trưởng Học thuật
- Phó Hiệu trưởng Vận hành Học thuật
- Viện trưởng / Phó viện trưởng / Giám đốc chương trình
- Đại diện Phòng Quản lý Đào tạo
- Đại diện Phòng Công tác sinh viên

Hội đồng đề xuất danh sách sinh viên đủ điều kiện tốt nghiệp để Hiệu trưởng ra quyết định chính thức.

## Chính sách liên quan

- Academic Regulations for Full-Time Undergraduate Programs – Chương V
- Procedure for Undergraduate Graduation Review and Degree Conferral at VinUniversity
- English Language Proficiency Requirements For Graduation At VinUniversity

## Thông tin hỗ trợ

- **Điện thoại:** +84 – 2471 089 779 (máy lẻ: 9004)
- **Văn phòng:** Phòng I114, Tầng 1, Tòa nhà I
- **Giờ làm việc:** Thứ Hai – Thứ Sáu | 08:30 – 17:30 (GMT+7)
```

2. neg_distance=-0.7289 source=https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/

```text
# Tốt nghiệp - Registrar VinUni

**Source:** https://registrar.vinuni.edu.vn/vi/hoc-thuat-dich-vu/tot-nghiep/

Trang này cung cấp thông tin về điều kiện xét tốt nghiệp, quy trình xét duyệt, phân loại bằng và các chính sách liên quan tại VinUni.

## Điều kiện xét tốt nghiệp

Để được công nhận tốt nghiệp và cấp bằng cử nhân tại VinUni, sinh viên cần đáp ứng tất cả các điều kiện sau:

- Hoàn thành số tín chỉ tối thiểu trong thời gian đào tạo quy định của chương trình
- Hoàn thành các yêu cầu về **Giáo dục Đại cương/VinCore** và **năng lực tiếng Anh**
- Hoàn tất toàn bộ các môn học bắt buộc của ngành đào tạo theo quy định của từng Khoa
- Xử lý toàn bộ điểm **I – Chưa hoàn thành** đối với các môn học bắt buộc
- Đạt **GPA tích lũy tối thiểu 2.00/4.00**
- Không vi phạm pháp luật hoặc có án tích hình sự cho đến thời điểm xét tốt nghiệp
- Đáp ứng các quy định và yêu cầu khác của Nhà trường

Nếu sinh viên không hoàn tất đủ điều kiện trong học kỳ dự kiến tốt nghiệp, cần nộp đơn lại vào đợt xét tiếp theo.

## Thời gian và quy trình xét tốt nghiệp

- **Nộp đơn tốt nghiệp:** khoảng **tháng 4** hàng năm
- **Lên kế hoạch học kỳ cuối:** ưu tiên hoàn thành các môn bắt buộc và dành thời gian cho đồ án tốt nghiệp hoặc luận văn
- **Xét tốt nghiệp:** thường diễn ra vào **tháng 8**
- **Cấp bằng:** bằng tốt nghiệp và bảng điểm chính thức thường phát hành vào **tháng 9**

## Sau khi đủ điều kiện tốt nghiệp

Khi sinh viên vượt qua vòng xét duyệt của Hội đồng Xét Tốt nghiệp:
```


### q5 with filter `{"topic": "campus_services"}`

- Agent answer: Sinh viên năm nhất bắt buộc phải sống trong ký túc xá của VinUni. 

Dịch vụ y tế nằm tại phòng I119, tầng 1 nhà I với hotline là (+84) 866 200 019. 

Dịch vụ tham vấn tâm lý cung cấp tại phòng I118, tầng 1, tòa nhà I với hotline là (+84) 868 900 016.

1. neg_distance=-0.8731 source=https://vinuni.edu.vn/vi/campus-services-vi/

```text
# Campus Services - VinUni

**Source:** https://vinuni.edu.vn/vi/campus-services-vi/

Chào mừng bạn đến với VinUniversity, nơi cuộc sống trong khuôn viên trường không chỉ là trải nghiệm học thuật mà còn là hành trình phát triển toàn diện. VinUni xây dựng một môi trường sống động và gắn kết, bắt đầu từ khu ký túc xá được thiết kế để khuyến khích sự tương tác và hợp tác.

Bên cạnh đó, nhà trường ưu tiên sự an lành của sinh viên thông qua các dịch vụ hỗ trợ toàn diện như y tế, tham vấn tâm lý và các hoạt động chăm sóc sức khỏe tinh thần.

## Cuộc sống ký túc xá

Tất cả **sinh viên năm nhất đều phải sống trong ký túc xá** của VinUni. Nhà trường nhấn mạnh rằng sống chung giúp sinh viên xây dựng các mối quan hệ xã hội, học hỏi lẫn nhau và tạo ra những gắn kết lâu dài.

## Vấn đề thường gặp

- **Khu phức hợp Thể thao** hoạt động từ **6:00 sáng đến 11:00 tối**
- Sinh viên có thể đăng ký cho người thân vào trường bằng đơn đăng ký tham quan
- Sinh viên có thể mang xe máy hoặc ô tô đến ký túc xá theo quy định
- Sinh viên năm nhất được phép về nhà hoặc ngủ ngoài ký túc xá nhưng phải thông báo cho Ban quản lý Ký túc xá
- Sinh viên có thể nhận hàng giao tại ký túc xá theo địa chỉ hướng dẫn của trường

## Dịch vụ Y tế

Dịch vụ y tế của VinUni hỗ trợ các vấn đề thường gặp như:
- Sơ cứu các vết thương không nghiêm trọng
- Cung cấp thuốc không kê đơn
- Tư vấn sức khỏe chung
- Tư vấn các biện pháp tránh thai và đánh giá nguy cơ mang thai
```

2. neg_distance=-0.9738 source=https://vinuni.edu.vn/vi/campus-services-vi/

```text
### Thông tin sử dụng
- **Không cần đặt hẹn**
- **Địa điểm:** phòng **I119**, tầng 1 nhà I
- **Email:** Clinic@vinuni.edu.vn
- **Hotline y tế:** **(+84) 866 200 019**

## Tham vấn tâm lý

Dịch vụ tham vấn tâm lý cung cấp không gian an toàn và bảo mật để trao đổi về:
- Căng thẳng
- Cảm giác trầm cảm hoặc lo âu
- Khó khăn trong các mối quan hệ
- Rối loạn ăn uống hoặc giấc ngủ
- Tự ti

### Thông tin liên hệ
- **Địa điểm:** phòng **I118**, tầng 1, tòa nhà I
- **Đặt lịch:** qua My Service trên trang Sinh viên Thành công
- **Email:** bewell@vinuni.edu.vn
- **Đường dây nóng:** **(+84) 868 900 016**

### Hỗ trợ đồng nghiệp
Nếu sinh viên ngần ngại khi nói chuyện với chuyên gia tư vấn, có thể tìm đến chương trình **Hỗ trợ đồng nghiệp**, nơi các sinh viên được đào tạo lắng nghe và hỗ trợ dưới sự giám sát của nhà tâm lý học chuyên nghiệp.

## Đời sống tinh thần

VinUni tổ chức nhiều hoạt động thúc đẩy sức khỏe tinh thần như:
- **Chăm sóc trong kỳ thi** với các gói hỗ trợ
- **Tuần lễ Sức khỏe Tâm thần**
- **Chuỗi Tăng cường Sức khỏe** với các chủ đề như chánh niệm, quản lý căng thẳng, thể dục và dinh dưỡng
- Các sự kiện cộng đồng và workshop chăm sóc sức khỏe
```

