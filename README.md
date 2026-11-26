<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Numpy-777BB4?style=for-the-badge&logo=numpy&logoColor=white" alt="Numpy" />
  <img src="https://img.shields.io/badge/PyGAD-4B8BBE?style=for-the-badge&logo=python&logoColor=white" alt="PyGAD" />
  <img src="https://img.shields.io/badge/Matplotlib-11557c?style=for-the-badge&logo=python&logoColor=white" alt="Matplotlib" />
</p>

# Đồ án môn học: Tính Toán Thông Minh (Computational Intelligence)
### Chủ đề: Clonal Selection Algorithm for Function Optimization

**👥 Nhóm thực hiện (Nhóm 4 - Lớp Sáng Thứ 5):**
- **Chế Văn Nam** (MSSV: `3124410217`)
- **Hồ Minh Khuyến** (MSSV: `3124410168`)
- **Nguyễn Thành Nhân** (MSSV: `3124410249`)
- **Lý Nguyễn** (MSSV: `3124410241`)

**👨‍🏫 Giảng viên hướng dẫn:** Huỳnh Minh Trí

## 📝 Giới thiệu đề tài
Đề tài áp dụng **Thuật toán lựa chọn dòng vô tính (Clonal Selection Algorithm)** để giải quyết bài toán tối ưu hóa (tìm Min/Max) trên các hàm chuẩn (benchmark functions) như hàm **Sphere** và **Rastrigin**.

### 💡 Ý tưởng cốt lõi (Lấy cảm hứng từ đâu?)
Thuật toán bắt chước cách cơ thể con người phản ứng khi bị nhiễm bệnh:
* Khi có virus (Bài toán khó) xâm nhập, cơ thể tạo ra rất nhiều **Kháng thể** (Các phương án giải quyết ngẫu nhiên). 
* Cơ thể sẽ đánh giá xem kháng thể nào diệt virus tốt nhất (Độ thích nghi/Fitness cao). 
* Kháng thể tốt đó sẽ được giữ lại, **nhân bản (Cloning)** ra rất nhiều bản sao. Trong quá trình nhân bản, có xảy ra sự **đột biến (Mutation)** ngẫu nhiên để dò dẫm, tạo ra các thế hệ kháng thể sau xịn hơn thế hệ trước.

### 🔄 Mô hình luồng chạy (Workflow)
Sơ đồ dưới đây mô tả chính xác cách thuật toán hoạt động qua mỗi thế hệ:

```mermaid
graph TD
    A[Bắt đầu: Khởi tạo ngẫu nhiên quần thể Kháng thể] --> B[Đánh giá điểm số Fitness]
    B --> C[Sắp xếp & Lựa chọn cá thể tốt nhất]
    C --> D[Nhân bản - Cloning <br> Tỷ lệ nghịch với điểm lỗi]
    D --> E[Đột biến - Hypermutation <br> Tốt đột biến ít, Dở đột biến nhiều]
    E --> F[Đánh giá lại điểm số cho các bản sao]
    F --> G[Chọn lọc sinh tồn - Survival Selection <br> Giữ lại cá thể mạnh nhất]
    G --> H[Receptor Editing <br> Loại bỏ 10% kém nhất, thay bằng 10% mới tinh]
    H --> I{Đạt số thế hệ tối đa?}
    I -- Chưa đạt --> B
    I -- Đã đạt --> J[Kết thúc: Trả về kháng thể xuất sắc nhất]
    
    classDef process fill:#11557c,stroke:#fff,stroke-width:2px,color:#fff,font-weight:bold;
    classDef decision fill:#f37626,stroke:#fff,stroke-width:2px,color:#fff,font-weight:bold;
    classDef startend fill:#28a745,stroke:#fff,stroke-width:2px,color:#fff,font-weight:bold;
    
    class A,J startend;
    class I decision;
    class B,C,D,E,F,G,H process;
```

### ⚙️ Áp dụng vào Máy tính (Tối ưu hóa Toán học)
Trong máy tính, chúng ta không có virus thật, mà thay vào đó là **Bài toán Tối ưu hóa**.
* Bạn hãy tưởng tượng mình đang đứng trên một dãy núi khổng lồ, sương mù mù mịt. Nhiệm vụ của bạn là phải tìm ra **thung lũng thấp nhất** (Giá trị Min của hàm số toán học Sphere hoặc Rastrigin).
* Thuật toán sẽ thả ngẫu nhiên 100 người lính (100 kháng thể) xuống dãy núi. Nó sẽ chọn ra những người đang đứng ở vị trí thấp nhất, nhân bản họ lên, và cho họ bước ngẫu nhiên (đột biến) để dò đường tiếp. 
* **[MỚI CẬP NHẬT] Cơ chế Receptor Editing (Chỉnh sửa thụ thể):** Nếu cứ đi dò dẫm, quân của bạn rất dễ bị kẹt ở một cái hố nhỏ (Local Minima) mà tưởng đó là đáy sâu nhất. Vì vậy, ở mỗi thế hệ, thuật toán sẽ "sa thải" 10% lính kém nhất và thả ngẫu nhiên 10% lính mới tinh xuống các vị trí ngẫu nhiên trên bản đồ. Nhờ vậy, quần thể luôn có sự đột phá mới để nhảy ra khỏi các hố bẫy ảo (như ở hàm Rastrigin).
* Cứ lặp đi lặp lại 100-500 vòng lặp (Thế hệ/Generations), đội quân của bạn chắc chắn sẽ "đổ dồn" về đúng cái đáy thấp nhất của dãy núi.

