import json

class Produto: 
    
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade


produto1 = Produto("Ype", 23.50, 2)

dados_produto = {
    "nome": produto1.nome,
    "preco": produto1.preco,
    "quantidade": produto1.quantidade
}

with open("produto.json", "w", encoding="utf-8") as produto:
    json.dump(dados_produto, produto, ensure_ascii=False, indent=4) #ansi mantém caracteres acentuados e o indent é pra ler melhor

with open ("produto.json","r", encoding="utf-8") as produto:
    dados_recuperados_produto = json.load(produto)

nome = dados_recuperados_produto['nome']
preco = dados_recuperados_produto['preco']
quantidade = dados_recuperados_produto['quantidade']

produto2 = Produto(nome, preco, quantidade)

print(f"Nome Produto: {produto2.nome} - Preço : {produto2.preco} - Quantidade: {produto2.quantidade}")