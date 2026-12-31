from src.warner_genetic_algorithm.population import create_initial_population


def test_creates_requested_number_of_routes():
    attractions = ["A", "B", "C"]

    population = create_initial_population(attractions, 5)

    assert len(population) == 5


def test_each_route_contains_every_attraction_once():
    attractions = ["A", "B", "C"]

    population = create_initial_population(attractions, 5)

    assert all(sorted(route) == sorted(attractions) for route in population)


def test_zero_size_returns_empty_population():
    assert create_initial_population(["A", "B"], 0) == []
