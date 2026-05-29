# Sistema de Gerenciamento de Tarefas
# Desenvolvido em Python utilizando Tkinter

# Importação das bibliotecas
import tkinter as tk
from tkinter import messagebox
import json
import os

# Classe principal do sistema
class SistemaTarefas:

    # Método construtor
    def __init__(self, root):

        # Configuração da janela principal
        self.root = root
        self.root.title("Sistema de Tarefas")
        self.root.geometry("700x500")
        self.root.config(bg="#f0f0f0")

        # Lista das tarefas
        self.tarefas = []

        # Índice da tarefa selecionada
        self.indice_selecionado = None

        # Carrega tarefas salvas
        self.carregar_tarefas()

        # Título do sistema
        titulo = tk.Label(
            root,
            text="GERENCIADOR DE TAREFAS",
            font=("Arial", 20, "bold"),
            bg="#f0f0f0",
            fg="#333"
        )

        titulo.pack(pady=10)

        # Frame do campo de entrada
        frame_input = tk.Frame(root, bg="#f0f0f0")
        frame_input.pack(pady=10)

        # Campo para digitar tarefa
        self.entrada_tarefa = tk.Entry(
            frame_input,
            width=40,
            font=("Arial", 12)
        )

        self.entrada_tarefa.grid(row=0, column=0, padx=10)

        # Botão adicionar
        botao_adicionar = tk.Button(
            frame_input,
            text="Adicionar",
            width=12,
            bg="#4CAF50",
            fg="white",
            command=self.adicionar_tarefa
        )

        botao_adicionar.grid(row=0, column=1)

        # Lista visual das tarefas
        self.lista_tarefas = tk.Listbox(
            root,
            width=70,
            height=15,
            font=("Arial", 12)
        )

        self.lista_tarefas.pack(pady=20)

        # Evento ao selecionar tarefa
        self.lista_tarefas.bind(
            "<<ListboxSelect>>",
            self.selecionar_tarefa
        )

        # Frame dos botões inferiores
        frame_botoes = tk.Frame(root, bg="#f0f0f0")
        frame_botoes.pack()

        # Botão editar
        botao_editar = tk.Button(
            frame_botoes,
            text="Editar",
            width=15,
            bg="#2196F3",
            fg="white",
            command=self.editar_tarefa
        )

        botao_editar.grid(row=0, column=0, padx=5)

        # Botão concluir
        botao_concluir = tk.Button(
            frame_botoes,
            text="Concluir",
            width=15,
            bg="#9C27B0",
            fg="white",
            command=self.concluir_tarefa
        )

        botao_concluir.grid(row=0, column=1, padx=5)

        # Botão excluir
        botao_excluir = tk.Button(
            frame_botoes,
            text="Excluir",
            width=15,
            bg="#f44336",
            fg="white",
            command=self.excluir_tarefa
        )

        botao_excluir.grid(row=0, column=2, padx=5)

        # Atualiza a lista na tela
        self.atualizar_lista()

    # Função para adicionar tarefa
    def adicionar_tarefa(self):

        tarefa = self.entrada_tarefa.get()

        # Verifica se o campo está vazio
        if tarefa == "":

            messagebox.showwarning(
                "Aviso",
                "Digite uma tarefa."
            )

            return

        # Adiciona tarefa na lista
        self.tarefas.append({
            "texto": tarefa,
            "concluida": False
        })

        # Salva tarefas
        self.salvar_tarefas()

        # Atualiza interface
        self.atualizar_lista()

        # Limpa campo
        self.entrada_tarefa.delete(0, tk.END)

    # Função para selecionar tarefa
    def selecionar_tarefa(self, event):

        try:
            indice = self.lista_tarefas.curselection()[0]
            self.indice_selecionado = indice

        except:
            self.indice_selecionado = None

    # Função para editar tarefa
    def editar_tarefa(self):

        if self.indice_selecionado is None:

            messagebox.showwarning(
                "Aviso",
                "Selecione uma tarefa."
            )

            return

        novo_texto = self.entrada_tarefa.get()

        if novo_texto == "":

            messagebox.showwarning(
                "Aviso",
                "Digite o novo texto."
            )

            return

        # Atualiza o texto da tarefa
        self.tarefas[self.indice_selecionado]["texto"] = novo_texto

        # Salva alterações
        self.salvar_tarefas()

        # Atualiza lista
        self.atualizar_lista()

        # Limpa campo
        self.entrada_tarefa.delete(0, tk.END)

    # Função para concluir tarefa
    def concluir_tarefa(self):

        if self.indice_selecionado is None:

            messagebox.showwarning(
                "Aviso",
                "Selecione uma tarefa."
            )

            return

        # Alterna status da tarefa
        status_atual = self.tarefas[self.indice_selecionado]["concluida"]

        self.tarefas[self.indice_selecionado]["concluida"] = not status_atual

        # Salva alterações
        self.salvar_tarefas()

        # Atualiza lista
        self.atualizar_lista()

    # Função para excluir tarefa
    def excluir_tarefa(self):

        if self.indice_selecionado is None:

            messagebox.showwarning(
                "Aviso",
                "Selecione uma tarefa."
            )

            return

        # Remove tarefa da lista
        del self.tarefas[self.indice_selecionado]

        # Salva alterações
        self.salvar_tarefas()

        # Atualiza lista
        self.atualizar_lista()

    # Atualiza a lista visual
    def atualizar_lista(self):

        # Limpa a lista atual
        self.lista_tarefas.delete(0, tk.END)

        # Adiciona tarefas novamente
        for tarefa in self.tarefas:

            texto = tarefa["texto"]

            if tarefa["concluida"]:
                texto += "  ✔"

            self.lista_tarefas.insert(tk.END, texto)

    # Salva tarefas em arquivo JSON
    def salvar_tarefas(self):

        with open("tarefas.json", "w") as arquivo:

            json.dump(
                self.tarefas,
                arquivo,
                indent=4
            )

    # Carrega tarefas do arquivo JSON
    def carregar_tarefas(self):

        if os.path.exists("tarefas.json"):

            with open("tarefas.json", "r") as arquivo:

                self.tarefas = json.load(arquivo)

# Inicialização do sistema
root = tk.Tk()

app = SistemaTarefas(root)

root.mainloop()
