class Usuario:
    def __init__(self, nome: str, idade: int, email: str ) -> None:
        self.nome = nome    
        self.idade = idade
        self.email = email

    @property
    def nome(self):
        return self.__nome
        
    @nome.setter
    def nome(self, Novo_nome):
        if len(Novo_nome) <= 0:
            raise ValueError("O nome não pode ser vazio!") 
        self.__nome = Novo_nome

    def Cadastrar(self):
        print(f"Usuário {self.nome} cadastrado com sucesso!")

    def VerPerfil(self):
        print("====PERFIL====")
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade} anos")
        print(f"Email: {self.email}\n")


class Filme:
    catalogo = []
    def __init__(self, titulo: str, diretor: str, genero: str) -> None:
        self.titulo = titulo
        self.diretor = diretor
        self.genero = genero 

        Filme.catalogo.append(self)

    def Assistir(self):
        pass

    def Avaliar(self):
        pass

    def Escolher(self):
        pass
        
    def Ver_Usuario(self):
        print("CATALOGO")
        for filme in Filme.catalogo:
            print(f"Título: {filme.titulo}, Gênero: {filme.genero}")
        print()


class Serie:
    catalogo = []
    def __init__(self, titulo: str, diretor: str, genero: str, temporada: int) -> None:
        self.titulo = titulo
        self.diretor = diretor
        self.genero = genero
        self.temporada = temporada
        
        Serie.catalogo.append(self)

    def Assistir(self):
        pass

    def Avaliar(self):
        pass

    def Escolher(self):
        pass

    def Ver_Usuario(self):
        print("CATALOGO Serie")
        for filme in Serie.catalogo:
            print(f"Título: {filme.titulo}, Gênero: {filme.genero}")
        print()


entar = input("Deseja cadastrar usuario? (s/n): ")
if entar == "s":
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    email = input("Digite seu email: ")

    usuario = Usuario(nome, idade, email)
    usuario.VerPerfil()

f1 = Filme("Homem Aranha", "Sam Raimi", "Ação")
f2 = Filme("Batman", "Christopher Nolan", "Ação")

fs1 = Serie("Homem Aranha", "Sam Raimi", "Ação", 1)


f1.Ver_Usuario()
fs1.Ver_Usuario()
