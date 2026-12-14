#Local Beam Search - Traveling Salesman Problem
cities = ['A','B','C','D','E']

distance = [
    [0,2,9,10,7],
    [2,0,6,4,3],
    [9,6,0,8,5],
    [10,4,8,0,6],
    [7,3,5,6,0]
]

k = int(input("Enter beam width:"))
iterations = int(input("Enter number of iterations:"))

def cost(tour):
    total = 0

    for i in range(len(tour)):
        a = cities.index(tour[i])
        b = cities.index(tour[(i+1)%len(tour)])
        total += distance[a][b]

    return total

beam = [
    ('A','B','C','D','E'),
    ('A','C','B','E','D'),
    ('A','D','C','B','E')
]

best_tour = min(beam,key=cost)
best_cost = cost(best_tour)

for step in range(iterations):
    neighbours = set()
    for tour in beam:
        for i in range(1,5):
            for j in range(i+1,5):
                new_tour = list(tour)
                new_tour[i],new_tour[j]=(
                    new_tour[j],new_tour[i]
                )
                neighbours.add(tuple(new_tour))

    beam = sorted(neighbours,key=cost)[:k]
    current_best = min(beam,key=cost)

    if cost(current_best)<best_cost:
        best_tour=current_best
        best_cost=cost(best_tour)

print("\nBest Tour:","->".join(best_tour+(best_tour[0],)))
print("Minimum Distance:",best_cost)
print("Beam Width:",k)
print("Iterations:",iterations)