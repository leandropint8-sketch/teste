class livro 
  def __init__(self, titulo,autor, paginas ,disponivel):
    self.titulo = titulo
    self.autor = autor
    self.paginas = paginas
    self.disponivel = disponivel

    def descrição(self):
        print(f"|titulo: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Páginas: {self.paginas}")
        print(f"Disponível: {self.disponivel}")

        def emprestar(self):
            if self.disponivel== True:
                self.disponivel = False
                print("Livro emprestado com sucesso!")

            def devolver(self):
                if self.disponivel== False:
                    self.disponivel = True
                    print("Livro devolvido com sucesso!")
                else:
                    print("Livro já está disponível.")

            def devolver(self):
             self.disponivel = True

            L1 = livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1178, True)


            L1.emprestar()
            L1.descrição()
            print ("=*""*="*20)
            L1.devolver()
            L1.descrição()