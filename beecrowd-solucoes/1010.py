cod_p1, num_p1, valor_p1 = input().split()
cod_p2, num_p2, valor_p2 = input().split()

valor_total = (int(num_p1) * float(valor_p1)) + (int(num_p2) * float(valor_p2))

print(f"VALOR A PAGAR: R$ {valor_total:.2f}")

# cod_p1, num_p1, valor_p1 = input("Insira o codigo, qtd e valor da peça 1: ").split()
# cod_p2, num_p2, valor_p2 = input("Insira o codigo, qtd e valor da peça 2: ").split()
# valor_total = (int(num_p1) * float(valor_p1)) + (int(num_p2) * float(valor_p2))
# print(f"VALOR A PAGAR: R$ {valor_total:.2f}")