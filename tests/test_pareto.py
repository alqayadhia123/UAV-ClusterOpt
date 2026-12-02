from uav_clusteropt.optimization import Individual, nondominated_sort

def test_nondominated_sort_separates_dominated_solution():
    population = [
        Individual((0,), (1.0, 3.0, 2.0), True),
        Individual((1,), (2.0, 2.0, 2.0), True),
        Individual((2,), (3.0, 4.0, 5.0), True),
    ]
    fronts = nondominated_sort(population)
    assert set(fronts[0]) == {0, 1}
    assert fronts[1] == [2]
