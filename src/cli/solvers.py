"""The concrete solver variants available to the individual-run CLI."""

from dataclasses import dataclass

from src.algorithms import ABC_VARIANT, AS_VARIANT, DE_VARIANT, GA_VARIANT, PSO_VARIANT, SA_VARIANT


@dataclass(frozen=True, slots=True)
class SolverSpec:
    family: str
    variant: str
    module: str
    parameters: dict[str, type]
    initialization: str
    tie_policy: dict[str, str]
    iteration_unit: str
    uses_keys: bool = False


SOLVERS = {
    'ga': SolverSpec(
        family='GA',
        variant=GA_VARIANT,
        module='genetic.py',
        parameters={
            'population_size': int,
            'tournament_size': int,
            'crossover_rate': float,
            'mutation_rate': float,
            'elite_count': int,
        },
        initialization='independent_uniform_permutations',
        tie_policy={'best': 'first_seen', 'tournament': 'lowest_population_index', 'elites': 'stable_order'},
        iteration_unit='generation',
        uses_keys=False,
    ),
    'sa': SolverSpec(
        family='SA',
        variant=SA_VARIANT,
        module='annealing.py',
        parameters={
            'initial_temperature': float,
            'cooling_factor': float,
            'minimum_temperature': float,
            'moves_per_temperature': int,
        },
        initialization='uniform_permutation',
        tie_policy={'best': 'first_seen', 'acceptance': 'accept_equal'},
        iteration_unit='move',
        uses_keys=False,
    ),
    'as': SolverSpec(
        family='ACO',
        variant=AS_VARIANT,
        module='ant_system.py',
        parameters={
            'ant_count': int,
            'alpha': float,
            'beta': float,
            'rho': float,
            'q': float,
            'epsilon': float,
            'initial_pheromone': float,
            'pheromone_min': float,
            'pheromone_max': float,
        },
        initialization='constant_packed_symmetric_pheromone_and_uniform_ant_starts',
        tie_policy={'best': 'first_seen', 'candidates': 'ascending_internal_index'},
        iteration_unit='round',
        uses_keys=False,
    ),
    'abc': SolverSpec(
        family='ABC',
        variant=ABC_VARIANT,
        module='abc.py',
        parameters={
            'source_count': int,
            'limit': int,
        },
        initialization='independent_uniform_permutations',
        tie_policy={'best': 'first_seen', 'replacement': 'strict_improvement', 'scout': 'most_trials_then_lowest_index'},
        iteration_unit='abc_cycle',
        uses_keys=False,
    ),
    'de': SolverSpec(
        family='DE',
        variant=DE_VARIANT,
        module='differential.py',
        parameters={
            'population_size': int,
            'differential_weight': float,
            'crossover_rate': float,
        },
        initialization='uniform_float64_keys_0_1',
        tie_policy={'best': 'first_seen', 'replacement': 'keep_target_on_equal'},
        iteration_unit='generation',
        uses_keys=True,
    ),
    'pso': SolverSpec(
        family='PSO',
        variant=PSO_VARIANT,
        module='particle_swarm.py',
        parameters={
            'swarm_size': int,
            'inertia': float,
            'cognitive_coefficient': float,
            'social_coefficient': float,
            'velocity_limit': float,
        },
        initialization='uniform_float64_keys_0_1_velocities_minus_half_with_optional_clipping',
        tie_policy={'best': 'first_seen', 'personal_best': 'keep_previous_on_equal', 'global_best': 'first_seen'},
        iteration_unit='round',
        uses_keys=True,
    ),
}
