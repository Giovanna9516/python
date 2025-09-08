class Produto:
    def __init__ (self, nome,preco, quantidade):
        self.__nome= nome
        self.__preco= preco
        self.__quantidade= quantidade 

    def get_nome(self):
        return self.__nome
    
    def get_preco(self):
        return self.__preco
    
    def get_quantidade(self):
        return self.__quantidade
  #####===========================================  
    def set_nome(self, nome):
        self.__nome= nome 

    def set_preco(self,preco):
        self.__preco=preco
        if novo_preco >= 0:
            self.__preco = novo_preco
        else:
            print("Erro: O preço não pode ser um valor negativo.")


    def set__quantidade(self, quantidade):
        self.__quantidade=quantidade 

    def CalcularTotal (self):
        return self.__preco*self.__quantidade 
    

class CarrinhoDeCompras:
    def __init__(self):
        self.produtos=[]

    def adicionar_produto(self,produto):
        self.produtos.apppend(produto)

    def remover_produto(self,nome):
        self.produto in self.produtos
        if produto.get_nome().lower()==nome.lower():
            self.produtod.remove(produto)
            return True 
        return false 
    
    def listar_produtos(self):
        print("produtos no carrinho")
        if not self.produtos:
            print("carrinho vazio")
        else:
            print("produtos no carrinho")
            for produto in self.produtos:
                print(f"nome do produto: {pruduto.get_nome()}"
                print(f"preço do produto: {pruduto.get_preco()}"
                print(f"quantidade do produto: {pruduto.get_quantidade()}

    def calcular_total(self):
        total=0 
        for produto in delf.produtos:
            total== produto.calcular_total()
        return total
    
    def main ():
        carrinho=CarrinhoDeCompras()
        
        while True:
            print("adicionar produto")
            print("remover produto")
            print("listar produto")
            print("calcular total")
            print("sair")
            
            opcao=input("escolha uma opção:")

            if opcao =="1":
                nome=input ("nome do produto:")
                preco= input ("preco: ")
                quantidade= int(input("quantidade:" ))
                produto= Produto (nome)


