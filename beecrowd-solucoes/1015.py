x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())

DISTANCIA = (((x2 - x1) ** 2) + ((y2 - y1) ** 2)) ** (1/2)

print(f"{DISTANCIA:.4f}")

# x1, y1 = map(float, input("Digite as coordenadas do 1° ponto no plano cartesiano: ").split())
# x2, y2 = map(float, input("Digite as coordenadas do 2° ponto no plano cartesiano: ").split())

# DISTANCIA = (((x2 - x1) ** 2) + ((y2 - y1) ** 2)) ** (1/2)

# print(f"A distância entre os pontos no plano cartesiano é: {DISTANCIA:.4f}")