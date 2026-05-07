from maquinas import Esteira

print("="*10,"CONFIGURAÇÃO DO CHÃO DE FABRICA", "="*10)

tag_digitada: str = input("Digite a tag  esteira: ")
vel_maxima: int = int(input("Qual velocidade maxima da esteira? "))


#criando objeto da esteira

minha_esteira = Esteira(tag_digitada, vel_maxima)

print(f"\n Esteira {minha_esteira.codigo_tag} instalada com Sucesso!")


print("="*10,"PROGRAMA PRINCIPAL","="*10)

while True:
    print("="*10, "PAINEL DE OPERADOR","="*10)
    print("="*5,"1 - Ligar Esteira", "="*5)
    print("="*5,"2 - Ajustar Velocidade", "="*5)
    print("="*5,"3 - Desligar Esteira", "="*5)
    print("="*5,"0 - SAIR", "="*5)

    op: str = input("Digite uma opção")

    if op == '1':
        senha: str = input("Digite a senha do operador: ")
        #chamando metodo herdado da classe máquina
        minha_esteira.ligar(senha)
    elif op == '2':
        nova_velo: int = int(input("Digite uma nova velocidade: "))
        #chamando método da classe filha(esteira)
        minha_esteira.ajustar_velocidade(nova_velo)

    elif op == '3':
        #chamando método da classe mãe
        minha_esteira.desligar()
    elif op == '0':
        print("Saindo do sistema...")

    else:
        op: str = input("Opção inválida! \n tente novamente: ")


