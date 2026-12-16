class Carro:
    def __init__(self,marca,modelo,velocidade,consumo):
        self.__marca = ""
        self.__modelo = ""
        self.__velocidade = 0
        self.__consumo = 0

        self.set_marca(marca)
        self.set_modelo(modelo)
        self.set_velocidade(velocidade)
        self.set_consumo(consumo)


    def get_marca(self): return self.__marca
    def get_modelo(self): return self.__modelo
    def get_velocidade(self):return self.__velocidade
    def get_consumo(self):return self.__consumo

    def set_marca(self,marca):
        if len(marca) >= 2 and len(marca) <=100:
            self.__marca = marca 

    def set_modelo(self,modelo):
        if len(modelo) >= 5 and len(modelo) <=100:
            self.__modelo = modelo 

    def set_velocidade(self,velocidade):
        if velocidade == 0: 
            self.__velocidade = velocidade 

    def set_consumo(self,consumo):
        if consumo > 0: 
            self.__consumo = consumo      

    def acelerar(self,vel):
        if vel >0:
            self.__velocidade += vel

    def freiar(self,freiar):
        if freiar >0:
            self.__velocidade -= freiar
            if self.__velocidade < 0:
                self.__velocidade = 0
            

    def exibir(self):
        print(f"marca: {self.__marca}")
        print(f"modelo:{self.__modelo}")
        print(f"velocidade:{self.__velocidade}")
        print(f"consumo:{self.__consumo}")

class Carroautomatico(Carro):
    def __init__(self, marca, modelo, velocidade, consumo):
        super().__init__(marca, modelo, velocidade, consumo)
        self.__marcha = "p"

    def exibir(self):
        super().exibir()
        print(f"marcha{self.__marcha}")

c = Carro("wfafaw","gwgwga",200,231)
c.exibir()
a = Carroautomatico("fwafawf","gwgwg",200,200)
a.exibir()