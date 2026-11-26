import pygad


def run_ga(benchmark_func, num_generations=200, pop_size=100, dim=5, bounds=(-5.12, 5.12), return_best=False):
    """
    Chạy thuật toán Di truyền bằng thư viện PyGAD để so sánh.
    Nếu return_best=True, trả về (ga_history, best_solution, best_error).
    """
    ga_history = []

    # PyGAD luôn tìm giá trị LỚN NHẤT; bài toán tìm Min về 0 nên cần nghịch đảo điểm lỗi.
    def fitness_func(ga_instance, solution, solution_idx):
        error = benchmark_func(solution)
        return 1.0 / (error + 1e-8)

    def on_generation(ga_instance):
        solution, _, _ = ga_instance.best_solution()
        ga_history.append(float(benchmark_func(solution)))

    ga_instance = pygad.GA(
        num_generations=num_generations,
        num_parents_mating=int(pop_size / 2),
        fitness_func=fitness_func,
        sol_per_pop=pop_size,
        num_genes=dim,
        init_range_low=bounds[0],
        init_range_high=bounds[1],
        mutation_percent_genes=20,
        on_generation=on_generation,
        suppress_warnings=True,
    )

    ga_instance.run()

    if return_best:
        best_solution, _, _ = ga_instance.best_solution()
        best_error = float(benchmark_func(best_solution))
        return ga_history, best_solution, best_error

    return ga_history
