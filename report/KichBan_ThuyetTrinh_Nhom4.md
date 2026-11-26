# KỊCH BẢN THUYẾT TRÌNH (1 NGƯỜI NÓI) — NHÓM 4
**Môn học:** Tính Toán Thông Minh (Lớp Sáng Thứ 5)  
**Đề tài:** Clonal Selection Algorithm for Function Optimization  
**Giảng viên hướng dẫn:** ThS. Huỳnh Minh Trí  
**Slide trình chiếu:** `report/Slide_TTTM_Nhom4_ClonalSelection.pptx` (12 slide — Thời lượng dự kiến: **10–12 phút**)  
**Hình thức:** 1 thành viên đại diện trình bày liền mạch từ Slide 1 đến Slide 12 (kết hợp mở Demo Dashboard 5 Tab trực tiếp sau Slide 10).

---

## 🎤 LỜI THOẠI CHI TIẾT TỪNG SLIDE

### 🔹 Slide 1 — Trang bìa *(~30 giây)*
> *"Em xin chào thầy Huỳnh Minh Trí và tất cả các bạn. Hôm nay, đại diện cho Nhóm 4 gồm 4 thành viên là Chế Văn Nam, Hồ Minh Khuyến, Nguyễn Thành Nhân và Lý Nguyễn, em xin trình bày đồ án môn Tính toán thông minh với chủ đề: **Ứng dụng Thuật toán Lựa chọn dòng vô tính (Clonal Selection Algorithm) trong bài toán tối ưu hóa hàm số**."*

### 🔹 Slide 2 — Đặt vấn đề & Mục tiêu *(~45 giây)*
> *"Trong thực tế và trí tuệ nhân tạo, bài toán tối ưu hóa hàm phi tuyến nhiều chiều rất khó giải bằng các phương pháp đạo hàm cổ điển vì dễ bị mắc kẹt ở các điểm cực tiểu địa phương.  
> Để giải quyết vấn đề này, Nhóm 4 chọn hướng tiếp cận thuộc nhánh Hệ miễn dịch nhân tạo (AIS) với thuật toán **CLONALG**, nâng cấp thêm cơ chế **Receptor Editing** nhằm duy trì đa dạng quần thể, và đem đối chứng trực tiếp với **Giải thuật Di truyền (GA)** qua thư viện PyGAD trên 30 lần chạy độc lập."*

### 🔹 Slide 3 — Cảm hứng sinh học & Ánh xạ tính toán *(~1 phút)*
> *"Thuật toán CLONALG lấy cảm hứng trực tiếp từ thuyết lựa chọn dòng vô tính của Burnet năm 1959: khi mầm bệnh (kháng nguyên) xâm nhập, cơ thể chỉ kích hoạt nhân bản mạnh những tế bào lympho B (kháng thể) nhận diện mầm bệnh tốt nhất.  
> Khi ánh xạ sang bài toán máy tính: hàm mục tiêu $f(x)$ đóng vai trò là kháng nguyên; mỗi vector tọa độ 5 chiều là một kháng thể; và giá trị lỗi Fitness càng gần 0 thì ái lực càng cao.  
> Trong toàn bộ thử nghiệm, nhóm thiết lập quần thể gồm **100 kháng thể**, tiến hóa qua **200 thế hệ** trong không gian **5 chiều** trên đoạn $[-5.12, 5.12]$."*

### 🔹 Slide 4 — Mô hình toán học CLONALG *(~1 phút 15 giây)*
> *"Về mặt toán học, lõi thuật toán CLONALG của nhóm gồm 3 cơ chế chính lặp qua mỗi thế hệ:  
> - Thứ nhất là **Chọn lọc và Nhân bản**: sắp xếp quần thể theo điểm lỗi tăng dần, chỉ chọn **top 50% kháng thể tốt nhất** để nhân bản với số lượng bản sao tỷ lệ nghịch theo thứ hạng — cá thể đứng đầu được nhân nhiều nhất (50 bản sao), tổng cộng 207 bản sao mỗi thế hệ.  
> - Thứ hai là **Siêu đột biến thích ứng (Hypermutation)**: dùng phân phối chuẩn Gaussian với độ lệch chuẩn $\sigma$ tỷ lệ thuận theo mức lỗi chuẩn hóa. Nhờ vậy, kháng thể tốt đột biến rất nhẹ để tinh chỉnh cục bộ, còn kháng thể kém đột biến mạnh để nhảy sang vùng tìm kiếm mới.  
> - Thứ ba là **Receptor Editing**: sau bước chọn lọc giữ lại top 100 cá thể tốt nhất (bảo toàn Elitism), nhóm chủ động thay thế 10% cá thể tệ nhất bằng các cá thể ngẫu nhiên mới để chống kẹt cực tiểu cục bộ."*

