# Importação da biblioteca colorama
from colorama import init, Fore, Style

# Inicializa o colorama (necessário para funcionar corretamente no terminal)
init(autoreset=True)

# Lista com os níveis do reservatório (simulação)
niveis = [
    "Nível 1 - Muito baixo (crítico)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (alerta)"
]

# Função responsável por definir a cor de acordo com o nível
def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Fore.WHITE

# Função que simula o monitoramento do reservatório
def monitorar_reservatorio():
    print("=== Monitoramento do Reservatório ===\n")

    for i in range(len(niveis)):
        nivel_atual = i + 1
        cor = definir_cor(nivel_atual)

        print(cor + niveis[i])

    # Restaura o estilo padrão do terminal
    print(Style.RESET_ALL)
    print("\nMonitoramento finalizado.")

# Executa o programa
monitorar_reservatorio()
