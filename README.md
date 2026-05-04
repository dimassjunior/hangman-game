# 🎮 Jogo da Forca em Python

Este é um jogo da forca simples desenvolvido em Python, onde o jogador tenta adivinhar uma palavra secreta escolhendo letras até completar a palavra ou esgotar as tentativas.

---

## 📌 Funcionalidades

- Palavras escolhidas aleatoriamente
- Sistema de tentativas limitado
- Controle de letras já usadas
- Atualização dinâmica da palavra oculta
- Estrutura modular com funções separadas

---

## 🧠 Como o jogo funciona

- Uma palavra secreta é escolhida aleatoriamente
- O jogador vê a palavra mascarada com `_`
- A cada rodada, o jogador digita uma letra
- Se acertar, a letra aparece na palavra
- Se errar, perde uma tentativa
- O jogo termina quando:
  - A palavra é completada (vitória)
  - As tentativas chegam a 0 (derrota)

---

## 💻 Código

```python
import random


def inicializar_jogo():
    palavras = ["PYTHON", "PROGRAMACAO", "ESTRUTURA", "ALGORITMO", "DESENVOLVIMENTO"]
    
    palavra_secreta = random.choice(palavras)
    palavra_adivinhada = ["_" for _ in palavra_secreta]
    letras_tentadas = set()
    
    return palavra_secreta, palavra_adivinhada, letras_tentadas


def processar_tentativa(tentativa, palavra_secreta, palavra_adivinhada, letras_tentadas):
    letras_tentadas.add(tentativa)
    
    if tentativa in palavra_secreta:
        for i in range(len(palavra_secreta)):
            if palavra_secreta[i] == tentativa:
                palavra_adivinhada[i] = tentativa
        return True
    
    return False


def jogo():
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
```

---

## ▶️ Como Executar

1. Certifique-se de ter o **Python 3** instalado  
2. Salve o código em um arquivo, por exemplo:

```
jogo_forca.py
```

3. Execute no terminal:

```
python jogo_forca.py
```

---

## 🎯 Exemplo de Gameplay

```
Palavra: _ _ _ _ _ _
Letras tentadas: set()
Tentativas restantes: 6
Digite uma letra: A
Errou! A letra não está na palavra.
```

---

## ⚠️ Observações

- O jogo usa letras maiúsculas automaticamente
- Entrada inválida pode gerar comportamento inesperado (não tratado)
- Não há validação de caracteres especiais

---

## 🚀 Possíveis Melhorias

- Adicionar validação de entrada (apenas letras)
- Criar interface gráfica (GUI)
- Adicionar categorias de palavras
- Implementar dificuldade (mais ou menos tentativas)
- Sistema de pontuação

---