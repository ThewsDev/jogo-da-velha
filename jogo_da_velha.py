import tkinter as tk
import os, sys
from random import choice
from pygame import event, mixer
resource_path = lambda path: os.path.join(getattr(sys, '_MEIPASS', os.path.abspath(".")), path)

class JogoDaVelha:
    def __init__(self):
        mixer.init()
        self.celula = 500 // 4
        self.offset = (500 - 370) // 2
        self.janela = tk.Tk()
        self.janela.resizable(False, False)
        self.janela.title('Jogo da Velha')
        self.tabuleiro = [[None for l in range(3)] for l in range(3)]
        self.jogador_atual = choice(['X', 'O'])
        self.fim_jogo = False
        self.imagem = {'X':tk.PhotoImage(file=resource_path('assets/img/x-mn.png')), 'O':tk.PhotoImage(file=resource_path('assets/img/o-mn.png')), 'T':tk.PhotoImage(file=resource_path('assets/img/thewsdev.png'))}
        self.canvas = tk.Canvas(self.janela, width=500, height=500, background='#100f24')
        self.canvas.pack()
        self.criar_tabuleiro()
        if self.jogador_atual == 'O': self.inteli_artificial()
        self.criar_texto = self.canvas.create_text(250, 480, text=f'JOGADOR: {self.jogador_atual}', fill='#edeada', font=('Courier New', 16, 'bold'))
        self.canvas.create_image(250,10, image=(self.imagem['T']))
        self.canvas.bind('<Button-1>', self.clicar)

    def criar_tabuleiro(self):
        for linhas in range(1, 3):
            self.canvas.create_line(self.offset, self.offset + linhas * self.celula, self.offset + self.celula * 3, self.offset + linhas * self.celula, width=20, fill='#edeada', capstyle=tk.ROUND)
            self.canvas.create_line(self.offset + linhas * self.celula, self.offset, self.offset + linhas * self.celula, self.offset + self.celula * 3, width=20, fill='#edeada', capstyle=tk.ROUND)

    def clicar(self, evento):
        clique_y = int((evento.y - self.offset) // self.celula)
        clique_x = int((evento.x - self.offset) // self.celula)
        if 0 <= clique_x < 3 and 0 <= clique_y < 3:
            if self.tabuleiro[clique_y][clique_x] is None:  
                centro_y = self.offset + clique_y * self.celula + self.celula // 2
                centro_x = self.offset + clique_x * self.celula + self.celula // 2
                self.canvas.create_image(centro_x, centro_y, image=(self.imagem[self.jogador_atual]))
                mixer.music.load(resource_path('assets/audio/click.mp3'))
                mixer.music.play()
                if self.jogador_atual == 'X':
                    self.tabuleiro[clique_y][clique_x] = 'X'
                    self.jogador_atual = 'O'
                    self.verificar_vencedor()
                    self.inteli_artificial()
                else:
                    self.tabuleiro[clique_y][clique_x] = 'O'
                    self.jogador_atual = 'X'
                self.canvas.image = self.imagem
                self.canvas.itemconfig(self.criar_texto, text=f'JOGADOR: {self.jogador_atual}')
                self.verificar_vencedor()

    def inteli_artificial(self):
        if self.fim_jogo: return
        jogadas = [(i, j) for i in range(3) for j in range(3) if self.tabuleiro[i][j] is None]
        def pode_vencer(jogador):
            for i, j in jogadas:
                self.tabuleiro[i][j] = 'O'
                vencer = self.inteli_verifica_vencedor(jogador)
                self.tabuleiro[i][j] = None
                if vencer:
                    return (i, j)
            return None
        check = pode_vencer('O') or pode_vencer('X') or choice(jogadas)
        x_posiçao, y_posiçao = [self.offset + p * self.celula + 1 for p in [check[1], check[0]]]
        self.canvas.after(500, lambda: self.clicar(type('Event', (), {'x': x_posiçao, 'y': y_posiçao})))

    def inteli_verifica_vencedor(self, jogador):
        linhas = any(all(self.tabuleiro[i][j] == jogador for j in range(3)) for i in range(3))
        colunas = any(all(self.tabuleiro[j][i] == jogador for j in range(3)) for i in range(3))
        diagonais = (all(self.tabuleiro[i][i] == jogador for i in range(3)) or all(self.tabuleiro[i][2-i] == jogador for i in range(3)))
        return linhas or colunas or diagonais

    def verificar_vencedor(self): 
        for i in range(3):
            if self.tabuleiro[i][0] == self.tabuleiro[i][1] == self.tabuleiro[i][2] and self.tabuleiro[i][0] is not None:
                self.mostrar_vencedor(self.tabuleiro[i][0], [(i, 0), (i, 1), (i, 2)])
                return
            if self.tabuleiro[0][i] == self.tabuleiro[1][i] == self.tabuleiro[2][i] and self.tabuleiro[0][i] is not None:
                self.mostrar_vencedor(self.tabuleiro[0][i], [(0, i), (1, i), (2, i)])
                return
        if self.tabuleiro[0][0] == self.tabuleiro[1][1] == self.tabuleiro[2][2] and self.tabuleiro[0][0] is not None:
            self.mostrar_vencedor(self.tabuleiro[0][0], [(0, 0), (1, 1), (2, 2)])
            return
        if self.tabuleiro[0][2] == self.tabuleiro[1][1] == self.tabuleiro[2][0] and self.tabuleiro[0][2] is not None:
            self.mostrar_vencedor(self.tabuleiro[0][2], [(0, 2), (1, 1), (2, 0)])
            return
        if all([all(linha) for linha in self.tabuleiro]):
            self.mostrar_empate()
            return

    def mostrar_vencedor(self, jogador, posiçao):
        self.fim_jogo = True
        mixer.music.load(resource_path('assets/audio/linha.mp3'))
        mixer.music.play()
        self.canvas.itemconfig(self.criar_texto, text=f'VITÓRIA DO {jogador}!')
        self.canvas.unbind('<Button-1>')
        self.desenhar_linha_vencedor(posiçao)
        self.janela.update()
        self.janela.after(2000, lambda: (self.janela.destroy(), self.__init__()))
    
    def mostrar_empate(self):
        self.fim_jogo = True
        self.canvas.itemconfig(self.criar_texto, text=f'EMPATE!')
        self.canvas.unbind('<Button-1>')
        self.janela.update()
        self.janela.after(2000, lambda: (self.janela.destroy(), self.__init__()))

    def desenhar_linha_vencedor(self, pos):
        centro_x1, centro_y1 = [self.offset + v * self.celula + self.celula // 2 for v in [pos[0][1], pos[0][0]]]
        centro_x2, centro_y2 = [self.offset + v * self.celula + self.celula // 2 for v in [pos[2][1], pos[2][0]]]
        desl_x, desl_y = (centro_x2 - centro_x1), (centro_y2 - centro_y1)
        margem = self.celula / 2.2
        dir_x, dir_y = desl_x / (dist:=max((desl_x**2 + desl_y**2)**0.5, 1)), desl_y / dist
        self.x1_extense, self.y1_extense = [c - d * margem for c, d in [(centro_x1, dir_x), (centro_y1, dir_y)]]
        self.x2_extense, self.y2_extense = [c + d * margem for c, d in [(centro_x2, dir_x), (centro_y2, dir_y)]]
        cor = '#c74634' if self.jogador_atual != 'X' else '#5d8d60'
        self.line = self.canvas.create_line(self.x1_extense, self.y1_extense, self.x2_extense, self.y2_extense, width=20, fill=cor, capstyle=tk.ROUND)
        self.animar()
        
    def animar(self, passo=0, passos=20):
        if passo > passos: return
        self.canvas.coords(self.line, self.x1_extense, self.y1_extense, self.x1_extense + (self.x2_extense-self.x1_extense) * (frame:=passo/passos), self.y1_extense + (self.y2_extense-self.y1_extense) * frame)
        self.canvas.after(10, lambda: self.animar(passo + 1))

    def run(self):
        self.janela.mainloop()

if __name__ == "__main__":
    jogo = JogoDaVelha()
    jogo.run()
