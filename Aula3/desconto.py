preco = float(input("Digite o Preço do produto: R$"))
desconto = float(input("Digite o valor do desconto (%): "))

valor_desconto = preco * desconto

preco_final = preco - valor_desconto

print("O preço com desconto sera de: R$", preco_final)