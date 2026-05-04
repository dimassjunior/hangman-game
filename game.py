import random


def inicializar_jogo():
    """
    Inicializa o jogo da forca.
    
    Returns:
        tuple: palavra secreta escolhida aleatoriamente,
               lista da palavra mascarada e conjunto de tentativas.
    """
    palavras = ["PYTHON", "PROGRAMACAO", "ESTRUTURA", "ALGORITMO", "DESENVOLVIMENTO"]
    
    palavra_secreta = random.choice(palavras)
    
    palavra_adivinhada = ["_" for _ in palavra_secreta]
    
    letras_tentadas = set()
    
    return palavra_secreta, palavra_adivinhada, letras_tentadas


def processar_tentativa(tentativa, palavra_secreta, palavra_adivinhada, letras_tentadas):
    """
    Processa a tentativa do jogador e atualiza o estado do jogo.
    
    Args:
        tentativa (str): letra escolhida pelo jogador
        palavra_secreta (str): palavra correta do jogo
        palavra_adivinhada (list): estado atual da palavra
        letras_tentadas (set): letras já tentadas
    
    Returns:
        bool: indica se a tentativa foi correta
    """
    
    # Set é usado para armazenar tentativas pois evita duplicatas automaticamente
    # e possui busca mais eficiente do que listas (estrutura hash)
    letras_tentadas.add(tentativa)
    
    if tentativa in palavra_secreta:
        for i in range(len(palavra_secreta)):
            if palavra_secreta[i] == tentativa:
                palavra_adivinhada[i] = tentativa
        return True
    
    return False


def jogo():
    """
    Função principal que controla o fluxo do jogo da forca.
    """
    palavra_secreta, palavra_adivinhada, letras_tentadas = inicializar_jogo()
    
    tentativas = 6
    
    while tentativas > 0 and "_" in palavra_adivinhada:
        
        print("\nPalavra:", " ".join(palavra_adivinhada))
        print("Letras tentadas:", letras_tentadas)
        print("Tentativas restantes:", tentativas)
        
        tentativa = input("Digite uma letra: ").upper()
        
        if tentativa in letras_tentadas:
            print("Você já tentou essa letra.")
            continue
        
        acerto = processar_tentativa(
            tentativa,
            palavra_secreta,
            palavra_adivinhada,
            letras_tentadas
        )
        
        if acerto:
            print("Boa! Letra correta.")
        else:
            print("Errou! A letra não está na palavra.")
            tentativas -= 1
    
    if "_" not in palavra_adivinhada:
        print("\nParabéns! Você venceu!")
        print("Palavra:", palavra_secreta)
    else:
        print("\nGame Over! Você perdeu.")
        print("Palavra era:", palavra_secreta)


# Inicia o jogo
jogo()