# ============================================================
# NÃO EDITE NADA DENTRO DESTA AREA
# ============================================================

import numpy as np

#Funções

def sphere(x):
    x = np.asarray(x)
    return np.sum(x**2, axis=0)


def rastrigin(x):
    x = np.asarray(x)
    n = x.shape[0]

    return 10 * n + np.sum(
        x**2 - 10 * np.cos(2 * np.pi * x),
        axis=0
    )


def ackley(x):
    x = np.asarray(x)
    n = x.shape[0]

    term1 = -20 * np.exp(
        -0.2 * np.sqrt(np.sum(x**2, axis=0) / n)
    )

    term2 = -np.exp(
        np.sum(np.cos(2 * np.pi * x), axis=0) / n
    )

    return term1 + term2 + 20 + np.e


def schwefel(x):
    x = np.asarray(x)
    n = x.shape[0]

    return (
        418.9829 * n
        - np.sum(
            x * np.sin(np.sqrt(np.abs(x))),
            axis=0
        )
    )


def perturb(x, sigma, lower_bound, upper_bound, rng):
    candidate = x + rng.normal(
        loc=0.0,
        scale=sigma,
        size=len(x)
    )

    return np.clip(
        candidate,
        lower_bound,
        upper_bound
    )


def simulated_annealing(function, x0, lower_bound, upper_bound,
                        initial_temperature, cooling_rate,
                        sigma, iterations, seed):

    rng = np.random.default_rng(seed)

    x = x0.copy()
    fx = function(x)

    best_x = x.copy()
    best_fx = fx

    temperature = initial_temperature

    for _ in range(iterations):
        candidate = perturb(x, sigma, lower_bound, upper_bound, rng)
        candidate_fx = function(candidate)

        x, fx, best_x, best_fx, temperature = sa_core(
            x, fx, best_x, best_fx,
            candidate, candidate_fx,
            temperature, cooling_rate, rng
        )

    return best_x, best_fx

# ============================================================
# FIM DA AREA PROTEGIDA
# ============================================================


# ============================================================
# IMPLEMENTE O NUCLEO DO SA
# ============================================================
def sa_core(x, fx, best_x, best_fx, candidate, candidate_fx, temperature, cooling_rate, rng):
    delta_f = fx - candidate_fx #queremos minimizar => vizinho eh melhor se candidate_fx < fx

    if candidate_fx < best_fx: #para nao colocar mais de uma vez dentro dos condicionais
        best_x, best_fx = candidate.copy(), candidate_fx

    if delta_f >= 0: #aceitar vizinho melhor
        return candidate, candidate_fx, best_x, best_fx, temperature*cooling_rate
    else:
        p = np.exp(delta_f/temperature)
        if rng.uniform(0, 1) < p: #aceitar vizinho pior com probabilidade p
            return candidate, candidate_fx, best_x, best_fx, temperature*cooling_rate
        else: #rejeitar
            return x, fx, best_x, best_fx, temperature*cooling_rate


# ============================================================
# IMPLEMENTE O NUCLEO DO SA
# ============================================================



# ============================================================
# NÃO EDITE NADA DENTRO DESTA AREA
# ============================================================

functions = {
    "sphere": sphere,
    "rastrigin": rastrigin,
    "ackley": ackley,
    "schwefel": schwefel
}

function_name = input().strip()

x0 = np.array(
    list(map(float, input().split()))
)

lower_bound, upper_bound = map(float, input().split())

initial_temperature, cooling_rate, sigma = map(
    float,
    input().split()
)

iterations, seed = map(int, input().split())

best_x, best_fx = simulated_annealing(
    function=functions[function_name],
    x0=x0,
    lower_bound=lower_bound,
    upper_bound=upper_bound,
    initial_temperature=initial_temperature,
    cooling_rate=cooling_rate,
    sigma=sigma,
    iterations=iterations,
    seed=seed
)

best_fx = np.trunc(best_fx * 100) / 100
print(f"{best_fx:.2f}")

# ============================================================
# FIM DA AREA PROTEGIDA
# ============================================================