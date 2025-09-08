'''mplemente uma classe Impressora com o método
imprimir(Documento d), que recebe um objeto da classe
Documento e imprime suas informações na tela. A classe
Documento deve conter os atributos título e conteúdo. A
classe Impressora apenas utiliza o documento, sem manter
uma referência permanente a ele, caracterizando uma relação
de dependência. Desenvolva um programa com um menu
interativo no console que permita criar vários documentos,
visualizar seu conteúdo por meio da impressora e encerrar o
programa.'''

class Documento:
    def __init__ (self, titulo, conteudo):
        self.titulo=titulo
        self.conteudo=conteudo

class Impressora:
    def imprimir (self,documento):
        print(f"Titulo:{documento.titulo}")
        print(f"Conteudo:{documento.conteudo}")

def main():
    impressora = Impressora()
    documentos = []

    
    while True:
        print("Menu:")
        print("1. Criar Documento")
        print("2. Imprimir Documento")
        print("3. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            titulo = input("Digite o título do documento: ")
            conteudo = input("Digite o conteúdo do documento: ")
            doc = Documento(titulo, conteudo)
            documentos.append(doc)
            print("Documento criado com sucesso!\n")
        
        elif opcao == '2':
            if not documentos:
                print("Nenhum documento disponível para imprimir.\n")
            else: 
                print("\n lista de documentos:")
                for i,doc in enumerate(documentos):
                    print(f"{i + 1}. {doc.titulo}")
        elif opcao == '3':
            if not documentos:
                print("Nenhum documento disponível para imprimir.\n")
            else:
                print("escolha um numero para imprimir:")
                for i,doc in enumerate(documentos):
                    print(f"{i + 1}. {doc.titulo}")
                escolha =(input("Número do documento: "))
                if escolha.isdigit():
                    escolha=int(escolha)
                    if 1 <= escolha <= len(documentos):
                        impressora.imprimir(documentos[escolha - 1])
                    else:
                        print("Número inválido.\n")
                else:
                    print("Entrada inválida. Por favor, insira um número.\n")
            break
        
        else:
            print("Opção inválida. Tente novamente.\n")