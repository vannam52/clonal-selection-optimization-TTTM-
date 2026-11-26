import threading
import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk


def _draw_convergence_ax(ax, cs_history, ga_history, func_name, title=None):
    """Vẽ đường cong hội tụ CS vs GA lên một Axes Matplotlib dùng chung."""
    ax.clear()
    ax.plot(cs_history, label="Clonal Selection (Hệ miễn dịch)", color="#1f77b4", linewidth=2.2)
    if ga_history is not None:
        ax.plot(ga_history, label="Genetic Algorithm (Di truyền)", color="#ff7f0e", linestyle="--", linewidth=2.2)

    if func_name.lower() == "sphere":
        ax.set_yscale("log")
        ylabel = "Giá trị Fitness (Thang Log, gần 0 càng tốt)"
    else:
        ylabel = "Giá trị Fitness (Càng gần 0 càng tốt)"

    ax.set_title(title or f"So sánh tốc độ hội tụ: CS vs GA (Bài toán: {func_name})", fontsize=13, fontweight="bold")
    ax.set_xlabel("Thế hệ tiến hóa (Iterations)", fontsize=10.5)
    ax.set_ylabel(ylabel, fontsize=10.5)
    ax.grid(True, linestyle=":", alpha=0.7)
    ax.legend(loc="upper right", fontsize=10)


def plot_convergence(cs_history, ga_history=None, func_name="Benchmark", save_path=None, show=True):
    """Vẽ đồ thị đơn lẻ cho một bài toán benchmark."""
    fig, ax = plt.subplots(figsize=(10, 6))
    _draw_convergence_ax(ax, cs_history, ga_history, func_name)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=300)
    if show:
        plt.show()
    else:
        plt.close(fig)


def _format_summary(res):
    cs_sol = np.array2string(np.asarray(res["cs_best_solution"]), precision=4, suppress_small=True)
    ga_sol = np.array2string(np.asarray(res["ga_best_solution"]), precision=4, suppress_small=True)
    return (
        f"• Clonal Selection (mutation_rate={res['mutation_rate']}):  "
        f"Best Fitness = {res['cs_best_fitness']:.6e}  |  Best Solution = {cs_sol}\n"
        f"• Genetic Algorithm (PyGAD):                    "
        f"Best Fitness = {res['ga_best_fitness']:.6e}  |  Best Solution = {ga_sol}"
    )


def _embed_figure(parent, fig):
    """Nhúng Figure Matplotlib kèm thanh công cụ Zoom/Pan/Save vào Frame Tkinter."""
    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    toolbar = NavigationToolbar2Tk(canvas, parent, pack_toolbar=False)
    toolbar.update()
    toolbar.pack(side=tk.TOP, fill=tk.X)
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)
    return canvas


