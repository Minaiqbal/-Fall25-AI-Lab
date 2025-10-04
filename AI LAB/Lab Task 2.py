
movies = [
    ("Eternal Sunshine of the Spotless Mind", 20000000),
    ("Memento", 9000000),
    ("Requiem for a Dream", 4500000),
    ("Pirates of the Caribbean: On Stranger Tides", 379000000),
    ("Avengers: Age of Ultron", 365000000),
    ("Avengers: Endgame", 356000000),
    ("Incredibles 2", 200000000)
]


num_new_movies = int(input("How many new movies would you like to add? "))

for _ in range(num_new_movies):
    name = input("Enter movie name: ")
    budget = int(input("Enter movie budget: "))
    movies.append((name, budget))


total_budget = sum(budget for _, budget in movies)
average_budget = total_budget / len(movies)

print(f"\nAverage budget of all movies: ${average_budget:,.2f}\n")

above_average_movies = []
for movie, budget in movies:
    if budget > average_budget:
        difference = budget - average_budget
        print(f"{movie} has a budget higher than average by ${difference:,.2f}")
        above_average_movies.append((movie, budget))


print(f"\nNumber of movies with above-average budgets: {len(above_average_movies)}")
