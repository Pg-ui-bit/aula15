class Animal:
    def __init__(self, nome):
        self.nome = nome

class Vaca(Animal):
    def falar(self):
        print(self.nome, "faz muuu")

v = Vaca("A vaca")
v.falar()