class Livro:
    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
    
class Biblioteca:
    def __init__(self):
        self.livros = []

    def adicionar_livros(self, livro):
        self.livros.append(livro)

    def listar_livros(self):
        for livro in self.livros:
            print(f"{livro.titulo} - {livro.autor} ({livro.ano})")
    
    def buscar_livro_por_titulo(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                return livro
        return None
    
livro1 = Livro("Senhor dos Anéis", "J.R.R Tolkien", 1954)
livro2 = Livro("Revolução dos Bichos", "George Orwell", 1945)
biblioteca =Biblioteca()
biblioteca.adicionar_livros(livro1)
biblioteca.adicionar_livros(livro2)
biblioteca.listar_livros()
print("Busca:", biblioteca.buscar_livro_por_titulo("Senhor dos Anéis").titulo)

