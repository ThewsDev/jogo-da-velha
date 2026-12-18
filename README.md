# Jogo da Velha

Jogo acadêmico, desenvolvido em Python com Tkinter. Dois jogadores um contra o outro no mesmo computador, com efeitos sonoros e animação de vitória.

## O que o jogo faz

- Modo para **dois jogadores** no mesmo computador, jogando de **X** e de **O** com o mouse.
- Sorteia aleatoriamente quem começa a cada partida.
- Mostra no abaixo de quem é a vez.
- Detecta vitória (linhas, colunas e diagonais) e empate.
- Desenha uma linha animada sobre a sequência vencedora.
- Toca um som a cada jogada e outro quando alguém vence.
- Reinicia sozinho a partida 2 segundos depois da vitória ou do empate.

## Como jogar

1. Abra o jogo (veja [Como Instalar e Jogar](#como-instalar-e-jogar)).
2. Veja no abaixo da janela de quem é a vez (`JOGADOR: X` ou `JOGADOR: O`).
3. Clique em uma casa vazia do tabuleiro para marcar o símbolo do jogador da vez.
4. Os jogadores revezam, uma jogada por vez.
5. Ganha quem completar três casas seguidas na horizontal, vertical ou diagonal.
6. Se o tabuleiro encher sem vencedor, a partida termina em **EMPATE!**.

> Clicar em uma casa já ocupada não faz nada.

### Mensagens na tela

| Mensagem | Quando aparece |
|----------|----------------|
| `JOGADOR: X` | É a vez do X |
| `JOGADOR: O` | É a vez do O |
| `VITÓRIA DO X!` | O X completou uma linha |
| `VITÓRIA DO O!` | O O completou uma linha |
| `EMPATE!` | O tabuleiro encheu sem vencedor |

### Cores da linha vencedora

| Cor | Significa |
|-----|-----------|
| 🔴 Vermelha | Vitória do **X** |
| 🟢 Verde | Vitória do **O** |

## Como instalar e Jogar

### Instalação

O jogo já vem compilado na pasta `bin/`, então não precisa instalar Python nem bibliotecas.

1. Baixe o arquivo [aqui](https://github.com/ThewsDev/jogo-da-velha/raw/main/bin/jogo_da_velha.exe).
2. Dê dois cliques no arquivo baixado para abrir o jogo.
3. Se o Windows mostrar "O Windows protegeu o computador", clique em **Mais informações → Executar assim mesmo**.

## <picture> <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/vscode/vscode-original.svg" width="23" align="absmiddle" /> </picture> Executar no VS Code

### 1. Instalar o Python

Baixe o Python em [python.org/downloads](https://www.python.org/downloads/windows/) e instale. use a **versão 3.12**.

> No Windows, na primeira tela do instalador, marque a opção **"Add Python to PATH"** antes de clicar em *Install Now*. Sem isso, o comando `python` não funciona no terminal.

O Tkinter já vem junto com o Python.

Para conferir se deu certo, abra o terminal e rode:

```bash
python --version
```

### 2. Instalar a biblioteca necessária

No terminal do VS Code (`Ctrl + '`), dentro da pasta do projeto:

```bash
pip install -r requirements.txt
```

> O `pygame` é usado apenas para tocar os sons.

### 3. Executar

```bash
python jogo_da_velha.py
```

> Rode o comando **de dentro da pasta do projeto**. O jogo procura as imagens e os sons em `assets/` a partir da pasta atual; se for executado de outro lugar, ele não encontra os arquivos e fecha com erro.

## Limitações

- Só existe o modo para **dois jogadores** no mesmo computador: não há jogo contra o computador nem jogo online.
- Não é possível escolher quem começa: o primeiro jogador é sorteado.
- Não há placar, menu nem botão para reiniciar ou sair (feche a janela).
- A janela tem tamanho fixo e não pode ser redimensionada.
