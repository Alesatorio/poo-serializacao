# poo-serializacao

# Exercício: Cadastro de produtos
Desenvolva um script em Python utilizando Programação Orientada a Objetos (POO) que represente os produtos de uma loja e permita salvar (serializar) e recuperar (desserializar) seus dados em um arquivo.

# Requisitos:

#### 1. Criar uma classe `Produto` com os atributos `nome`, `preco` e `quantidade`.
#### 2. Criar um objeto da classe `Produto`.
#### 3. Serializar os atributos do objeto para JSON.
#### 4. Salvar os dados em um arquivo chamado `produto.json`.
#### 5. Ler o arquivo e desserializar os dados.
#### 6. Criar um novo objeto `Produto` com os dados recuperados.
#### 7. Exibir os dados do objeto reconstruído.

---

### Questões para responder:
- Qual é a diferença entre serialização e desserialização?

    R: Serializar um objeto consiste em transformar esse objeto em formato de texto para persistir os dados e a estrutura daquele objeto. Esses arquivos podem ser: json, xml, bytes. Desserializar é um pegar o texto do arquivo e criar uma nova instância dos objetos na memória.

- Qual é a vantagem de salvar os dados em um arquivo?

    R: É possível utilizar esse arquivo para persistir os dados e eventualmente lê-lo ou escrever os dados no arquivo.

- O objeto recuperado é necessariamente a mesma instância do objeto original? Justifique.

    R: Não. Ele cria uma nova instância da classe e copia os valores de atributo do último estado do objeto. São dados iguais, porém objetos diferentes com endereços de memória diferentes.

- Em que situação real uma aplicação precisaria serializar objetos?

    R: Um site da loja de roupas precisa passar as informações do objeto Pedido para o sistema (gateway) de pagamento
