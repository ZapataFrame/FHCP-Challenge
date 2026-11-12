"""Search primitives shared by solver implementations."""

from .abc import ABC_VARIANT, ABCConfigurationError, resolve_abc_parameters, solve_abc
from .permutation import initialize_route, order_crossover, swap_mutation
from .genetic import GA_VARIANT, GAConfigurationError, resolve_ga_parameters, solve_ga
from .annealing import SA_VARIANT, SAConfigurationError, resolve_sa_parameters, solve_sa
from .real_keys import KeyDecodingError, decode_real_keys

__all__ = [
    "ABC_VARIANT", "ABCConfigurationError", "resolve_abc_parameters", "solve_abc",
    "GA_VARIANT", "GAConfigurationError", "resolve_ga_parameters", "solve_ga",
    "SA_VARIANT", "SAConfigurationError", "resolve_sa_parameters", "solve_sa",
    "initialize_route", "order_crossover", "swap_mutation",
    "KeyDecodingError", "decode_real_keys",
]
