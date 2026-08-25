preco = float(input("Digite o Preço do produto: R$"))
desconto = float(input("Digite o valor do desconto: "))

porgentagem = desconto / 100

valordescontado = preco * porgentagem

preco_final = preco - valordescontado

print("O preço com desconto sera de: R$", preco_final)