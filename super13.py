class Conta:
    def __init__(self, saldo):
        self.__saldo = saldo

    def sacar(self, valor):
        if valor <= valor:
            self.__saldo -= valor

c = Conta(500)
c.sacar(100)