### 🔹 Slide 5 — Sơ đồ luồng thuật toán (Workflow) *(~50 giây)*
> *"Trên màn hình là sơ đồ luồng chạy thực tế của hệ thống: các toán tử lõi được cài đặt trong file `src/clonal_selection.py` và vòng lặp tiến hóa 200 thế hệ kèm theo dõi `Best Solution` được điều phối trong `src/main.py`.  
> Luồng xử lý đi tuần tự từ Khởi tạo ngẫu nhiên $\rightarrow$ Đánh giá Affinity $\rightarrow$ Chọn top 50% & Clone $\rightarrow$ Hypermutation $\rightarrow$ Đánh giá lại & Chọn lọc sinh tồn $\rightarrow$ Receptor Editing $\rightarrow$ Lưu nghiệm tốt nhất và lặp đủ 200 thế hệ."*

### 🔹 Slide 6 — Hai hàm kiểm chuẩn Benchmark *(~50 giây)*
> *"Để kiểm chứng đầy đủ điểm mạnh và giới hạn của thuật toán, nhóm thử nghiệm trên cả 2 hàm chuẩn theo gợi ý đề tài ở không gian 5 chiều:  
> - Bên trái là **hàm Sphere** — dạng chảo trơn nhẵn, chỉ có duy nhất một cực tiểu toàn cục tại gốc tọa độ `0`. Hàm này dùng để đo tốc độ và độ sâu hội tụ.  
> - Bên phải là **hàm Rastrigin** — cộng thêm sóng điều hòa cosin tạo ra tới **$11^5 = 161.051$ hố cực tiểu cục bộ**. Đây là bài kiểm tra rất khắc nghiệt để đo khả năng thoát bẫy."*

### 🔹 Slide 7 — Kiến trúc mã nguồn & Thiết lập GA *(~50 giây)*
> *"Về mặt kỹ thuật, nhóm tổ chức mã nguồn Python sạch sẽ thành 6 module trong thư mục `src/`: `benchmark_functions.py`, `clonal_selection.py`, `ga_comparison.py` (dùng PyGAD), `statistics.py`, `main.py` và `visualization.py` — trong đó `visualization.py` được xây dựng thành **Dashboard 5 Tab** tích hợp `Tkinter` và `Matplotlib` giúp chuyển qua lại giữa các đồ thị, xoay 3D bằng chuột và chạy thống kê trực tiếp trên một cửa sổ.  
> Để đối chứng công bằng, GA cũng chạy với **100 cá thể** và **200 thế hệ**, chọn 50% cá thể lai ghép (Crossover) và 20% đột biến gen. Riêng CLONALG dùng `mutation_rate=0.5` cho Sphere để tinh chỉnh sâu và `3.0` cho Rastrigin để tăng biên độ nhảy vượt bẫy."*

### 🔹 Slide 8 — Kết quả 1: Hội tụ trên hàm Sphere *(~50 giây)*
> *"Đây là biểu đồ hội tụ trên hàm Sphere vẽ theo thang logarit. Đường màu xanh của **Clonal Selection** lao dốc rất mạnh xuống mức khoảng $2 \times 10^{-4}$ ngay trong 20 thế hệ đầu, sau đó tiếp tục tinh chỉnh ở các thế hệ ~35 và ~65 để đạt sai số cuối cùng `9.84e-05` với tọa độ nghiệm rất sát gốc `[0, 0, 0, 0, 0]`.  
> Trong khi đó, đường cam nét đứt của **GA** dừng ở mức `2.37e-03`. Điều này chứng minh trên địa hình đơn đỉnh, cơ chế nhân bản và đột biến cục bộ của CLONALG vượt trội rõ rệt so với GA."*

### 🔹 Slide 9 — Kết quả 2: Hội tụ trên hàm Rastrigin *(~1 phút)*
> *"Chuyển sang bài toán đa đỉnh Rastrigin, trong 50 vòng đầu CLONALG giảm lỗi rất nhanh với các bước nhảy bậc thang nhờ cơ chế Receptor Editing.  
> Tuy nhiên từ vòng 50 trở đi, đường xanh đi ngang ở mức `6.3349`. Khi kiểm tra tọa độ nghiệm tốt nhất (`[-0.0013, -1.0256, -1.0158, 1.9686, 0.0038]`), ta thấy thuật toán bị hút vào hố cực tiểu cục bộ gần điểm lưới nguyên `[0, -1, -1, 2, 0]` (nơi tổng bình phương bằng 6).  
> Ngược lại, GA nhờ có **toán tử lai ghép (Crossover)** kết hợp các tọa độ tốt từ nhiều cá thể ở xa nhau nên thoát bẫy tốt hơn và đạt `0.4288`."*

### 🔹 Slide 10 — Thống kê định lượng qua 30 lần chạy *(~1 phút)*
> *"Vì thuật toán tối ưu ngẫu nhiên thay đổi giữa các lần chạy, nhóm viết `src/statistics.py` chạy kiểm định độc lập **30 lần**.  
> Bên trái là ảnh kết quả chạy thực tế trên Terminal, bên phải là biểu đồ hộp Boxplot. Số liệu thống kê khẳng định:  
> - Trên **Sphere**: CLONALG đạt trung bình `4.24e-05`, **chính xác gấp 34,1 lần** và **chạy nhanh hơn 51,3%** so với GA (`0,70s` so với `1,44s`).  
> - Trên **Rastrigin**: CLONALG vẫn **nhanh hơn 35,5%** (`1,03s` so với `1,59s`), còn GA đạt sai số trung bình tốt hơn (`0,19` so với `4,52`)."*

