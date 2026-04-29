class Veiculo:
    def __init__(self, modelo, ano, preco):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco

    def calcular_imposto(self):
        return self.preco * 0.10


class Carro(Veiculo):
    def __init__(self, modelo, ano, preco, marca):
        super().__init__(modelo, ano, preco)
        self.marca = marca

    def desconto(self):
        return self.preco * 0.05


class Moto(Veiculo):
    def __init__(self, modelo, ano, preco, cilindrada):
        super().__init__(modelo, ano, preco)
        self.cilindrada = cilindrada

    def calcular_imposto(self):
        return self.preco * 0.05


carro1 = Carro("Civic", 2022, 120000, "Honda")
moto1 = Moto("CB500", 2021, 35000, 500)

print("Imposto do carro:", carro1.calcular_imposto())
print("Imposto da moto:", moto1.calcular_imposto())
print("Desconto do carro:", carro1.desconto())
