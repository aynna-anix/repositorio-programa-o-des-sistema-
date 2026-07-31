class Animal:

    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    def obter_info(self):
        pass


class Cachorro(Animal):

    def obter_info(self):
        return f"Cachorro: {self.nome}, Espécie: {self.especie}"


class Gato(Animal):

    def obter_info(self):
        return f"Gato: {self.nome}, Espécie: {self.especie}"


animais = [Cachorro("Rex", "Canino"), Gato("Felix", "Felino")]

for animal in animais:
    print(animal.obter_info())
  
