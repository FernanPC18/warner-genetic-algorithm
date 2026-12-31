import random

def create_initial_population(attractions, population_size):
    population = []
    for i in range(population_size):
        route = random.sample(attractions, len(attractions))
        population.append(route)
    return population