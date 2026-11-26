# TỔNG HỢP THÔNG TIN DỰ ÁN — NHÓM 4

Tài liệu tóm tắt toàn bộ thông tin kỹ thuật của đồ án để trả lời nhanh các câu hỏi về thuật toán, dữ liệu, thư viện và công cụ hỗ trợ.

---

## 1. Thông tin chung
- **Môn học:** Tính Toán Thông Minh (Computational Intelligence) — Lớp Sáng Thứ 5
- **Chủ đề:** Clonal Selection Algorithm for Function Optimization

---

## 2. Các thuật toán sử dụng trong dự án

### 2.1. Thuật toán chính: Clonal Selection Algorithm (CLONALG — Hệ miễn dịch nhân tạo)
Cài đặt thủ công bằng NumPy trong `src/clonal_selection.py`, gồm các bước lặp theo thế hệ:
1. **Khởi tạo (`init_population`):** Sinh ngẫu nhiên `100` kháng thể (vector 5 chiều) theo phân phối đều trong `[-5.12, 5.12]`.
2. **Đánh giá ái lực (`evaluate_fitness`):** Chấm điểm bằng hàm mục tiêu (điểm lỗi càng gần `0` càng tốt).
3. **Chọn lọc & Nhân bản (`clone`):** Sắp xếp tăng dần theo điểm lỗi, chọn **top 50%** (`50` cá thể tốt nhất) để nhân bản theo công thức:
   $$C_k = \max\left(1, \left\lfloor \frac{0.5 \times 100}{k + 1} \right\rfloor\right)$$
   - Cá thể hạng 1 (`k=0`) tạo `50` bản sao, hạng 2 tạo `25` bản sao,... tổng cộng **`207` bản sao/thế hệ**.
4. **Siêu đột biến thích ứng (`mutate`):** Đột biến Gaussian $\mathcal{N}(0, \sigma_i^2)$ với $\sigma_i = \eta \cdot (\alpha_i + 0.05)$ và ép biên bằng `np.clip`:
   - `mutation_rate = 0.5` cho bài toán đơn đỉnh **Sphere**.
   - `mutation_rate = 3.0` cho bài toán đa đỉnh **Rastrigin**.
5. **Chọn lọc sinh tồn (`select`):** Gộp `100` cá thể cũ + `207` bản sao đột biến = `307` cá thể, giữ lại `100` cá thể tốt nhất.
6. **Chỉnh sửa thụ thể (`receptor_editing` — cải tiến):** Loại bỏ `10%` (`10` cá thể) tệ nhất ở cuối bảng và thay bằng `10` cá thể mới sinh ngẫu nhiên hoàn toàn, giúp duy trì đa dạng và chống kẹt cực tiểu cục bộ.

### 2.2. Thuật toán đối chứng: Genetic Algorithm (GA — Giải thuật Di truyền)
Cài đặt bằng thư viện **PyGAD** trong `src/ga_comparison.py`, dùng làm chuẩn so sánh:
- Số thế hệ (`num_generations`): `200`
- Kích thước quần thể (`sol_per_pop`): `100`
- Số gen/chiều (`num_genes`): `5`
- Số cá thể tham gia lai ghép (`num_parents_mating`): `50` (50% quần thể)
- Tỷ lệ đột biến gen (`mutation_percent_genes`): `20%`
- Hàm thích nghi cho PyGAD: $\text{fitness} = \frac{1}{\text{error} + 10^{-8}}$ (vì PyGAD mặc định tối đa hóa điểm).

---

## 3. Dữ liệu của dự án (Có bao nhiêu dữ liệu?)
**Điểm đặc trưng:** Đề tài **Tối ưu hóa hàm số (Function Optimization)** **không sử dụng tập dữ liệu tĩnh** (như file CSV, bảng dữ liệu hay ảnh mẫu của bài toán phân loại), mà sử dụng **dữ liệu sinh động (Dynamic Synthetic Population)** trên không gian liên tục:

