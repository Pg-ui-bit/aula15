class Animal:
    def __init__(self, nome):
        self.nome = nome

    def falar(self):
        print("Som")

class Cachorro(Animal):
    def __init__(self, nome):
        super().__init__(nome)

    def falar(self):
        print("Au au")

animais = [
    Cachorro("Bolt"),
    Animal("Bicho")
]

for a in animais:
    a.falar()