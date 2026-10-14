a, b, c = map(int, input().split())

Maior_AB = (a + b + abs(a - b)) // 2
Maior_final = (Maior_AB + c + abs(Maior_AB - c)) // 2

print(f"{Maior_final} eh o maior")

# a, b, c = map(int, input("Insira os valores de A, B e C: ").split())

# Maior_AB = (a + b + abs(a - b)) // 2
# Maior_final = (Maior_AB + c + abs(Maior_AB - c)) // 2

# print(f"{Maior_final} eh o maior")