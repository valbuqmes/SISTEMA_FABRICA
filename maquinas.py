class Maquina:
    def __init__(self, codigo_tag):
        self.codigo_tag = codigo_tag


        #encapsulamento
        self.__ativa = False

    #metodo seguro
    def ligar(self, senha_operador):
        if senha_operador == "1234":
            self.__ativa = True
            print(f"\n[SISTEMA] Máquina {self.codigo_tag} LIGADA")
        else:
            print("\n[ERRO] Senha Incorreta! Máquina bloqueada.")

    def desligar(self):
        self.__ativa = False
        print(f"[SISTEMA] Máquina {self.codigo_tag} desligada.")
    

    #metodo GETTER para outras classes saberem se está ligada!
    def is_ativa(self):
        return self.__ativa
    


class Esteira(Maquina):
    def __init__(self, codigo_tag, velocidade_maxima):
        super().__init__(codigo_tag)
        self.velocidae_maxima = velocidade_maxima
        self.velocidade_atual = 0

    def ajustar_velocidade(self, nova_velocidade):
        #a esteira só pode mudar a velocidade se ela estiver ligada
        if self.is_ativa():
            if nova_velocidade <= self.velocidae_maxima:
                self.velocidae_atual = nova_velocidade
                print(f"[ESTEIRA] {self.codigo_tag} Rodando a velocidade: {self.velocidade_atual}")
            else:
                print(f"[ALERTA] a velocidade maxima permitida {self.velocidae_maxima}")
        else:
            print(f"[ERRO] A esteira {self.codigo_tag} está desligada!")







# criando objeto
#esteira = Esteira(12319, 55)

# tentando ajustar desligada
#esteira.ajustar_velocidade(45)

# ligando
#esteira.ligar("1234")

# ajustando velocidade
#esteira.ajustar_velocidade(45)