def show_dashboard(results, stats_runner=None, rerun_callback=None, auto_close_ms=None):
    """
    Mở cửa sổ Dashboard 1 khung gồm 5 Tab trực quan cho môn Tính Toán Thông Minh:
      Tab 1: Hội tụ Sphere
      Tab 2: Hội tụ Rastrigin
      Tab 3: So sánh song song (No Free Lunch)
      Tab 4: Không gian 3D Benchmark (xoay trực tiếp bằng chuột)
      Tab 5: Thống kê nhiều lần (bấm nút mới chạy, kèm Boxplot & bảng số liệu)
    """
    root = tk.Tk()
    root.title("Clonal Selection Algorithm — Dashboard Trực Quan (Nhóm 4)")
    root.geometry("1220x780")
    root.minsize(980, 660)

    # Thanh tiêu đề phía trên
    header = ttk.Frame(root, padding=(12, 8))
    header.pack(side=tk.TOP, fill=tk.X)
    ttk.Label(
        header,
        text="Đồ án Tính Toán Thông Minh (Nhóm 4) — Clonal Selection vs Genetic Algorithm",
        font=("Segoe UI", 12, "bold"),
    ).pack(side=tk.LEFT)

    state = {"results": list(results), "running": False}
    rerun_btn = None
    header_status = ttk.Label(header, text="", foreground="#1f77b4", font=("Segoe UI", 9))
    header_status.pack(side=tk.RIGHT, padx=(0, 8))

    notebook = ttk.Notebook(root)
    notebook.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

    # --- TAB 1 & TAB 2: Đồ thị từng hàm + Thông số Best Solution ---
    single_tabs = []
    for res in state["results"]:
        tab = ttk.Frame(notebook, padding=6)
        notebook.add(tab, text=f"  Hội tụ {res['func_name']}  ")

        fig = Figure(figsize=(9.5, 5.2), dpi=100)
        ax = fig.add_subplot(111)
        _draw_convergence_ax(ax, res["cs_history"], res["ga_history"], res["func_name"])
        fig.tight_layout()

        plot_frame = ttk.Frame(tab)
        plot_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        canvas = _embed_figure(plot_frame, fig)

        summary_var = tk.StringVar(value=_format_summary(res))
        info_box = ttk.LabelFrame(tab, text="Kết quả tối ưu tìm được (Best Fitness & Best Solution)", padding=(10, 6))
        info_box.pack(side=tk.BOTTOM, fill=tk.X, pady=(6, 0))
        ttk.Label(info_box, textvariable=summary_var, font=("Consolas", 10), justify=tk.LEFT).pack(anchor=tk.W)

        single_tabs.append((fig, ax, canvas, summary_var))

    # --- TAB 3: So sánh song song 2 bài toán ---
    tab_cmp = ttk.Frame(notebook, padding=6)
    notebook.add(tab_cmp, text="  So sánh song song  ")
    fig_cmp = Figure(figsize=(11, 5.2), dpi=100)
    axes_cmp = [fig_cmp.add_subplot(1, len(state["results"]), i + 1) for i in range(len(state["results"]))]

    def _render_compare():
        for ax, res in zip(axes_cmp, state["results"]):
            _draw_convergence_ax(
                ax,
                res["cs_history"],
                res["ga_history"],
                res["func_name"],
                title=f"Bài toán: {res['func_name']}",
            )
        fig_cmp.tight_layout()

    _render_compare()
    canvas_cmp = _embed_figure(tab_cmp, fig_cmp)

    # --- TAB 4: Không gian 3D Benchmark (xoay chuột trực tiếp) ---
    tab_3d = ttk.Frame(notebook, padding=6)
    notebook.add(tab_3d, text="  Không gian 3D Benchmark  ")
    fig_3d = Figure(figsize=(11, 5.4), dpi=100)
    x = np.linspace(-5.12, 5.12, 60)
    y = np.linspace(-5.12, 5.12, 60)
    X, Y = np.meshgrid(x, y)

    ax3d_1 = fig_3d.add_subplot(121, projection="3d")
    ax3d_1.plot_surface(X, Y, X**2 + Y**2, cmap="viridis", edgecolor="none", alpha=0.92)
    ax3d_1.set_title("Hàm Sphere (Đơn đỉnh, trơn nhẵn)", fontsize=12, fontweight="bold")
    ax3d_1.set_xlabel("x1")
    ax3d_1.set_ylabel("x2")
    ax3d_1.set_zlabel("f(x)")

    ax3d_2 = fig_3d.add_subplot(122, projection="3d")
    Z_rast = 20 + (X**2 - 10 * np.cos(2 * np.pi * X)) + (Y**2 - 10 * np.cos(2 * np.pi * Y))
    ax3d_2.plot_surface(X, Y, Z_rast, cmap="plasma", edgecolor="none", alpha=0.92)
    ax3d_2.set_title("Hàm Rastrigin (Đa đỉnh, 161.051 cực tiểu)", fontsize=12, fontweight="bold")
    ax3d_2.set_xlabel("x1")
    ax3d_2.set_ylabel("x2")
    ax3d_2.set_zlabel("f(x)")

    fig_3d.tight_layout()
    _embed_figure(tab_3d, fig_3d)
    ttk.Label(
        tab_3d,
        text="Mẹo trình chiếu: Nhấn giữ chuột trái và kéo trực tiếp trên từng đồ thị để xoay mô hình 3D.",
        font=("Segoe UI", 9, "italic"),
        foreground="#555555",
    ).pack(side=tk.BOTTOM, anchor=tk.W, pady=(4, 0))

    # --- TAB 5: Thống kê nhiều lần (bấm nút mới chạy) ---
    tab_stat = ttk.Frame(notebook, padding=8)
    notebook.add(tab_stat, text="  Thống kê nhiều lần  ")

    ctrl = ttk.Frame(tab_stat)
    ctrl.pack(side=tk.TOP, fill=tk.X, pady=(0, 6))
    ttk.Label(ctrl, text="Số lần chạy độc lập:", font=("Segoe UI", 10)).pack(side=tk.LEFT)
    runs_var = tk.IntVar(value=30)
    ttk.Spinbox(ctrl, from_=2, to=50, textvariable=runs_var, width=6).pack(side=tk.LEFT, padx=(6, 12))

    run_stats_btn = ttk.Button(ctrl, text="Chạy thống kê")
    run_stats_btn.pack(side=tk.LEFT)

    progress_var = tk.DoubleVar(value=0.0)
    progress_bar = ttk.Progressbar(ctrl, variable=progress_var, maximum=100, length=220)
    progress_bar.pack(side=tk.LEFT, padx=(14, 10))
    stat_status = ttk.Label(ctrl, text="Sẵn sàng. Bấm 'Chạy thống kê' để bắt đầu kiểm định.", font=("Segoe UI", 10))
    stat_status.pack(side=tk.LEFT)

    cols = ("func", "algo", "best", "worst", "mean", "std", "time")
    tree = ttk.Treeview(tab_stat, columns=cols, show="headings", height=5)
    headings = {
        "func": ("Hàm Benchmark", 120),
        "algo": ("Thuật toán", 180),
        "best": ("Tốt nhất (Best)", 130),
        "worst": ("Tệ nhất (Worst)", 130),
        "mean": ("Trung bình (Mean)", 140),
        "std": ("Độ lệch chuẩn (Std)", 140),
        "time": ("Thời gian TB (s)", 120),
    }
    for col, (text, width) in headings.items():
        tree.heading(col, text=text)
        tree.column(col, width=width, anchor=tk.CENTER)
    tree.pack(side=tk.TOP, fill=tk.X, pady=(0, 6))

    fig_box = Figure(figsize=(10.5, 4.0), dpi=100)
    ax_box1 = fig_box.add_subplot(121)
    ax_box2 = fig_box.add_subplot(122)
    for ax_b, title_b in ((ax_box1, "Boxplot Sphere (Chưa có dữ liệu)"), (ax_box2, "Boxplot Rastrigin (Chưa có dữ liệu)")):
        ax_b.set_title(title_b, fontsize=11)
        ax_b.text(0.5, 0.5, "Bấm 'Chạy thống kê' để vẽ biểu đồ", ha="center", va="center", transform=ax_b.transAxes, color="#777777")
    fig_box.tight_layout()
    box_frame = ttk.Frame(tab_stat)
    box_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
    canvas_box = _embed_figure(box_frame, fig_box)

    def _on_run_stats():
        if stats_runner is None or state["running"]:
            return
        try:
            n_runs = max(2, min(50, int(runs_var.get())))
        except Exception:
            n_runs = 30
            runs_var.set(30)

        state["running"] = True
        run_stats_btn.config(state=tk.DISABLED)
        if rerun_btn is not None:
            rerun_btn.config(state=tk.DISABLED)
        progress_var.set(0.0)
        stat_status.config(text=f"Đang chạy {n_runs} lần độc lập trên Sphere & Rastrigin...")

        def _progress(done, total):
            pct = 100.0 * done / max(1, total)
            if root.winfo_exists():
                root.after(0, lambda: (progress_var.set(pct), stat_status.config(text=f"Tiến độ: {done}/{total} lượt...")))

        def _worker():
            try:
                all_stats = stats_runner(n_runs, _progress)
            except Exception as exc:
                if root.winfo_exists():
                    root.after(0, lambda: _finish_stats_error(str(exc)))
                return
            if root.winfo_exists():
                root.after(0, lambda: _finish_stats_ok(all_stats, n_runs))

        threading.Thread(target=_worker, daemon=True).start()

    def _finish_stats_error(msg):
        state["running"] = False
        run_stats_btn.config(state=tk.NORMAL)
        if rerun_btn is not None:
            rerun_btn.config(state=tk.NORMAL)
        stat_status.config(text=f"Lỗi khi chạy thống kê: {msg}")

    def _finish_stats_ok(all_stats, n_runs):
        for item in tree.get_children():
            tree.delete(item)

        for ax_b, d in zip((ax_box1, ax_box2), all_stats):
            cs_r, ga_r = d["cs_results"], d["ga_results"]
            cs_t, ga_t = d["cs_times"], d["ga_times"]
            tree.insert("", tk.END, values=(
                d["func_name"], "Clonal Selection (AIS)",
                f"{np.min(cs_r):.4e}", f"{np.max(cs_r):.4e}",
                f"{np.mean(cs_r):.4e}", f"{np.std(cs_r):.4e}", f"{np.mean(cs_t):.4f}s",
            ))
            tree.insert("", tk.END, values=(
                d["func_name"], "Genetic Algorithm (GA)",
                f"{np.min(ga_r):.4e}", f"{np.max(ga_r):.4e}",
                f"{np.mean(ga_r):.4e}", f"{np.std(ga_r):.4e}", f"{np.mean(ga_t):.4f}s",
            ))

            ax_b.clear()
            ax_b.boxplot(
                [cs_r, ga_r],
                patch_artist=True,
                boxprops=dict(facecolor="#d1e5f0", color="#1f77b4"),
                medianprops=dict(color="red", linewidth=2),
            )
            ax_b.set_xticks([1, 2])
            ax_b.set_xticklabels(["Clonal Selection", "Genetic Algorithm"])
            if d["func_name"].lower() == "sphere":
                ax_b.set_yscale("log")
                ax_b.set_ylabel("Fitness (Log scale)")
            else:
                ax_b.set_ylabel("Fitness")
            ax_b.set_title(f"Boxplot {d['func_name']} ({n_runs} lần chạy)", fontsize=11, fontweight="bold")
            ax_b.grid(True, linestyle=":", alpha=0.7)

        fig_box.tight_layout()
        canvas_box.draw()
        progress_var.set(100.0)
        stat_status.config(text=f"Hoàn thành thống kê {n_runs} lần cho cả 2 hàm!")
        state["running"] = False
        run_stats_btn.config(state=tk.NORMAL)
        if rerun_btn is not None:
            rerun_btn.config(state=tk.NORMAL)

    if stats_runner is not None:
        run_stats_btn.config(command=_on_run_stats)
    else:
        run_stats_btn.config(state=tk.DISABLED)

    # Nút chạy lại thử nghiệm Tabs 1-3
    if rerun_callback is not None:
        def _on_rerun():
            if state["running"]:
                return
            state["running"] = True
            rerun_btn.config(state=tk.DISABLED)
            run_stats_btn.config(state=tk.DISABLED)
            header_status.config(text="Đang chạy lại thử nghiệm Sphere & Rastrigin...")

            def _worker():
                new_results = rerun_callback()
                if root.winfo_exists():
                    root.after(0, lambda: _apply_rerun(new_results))

            threading.Thread(target=_worker, daemon=True).start()

        def _apply_rerun(new_results):
            state["results"] = list(new_results)
            for (fig, ax, canvas, s_var), res in zip(single_tabs, state["results"]):
                _draw_convergence_ax(ax, res["cs_history"], res["ga_history"], res["func_name"])
                fig.tight_layout()
                canvas.draw()
                s_var.set(_format_summary(res))
            _render_compare()
            canvas_cmp.draw()
            header_status.config(text="Đã cập nhật kết quả mới!")
            state["running"] = False
            rerun_btn.config(state=tk.NORMAL)
            run_stats_btn.config(state=tk.NORMAL)

        rerun_btn = ttk.Button(header, text="Chạy lại thử nghiệm", command=_on_rerun)
        rerun_btn.pack(side=tk.RIGHT)

    if auto_close_ms is not None:
        root.after(auto_close_ms, root.destroy)

    root.mainloop()
