from src.constants.algorythm_parameters import POPULATION_SIZE
from src.constants.rides import RIDES
from src.population import create_initial_population


def main():
    print(len(create_initial_population(RIDES, POPULATION_SIZE)))

if __name__ == "__main__":
    main()