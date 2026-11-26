import time
import numpy as np
from tqdm import tqdm
from benchmark_functions import sphere, rastrigin
import clonal_selection as cs
import ga_comparison as ga


def run_cs_once(benchmark_func, pop_size=100, iterations=200, dim=5, bounds=(-5.12, 5.12), mutation_rate=3.0):
    """Chạy Clonal Selection 1 lần và trả về giá trị fitness tốt nhất cuối cùng."""
    population = cs.init_population(pop_size, dim, bounds)
    fitness = cs.evaluate_fitness(population, benchmark_func)

    for _ in range(iterations):
        clones, clone_fitnesses = cs.clone(population, fitness, clone_rate=0.5, select_rate=0.5)
        mutated_clones = cs.mutate(clones, clone_fitnesses, mutation_rate=mutation_rate, bounds=bounds)
        mutated_fitnesses = cs.evaluate_fitness(mutated_clones, benchmark_func)
        population, fitness = cs.select(population, fitness, mutated_clones, mutated_fitnesses, pop_size)
        population = cs.receptor_editing(population, fitness, edit_rate=0.1, bounds=bounds)
        fitness = cs.evaluate_fitness(population, benchmark_func)

    return float(np.min(fitness))


def collect_benchmark_stats(benchmark_func, mutation_rate, num_runs=30, progress_callback=None):
    """
    Chạy độc lập `num_runs` lần cho một hàm benchmark (CS vs GA) và trả về dữ liệu thống kê.
    """
    func_name = benchmark_func.__name__.capitalize()
    cs_results, ga_results = [], []
    cs_times, ga_times = [], []

    iterator = range(num_runs)
    if progress_callback is None:
        iterator = tqdm(iterator, desc=f"Phân tích {func_name.upper()}", ncols=100)

    for idx in iterator:
        start_time = time.time()
        cs_best = run_cs_once(benchmark_func, mutation_rate=mutation_rate)
        cs_times.append(time.time() - start_time)
        cs_results.append(cs_best)

        start_time = time.time()
        ga_history = ga.run_ga(benchmark_func, num_generations=200, pop_size=100, dim=5, bounds=(-5.12, 5.12))
        ga_times.append(time.time() - start_time)
        ga_results.append(ga_history[-1])

        if progress_callback is not None:
            progress_callback(idx + 1, num_runs)

    return {
        "func_name": func_name,
        "cs_results": cs_results,
        "ga_results": ga_results,
        "cs_times": cs_times,
        "ga_times": ga_times,
    }


def run_benchmark_stats(benchmark_func, mutation_rate, num_runs=30):
    """Chạy thống kê độc lập `num_runs` lần cho một hàm benchmark và in bảng ra Terminal."""
    func_name = benchmark_func.__name__.upper()
    print(f"\nĐang tiến hành chạy thống kê {num_runs} lần độc lập trên hàm {func_name}...")

    data = collect_benchmark_stats(benchmark_func, mutation_rate, num_runs=num_runs)
    cs_results, ga_results = data["cs_results"], data["ga_results"]
    cs_times, ga_times = data["cs_times"], data["ga_times"]

    print("\n" + "=" * 78)
    print(f"BẢNG THỐNG KÊ KẾT QUẢ SAU {num_runs} LẦN CHẠY (HÀM {func_name})")
    print("=" * 78)
    print(f"{'Tiêu chí':<25} | {'Clonal Selection (AIS)':<24} | {'Genetic Algorithm (GA)'}")
    print("-" * 78)
    print(f"{'Tốt nhất (Best)':<25} | {np.min(cs_results):<24.6e} | {np.min(ga_results):.6e}")
    print(f"{'Tệ nhất (Worst)':<25} | {np.max(cs_results):<24.6e} | {np.max(ga_results):.6e}")
    print(f"{'Trung bình (Mean)':<25} | {np.mean(cs_results):<24.6e} | {np.mean(ga_results):.6e}")
    print(f"{'Độ lệch chuẩn (Std Dev)':<25} | {np.std(cs_results):<24.6e} | {np.std(ga_results):.6e}")
    print("-" * 78)
    print(f"{'Thời gian TB/lần chạy':<25} | {np.mean(cs_times):<21.4f}s | {np.mean(ga_times):.4f}s")
    print("=" * 78)


def run_statistical_analysis(num_runs=30):
    run_benchmark_stats(sphere, mutation_rate=0.5, num_runs=num_runs)
    run_benchmark_stats(rastrigin, mutation_rate=3.0, num_runs=num_runs)

    print("\nNhận xét:")
    print("- Điểm Trung bình (Mean) & Tốt nhất (Best) càng gần 0 càng tốt.")
    print("- Độ lệch chuẩn (Std Dev) càng nhỏ chứng tỏ độ ổn định của thuật toán càng cao.")


if __name__ == "__main__":
    run_statistical_analysis(30)