## 🚀 Các công cụ sử dụng
- **Ngôn ngữ:** Python
- **Thư viện Thuật toán:** NumPy, PyGAD (so sánh GA)
- **Thư viện Trực quan hóa:** Matplotlib, tqdm

## 📂 Cấu trúc thư mục
- `src/`: Thư mục chứa toàn bộ Source Code của đồ án.
  - `benchmark_functions.py`: Chứa các hàm toán học mục tiêu (Sphere, Rastrigin).
  - `clonal_selection.py`: Cấu trúc cốt lõi của thuật toán Clonal Selection (kèm chọn lọc top 50% nhân bản & Receptor Editing).
  - `ga_comparison.py`: Code thuật toán Di truyền (PyGAD).
  - `visualization.py`: Code vẽ đồ thị trực quan (Matplotlib).
  - `statistics.py`: File phân tích và thống kê kết quả chạy 30 lần độc lập cho cả Sphere và Rastrigin.
  - `main.py`: File chạy chính (theo dõi Best Solution, Convergence và vẽ đồ thị cả 2 hàm).
- `report/`: Tài liệu báo cáo, slide thuyết trình và kịch bản nộp đồ án.
  - `BaoCao_TTTM_Nhom4_HoanChinh.docx`: Báo cáo đồ án Word hoàn chỉnh (đã nhúng sẵn đầy đủ biểu đồ và sơ đồ).
  - `Slide_TTTM_Nhom4_ClonalSelection.pptx`: Slide trình chiếu PowerPoint 12 trang (đã nhúng sẵn hình ảnh và Speaker Notes).
  - `KichBan_ThuyetTrinh_Nhom4.md`: Kịch bản thuyết trình liền mạch (1 người nói) và bộ câu hỏi Q&A.
  - `ThongTin_DuAn_Nhom4.md`: Bảng tổng hợp thông tin dự án (thuật toán, quy mô dữ liệu, thư viện và công cụ hỗ trợ).
- `WORKFLOW.md`: Quy trình phối hợp và phân công trong nhóm.
- `requirements.txt`: Danh sách các thư viện cần thiết.
- `README.md`: File giới thiệu tổng quan đồ án (đang xem).

## 🛠️ Hướng dẫn cài đặt & Chạy chương trình

### 1. Yêu cầu môi trường
- Đã cài đặt **Python 3.9 trở lên** (`python --version`).

### 2. Tải mã nguồn & Tạo môi trường ảo (khuyên dùng)
1. Clone repository về máy và di chuyển vào thư mục dự án:
   ```bash
   git clone https://github.com/vannam52/clonal-selection-optimization-TTTM-.git
   cd clonal-selection-optimization-TTTM-
   ```
2. Tạo và kích hoạt môi trường ảo `.venv`:
   - **Trên Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **Trên macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
3. Cài đặt toàn bộ thư viện cần thiết (`numpy`, `matplotlib`, `pygad`, `tqdm`):
   ```bash
   pip install -r requirements.txt
   ```

### 3. Chạy chương trình chính (Giao diện Dashboard 5 Tab trực quan)
```bash
python src/main.py
```
- Chương trình chạy tuần tự 2 bài toán **Sphere** (`mutation_rate=0.5`) và **Rastrigin** (`mutation_rate=3.0`) qua `200` thế hệ với `100` cá thể, in **Best Fitness** và **Best Solution (tọa độ $\mathbf{x}^*$)** ra Terminal.
- Sau đó mở **1 cửa sổ Dashboard gồm 5 Tab** để chuyển qua lại trực tiếp:
  1. **Hội tụ Sphere** (thang logarit + thông số nghiệm tối ưu).
  2. **Hội tụ Rastrigin** (kèm thông số nghiệm tối ưu).
  3. **So sánh song song** 2 bài toán trên cùng một khung nhìn.
  4. **Không gian 3D Benchmark** (kéo chuột xoay trực tiếp mô hình 3D của Sphere và Rastrigin).
  5. **Thống kê nhiều lần** (chọn số lần chạy, bấm nút để xem bảng `Best/Worst/Mean/Std/Time` và biểu đồ Boxplot ngay trên giao diện).

### 4. Chạy kiểm định thống kê 30 lần độc lập
```bash
python src/statistics.py
```
- Chạy độc lập **30 lần** (Monte Carlo runs) cho cả 2 hàm `Sphere` và `Rastrigin` (không bật đồ thị).
- Xuất bảng tổng hợp so sánh **Best**, **Worst**, **Mean**, **Độ lệch chuẩn (Std Dev)** và **Thời gian chạy trung bình/lần** giữa Clonal Selection và Genetic Algorithm.

## 📚 Tài liệu tham khảo
1. **Hướng dẫn DataCamp về Artificial Immune System với phần Clonal Selection trong Python:** 
   [https://www.datacamp.com/tutorial/artificial-immune-system](https://www.datacamp.com/tutorial/artificial-immune-system)
2. **Repo GitHub triển khai Clonal Selection Algorithm bằng Python và Jupyter:** 
   [https://github.com/christianrfg/clonalg](https://github.com/christianrfg/clonalg)