| Thành phần dữ liệu | Quy mô / Kích thước thực tế | Ghi chú |
| :--- | :--- | :--- |
| **Không gian tìm kiếm** | `5` chiều ($D = 5$), miền $[-5.12, 5.12]^5$ | Số thực dấu phẩy động (`float64`) |
| **Bài toán kiểm chuẩn (Benchmark)** | `2` hàm toán học (`Sphere`, `Rastrigin`) | Sphere: `1` cực tiểu; Rastrigin: $11^5 = \mathbf{161.051}$ cực tiểu cục bộ |
| **Quần thể mỗi thế hệ** | `100 × 5` (`500` giá trị số thực/thế hệ) | Sinh ngẫu nhiên đều khi khởi tạo |
| **Tập bản sao CLONALG mỗi thế hệ** | `207 × 5` bản sao đột biến | Gộp thành `307` cá thể trước bước chọn lọc |
| **Số lượt đánh giá hàm / 1 lần chạy CS** | `61.500` lượt (`100 + 200 × (207 + 100)`) | Qua `200` thế hệ tiến hóa |
| **Kiểm định thống kê (`statistics.py`)** | `30` lần chạy độc lập $\times$ `2` hàm $\times$ `2` thuật toán = **`120` lần chạy** | Riêng CS thực hiện `1.845.000` lượt đánh giá/hàm |
| **Lưới vẽ không gian 3D (Tab 4 Dashboard)** | Lưới `60 × 60 = 3.600` điểm tọa độ / mỗi hàm | Phục vụ trực quan hóa và xoay mô hình 3D |

---

## 4. Công nghệ, thư viện và công cụ hỗ trợ

### 4.1. Thư viện Python bên ngoài (`requirements.txt`)
| Thư viện | Mục đích sử dụng trong dự án |
| :--- | :--- |
| **NumPy** | Tạo ma trận quần thể ngẫu nhiên, tính toán vector hóa hàm Sphere/Rastrigin, sắp xếp, đột biến phân phối chuẩn Gaussian và thống kê (`min`, `max`, `mean`, `std`). |
| **PyGAD** | Cài đặt sẵn thuật toán Di truyền (GA) chuẩn để đối chứng công bằng với CLONALG. |
| **Matplotlib** | Vẽ đồ thị hội tụ (thang tuyến tính & thang logarit), đồ thị bề mặt 3D (`projection='3d'`) và biểu đồ hộp `Boxplot`. |
| **tqdm** | Hiển thị thanh tiến trình (progress bar) khi chạy 200 thế hệ hoặc 30 lần kiểm định thống kê. |

### 4.2. Thư viện chuẩn có sẵn của Python (không cần cài thêm)
- **`tkinter` & `tkinter.ttk`:** Xây dựng giao diện **Dashboard 5 Tab** (`Notebook`, `Treeview`, `Progressbar`, `Spinbox`) tích hợp với `FigureCanvasTkAgg` và `NavigationToolbar2Tk` của Matplotlib.
- **`threading`:** Chạy tính toán thống kê 30 lần và chạy lại thử nghiệm trên luồng nền (background thread) để giao diện Dashboard không bị đơ/treo.
- **`time` & `os`:** Đo thời gian thực thi trung bình (giây) và quản lý đường dẫn lưu ảnh.

### 4.3. Công cụ hỗ trợ phát triển & báo cáo
- **Git & GitHub:** Quản lý mã nguồn phân tán, làm việc theo nhánh và hợp nhất về `main`.
- **Python Virtual Environment (`.venv`):** Cô lập môi trường và phiên bản thư viện của dự án.
- **Tài liệu báo cáo & trình chiếu:** `Microsoft Word` / `PowerPoint` (`BaoCao_TTTM_Nhom4_HoanChinh.docx`, `Slide_TTTM_Nhom4_ClonalSelection.pptx`).

---

## 5. Tóm tắt kiến trúc mã nguồn (`src/`) & Kết quả chính
- `src/benchmark_functions.py`: Định nghĩa hàm `sphere(x)` và `rastrigin(x, A=10)`.
- `src/clonal_selection.py`: Lõi CLONALG (`init_population`, `evaluate_fitness`, `clone`, `mutate`, `select`, `receptor_editing`).
- `src/ga_comparison.py`: Chạy GA bằng `pygad`, trả về lịch sử hội tụ và `best_solution`.
- `src/visualization.py`: `plot_convergence()` và `show_dashboard()` (cửa sổ 5 Tab tương tác).
- `src/statistics.py`: Kiểm định Monte Carlo `30` lần độc lập cho cả 2 hàm.
- `src/main.py`: Điểm khởi chạy chính (`python src/main.py`), chạy cả Sphere & Rastrigin rồi mở Dashboard 5 Tab.

**Kết quả đối chiếu 30 lần chạy (`statistics.py`):**
- **Sphere:** CS đạt Mean = `4.2400e-05` (**chính xác gấp 34,1 lần**, chạy nhanh hơn **51,3%** so với GA `1.4449e-03`).
- **Rastrigin:** CS chạy nhanh hơn **35,5%** (`1.0252s` vs `1.5889s`), nhưng GA cho sai số Mean thấp hơn (`0.1856` vs `4.5202`) nhờ toán tử lai ghép Crossover vượt bẫy đa cực trị tốt hơn (minh họa Định lý *No Free Lunch*).
