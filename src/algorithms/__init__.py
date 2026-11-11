"""Search primitives shared by solver implementations."""

from .permutation import initialize_route, order_crossover, swap_mutation
from .genetic import GA_VARIANT, GAConfigurationError, resolve_ga_parameters, solve_ga
from .real_keys import KeyDecodingError, decode_real_keys

__all__ = [
    "GA_VARIANT", "GAConfigurationError", "resolve_ga_parameters", "solve_ga",
    "initialize_route", "order_crossover", "swap_mutation",
    "KeyDecodingError", "decode_real_keys",
]
