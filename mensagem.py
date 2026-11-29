import os
import sys
import time
import random
import shutil

NOME = "Day"  # Altere o nome aqui

RESET = "\033[0m"
VERDE = "\033[38;5;82m"
CIANO = "\033[38;5;51m"
ROXO = "\033[38;5;141m"
BRANCO = "\033[97m"
AMARELO = "\033[38;5;220m"
CINZA = "\033[90m"

def limpar():
    print("\033[2J\033[H", end="")

def centralizar(texto, cor=BRANCO):
    largura = shutil.get_terminal_size((80, 24)).columns
    print(cor + texto.center(largura) + RESET)

def digitar(texto, cor=BRANCO, velocidade=0.035):
    for caractere in texto:
        print(cor + caractere + RESET, end="", flush=True)
        time.sleep(velocidade)
    print()

def esperar(tempo=1):
    time.sleep(tempo)

def cena(numero, titulo, mensagens, cor=CIANO):
    limpar()
    print("\n")
    centralizar("N O V A  //  EXPERIÊNCIA DIGITAL", ROXO)
    centralizar("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", CINZA)
    print()
    centralizar(f"SEQUÊNCIA {numero} // {titulo}", CIANO)
    print()

    for mensagem in mensagens:
        print()
        digitar("   " + mensagem, cor)
        esperar(0.8)

    esperar(2)

def matrix():
    limpar()
    centralizar("TRANSMISSÃO RECEBIDA", VERDE)
    print("\n")

    caracteres = "01アイウエオカキクケコ<>[]{}"
    largura = shutil.get_terminal_size((80, 24)).columns

    for _ in range(9):
        linha = "".join(
            random.choice(caracteres)
            for _ in range(min(largura-8, 60))
        )
        centralizar(linha, VERDE)
        esperar(0.15)

    esperar(1)

def main():
    try:
        limpar()

        print("\n\n")
        centralizar("╔══════════════════════════════════════╗", VERDE)
        centralizar("║                                      ║", VERDE)
        centralizar("║             SISTEMA NOVA             ║", VERDE)
        centralizar("║                                      ║", VERDE)
        centralizar("║          UMA MENSAGEM ESPECIAL       ║", VERDE)
        centralizar("║                                      ║", VERDE)
        centralizar("╚══════════════════════════════════════╝", VERDE)

        print()
        centralizar("UMA PEQUENA EXPERIÊNCIA FEITA COM CÓDIGO", CINZA)
        esperar(2)

        limpar()
        digitar("Inicializando ambiente NOVA...", CIANO)

        for i in range(31):
            barra = "█" * (i+1) + "░" * (30-i)
            print(
                f"\r{VERDE}[{barra}] {int((i+1)/30*100)}%{RESET}",
                end="",
                flush=True
            )
            esperar(0.045)

        print("\n")
        digitar("SISTEMA INICIADO COM SUCESSO", VERDE)
        esperar(1)

        matrix()

        cena("02", "O MUNDO DA PROGRAMAÇÃO", [
            "Toda grande ideia começa com um primeiro passo.",
            "Às vezes, esse primeiro passo é apenas uma linha de código."
        ])

        cena("03", "O UNIVERSO DA TECNOLOGIA", [
            "Python. Linux. Inteligência artificial. Robótica.",
            "Um universo de conhecimento esperando para ser explorado.",
            "A tecnologia dá vida à nossa imaginação."
        ], BRANCO)

        cena("04", "NUNCA PARE DE APRENDER", [
            "Continue curiosa. Faça perguntas. Explore.",
            "Cada erro é uma oportunidade de aprender.",
            "Sua imaginação não tem limites."
        ], ROXO)

        cena("05", "UMA MENSAGEM PARA VOCÊ", [
            f"Olá, {NOME}!",
            "Este pequeno universo digital foi criado para você.",
            "Continue aprendendo, criando e sendo você mesma.",
            "O futuro pertence a quem tem coragem de explorar."
        ], AMARELO)

        limpar()
        print("\n\n")

        centralizar("╔══════════════════════════════════════╗", ROXO)
        centralizar("║                                      ║", ROXO)
        centralizar("║        TRANSMISSÃO FINALIZADA        ║", ROXO)
        centralizar("║                                      ║", ROXO)
        centralizar("╚══════════════════════════════════════╝", ROXO)

        print()
        centralizar("PROJETO NOVA // 2026", VERDE)
        centralizar("FIM DA TRANSMISSÃO", CINZA)
        print("\n")

    except KeyboardInterrupt:
        print("\n\n" + VERDE + "Transmissão interrompida." + RESET)

if __name__ == "__main__":
    main()
