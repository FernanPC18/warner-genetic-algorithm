from .constants.algorithm_parameters import POPULATION_SIZE
from .constants.rides import RIDES
from .population import create_initial_population


def main():
    create_initial_population(RIDES, POPULATION_SIZE)
