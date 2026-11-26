import os
import numpy as np
from tqdm import tqdm
from benchmark_functions import sphere, rastrigin
import clonal_selection as cs
import ga_comparison as ga
import statistics as stats
import visualization as vis


def run_experiment(
    benchmark_func,
    pop_size=100,
    iterations=200,
    dim=5,
    bounds=(-5.12, 5.12),
    mutation_rate=None,
    show_plot=True,
    save_path=None,
):
    """
    Chạy thử nghiệm hoàn chỉnh cho 1 bài toán benchmark (Sphere hoặc Rastrigin),
    theo dõi best solution, convergence và trả về từ điển kết quả.
    """
    func_name = benchmark_func.__name__.capitalize()
    if mutation_rate is None:
        # Sphere là hàm đơn đỉnh trơn nhẵn nên dùng bước đột biến nhỏ để hội tụ sâu;
        # Rastrigin có nhiều cực tiểu cục bộ nên cần bước đột biến lớn hơn để thoát bẫy.
        mutation_rate = 0.5 if benchmark_func.__name__ == "sphere" else 3.0

    print(f"\n{'='*65}")
    print(f"BẮT ĐẦU THỬ NGHIỆM VỚI HÀM: {func_name.upper()} (mutation_rate={mutation_rate})")
    print(f"{'='*65}")

    # === PHẦN 1: CHẠY CLONAL SELECTION ===
    print("\n--- 1. Đang chạy Thuật toán Clonal Selection (Hệ miễn dịch) ---")
    cs_fitness_history = []

    population = cs.init_population(pop_size, dim, bounds)
    fitness = cs.evaluate_fitness(population, benchmark_func)

    best_idx = int(np.argmin(fitness))
    best_cs_solution = population[best_idx].copy()
    best_cs_fitness = float(fitness[best_idx])

    for _ in tqdm(range(iterations), desc=f"Tiến hóa CS ({func_name})", ncols=100):
        clones, clone_fitnesses = cs.clone(population, fitness, clone_rate=0.5, select_rate=0.5)
        mutated_clones = cs.mutate(clones, clone_fitnesses, mutation_rate=mutation_rate, bounds=bounds)
        mutated_fitnesses = cs.evaluate_fitness(mutated_clones, benchmark_func)
        population, fitness = cs.select(population, fitness, mutated_clones, mutated_fitnesses, pop_size)

        # Receptor Editing: Thay thế 10% kháng thể kém nhất bằng cá thể ngẫu nhiên mới
        population = cs.receptor_editing(population, fitness, edit_rate=0.1, bounds=bounds)
        fitness = cs.evaluate_fitness(population, benchmark_func)

        cur_best_idx = int(np.argmin(fitness))
        if fitness[cur_best_idx] < best_cs_fitness:
            best_cs_fitness = float(fitness[cur_best_idx])
            best_cs_solution = population[cur_best_idx].copy()

        cs_fitness_history.append(float(fitness[cur_best_idx]))

    np.set_printoptions(precision=4, suppress=True)
    print(f"  -> CS Best Fitness (Điểm lỗi) : {best_cs_fitness:.6e}")
    print(f"  -> CS Best Solution (Tọa độ)  : {best_cs_solution}")

    # === PHẦN 2: CHẠY GENETIC ALGORITHM ===
    print("\n--- 2. Đang chạy Thuật toán Di truyền (GA) để so sánh ---")
    ga_fitness_history, best_ga_solution, best_ga_fitness = ga.run_ga(
        benchmark_func=benchmark_func,
        num_generations=iterations,
        pop_size=pop_size,
        dim=dim,
        bounds=bounds,
        return_best=True,
    )
    print(f"  -> GA Best Fitness (Điểm lỗi) : {best_ga_fitness:.6e}")
    print(f"  -> GA Best Solution (Tọa độ)  : {best_ga_solution}")

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
    if show_plot or save_path:
        vis.plot_convergence(cs_fitness_history, ga_fitness_history, func_name, save_path=save_path, show=show_plot)

    return {
        "func_name": func_name,
        "mutation_rate": mutation_rate,
        "cs_history": cs_fitness_history,
        "cs_best_fitness": best_cs_fitness,
        "cs_best_solution": best_cs_solution,
        "ga_history": ga_fitness_history,
        "ga_best_fitness": best_ga_fitness,
        "ga_best_solution": best_ga_solution,
    }


def _run_all_experiments():
    return [
        run_experiment(sphere, show_plot=False),
        run_experiment(rastrigin, show_plot=False),
    ]


def _run_all_stats(num_runs, progress_callback=None):
    total_steps = num_runs * 2

    def _sphere_cb(done, _):
        if progress_callback:
            progress_callback(done, total_steps)

    def _rast_cb(done, _):
        if progress_callback:
            progress_callback(num_runs + done, total_steps)

    return [
        stats.collect_benchmark_stats(sphere, mutation_rate=0.5, num_runs=num_runs, progress_callback=_sphere_cb),
        stats.collect_benchmark_stats(rastrigin, mutation_rate=3.0, num_runs=num_runs, progress_callback=_rast_cb),
    ]


def main():
    print("KHỞI ĐỘNG ĐỒ ÁN: CLONAL SELECTION ALGORITHM FOR FUNCTION OPTIMIZATION\n")

    results = _run_all_experiments()
    print("\n--- Mở cửa sổ Dashboard 5 Tab trực quan ---")
    vis.show_dashboard(results, stats_runner=_run_all_stats, rerun_callback=_run_all_experiments)

    print("\nHOÀN THÀNH TOÀN BỘ CÁC BÀI TEST!")


if __name__ == "__main__":
    main()