*(Mở demo trực tiếp nếu thầy yêu cầu — ~30 giây)*:
> *"Thưa thầy, sau đây em xin phép chạy nhanh lệnh `python src/main.py` để minh họa trực tiếp cửa sổ Dashboard 5 Tab gồm hội tụ từng hàm, so sánh song song, xoay mô hình 3D bằng chuột và bảng thống kê nhiều lần ạ."*

### 🔹 Slide 11 & 12 — Thảo luận, Kết luận & Kết thúc *(~50 giây)*
> *"Từ kết quả thực nghiệm, nhóm rút ra bài học cốt lõi gắn với **Định lý No Free Lunch**: không có thuật toán nào thắng tuyệt đối trên mọi bài toán — CLONALG mạnh về **khai thác cục bộ (Exploitation)**, còn GA mạnh về **khám phá toàn cục (Exploration)** nhờ lai ghép.  
> Cơ chế Receptor Editing đóng vai trò then chốt giúp CLONALG không bị đông cứng sớm. Hướng phát triển tiếp theo của nhóm là xây dựng thuật toán lai **Hybrid CLONALG-GA** và giảm dần tỷ lệ đột biến thích ứng theo thế hệ.  
> Phần trình bày của Nhóm 4 đến đây là hết. Em xin cảm ơn thầy Huỳnh Minh Trí và các bạn đã lắng nghe, rất mong nhận được góp ý và câu hỏi của thầy ạ!"*

---

## 💡 BỘ CÂU HỎI VẤN ĐÁP DỰ ĐOÁN (Q&A) & CÁCH TRẢ LỜI

1. **Thầy hỏi: *"Tại sao trên Rastrigin thuật toán chính của nhóm (CLONALG) lại cho sai số lớn hơn GA? Có phải code bị sai không?"***
   - **Trả lời:** *"Dạ không phải do code sai ạ. Bằng chứng là cùng bộ code đó, trên hàm Sphere thuật toán CLONALG thắng GA tới 34,1 lần. Lý do trên Rastrigin là bản chất toán học: CLONALG thuần túy chỉ dùng đột biến (Mutation) mà không có toán tử lai ghép (Crossover). Trong không gian 5 chiều có 161.051 cực tiểu cục bộ, đột biến quanh một điểm khó nhảy cùng lúc nhiều chiều để sang thung lũng sâu hơn, đúng với Định lý No Free Lunch."*

2. **Thầy hỏi: *"Tại sao ở đồ thị hội tụ hai đường xanh và cam lại xuất phát ở hai điểm khác nhau tại iteration 0?"***
   - **Trả lời:** *"Dạ vì cả hai thuật toán đều khởi tạo ngẫu nhiên 100 cá thể độc lập (Random Initialization), và điểm vẽ đầu tiên là kết quả ngay sau thế hệ đầu tiên. Nên cá thể tốt nhất ban đầu của hai quần thể hoàn toàn có thể khác nhau tùy độ ngẫu nhiên từng lần chạy."*

3. **Thầy hỏi: *"Nếu bỏ Receptor Editing đi thì điều gì xảy ra?"***
   - **Trả lời:** *"Dạ nếu bỏ Receptor Editing, sau khoảng 20–30 thế hệ toàn bộ 100 kháng thể sẽ tụ hết về một hố cực tiểu cục bộ duy nhất, mất hoàn toàn tính đa dạng và đường hội tụ sẽ nằm ngang ở mức lỗi rất cao trên Rastrigin. Việc thay 10% cá thể tệ nhất bằng cá thể ngẫu nhiên mới giúp thuật toán vẫn giữ nguyên cá thể đứng đầu (Elitism) nhưng có cơ hội nhảy sang vùng đất mới."*

4. **Thầy hỏi: *"Vì sao dùng `mutation_rate=0.5` cho Sphere mà lại dùng `3.0` cho Rastrigin?"***
   - **Trả lời:** *"Dạ vì hàm Sphere bề mặt trơn láng, chỉ cần bước đột biến nhỏ (`0.5`) để tinh chỉnh thật mịn sát về 0. Còn hàm Rastrigin có khoảng cách giữa các hố cực tiểu cục bộ là 1 đơn vị (`cos(2πx)`), nên phải tăng `mutation_rate` lên `3.0` để các kháng thể kém có đủ biên độ nhảy vượt qua đỉnh núi sang hố khác."*

5. **Thầy hỏi: *"Dự án này dùng bộ dữ liệu nào, kích thước dữ liệu bao nhiêu?"***
   - **Trả lời:** *"Dạ bài toán Function Optimization không dùng tập dữ liệu tĩnh CSV hay hình ảnh như bài toán phân loại, mà sinh dữ liệu quần thể động theo phân phối đều trong không gian tìm kiếm liên tục 5 chiều $[-5.12, 5.12]^5$. Mỗi lần chạy gồm 100 cá thể $\times$ 5 chiều tiến hóa qua 200 thế hệ, kiểm định lặp lại 30 lần độc lập cho mỗi hàm."*
