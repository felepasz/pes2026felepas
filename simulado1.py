
'''1 - Bancada e Notebook (0..1).
Objetivo: Implementar um relacionamento opcional simples.
Classes: Notebook e Bancada.
Regras:
• A classe principal é Bancada. Ela tem um atributo numero (ex.: "B-03").
• Uma Bancada pode ter zero ou um Notebook. Ela começa sem notebook (0..1).
• A classe Notebook deve ter os atributos patrimonio e marca.
• Crie um método na Bancada chamado colocar(notebook). Se a bancada estiver vazia, associe
o notebook e retorne True. Se já houver notebook, não troque e retorne False.
• Crie um método retirar() que desfaz a associação e volta notebook_atual para None.
Observação: o notebook não é criado pela bancada. Ele já existe no patrimônio e vem de fora: pode
ser colocado na bancada ou ficar guardado, sem bancada.
Comprove o funcionamento da sua implementação no programa principal.
Veja, na figura abaixo, o Diagrama de Classes completo'''

class Notebook:
    def __init__(self, patrimonio, marca):
        self.patrimonio = patrimonio
        self.marca = marca

    def __repr__(self):
        return f"Notebook: {self.marca} - Patrimonio: {self.patrimonio}"


class Bancada:
    def __init__(self, numero):
        self.numero = numero
        self.notebook_atual = None

    def __repr__(self):
        return f"Bancada {self.numero} - Notebook: {self.notebook_atual}"

    def colocar(self, notebook):
        if self.notebook_atual is None:
            self.notebook_atual = notebook
            return True
        else:
            return False

    def retirar(self):
        self.notebook_atual = None


# Programa principal
notebook1 = Notebook(101, "Dell")
notebook2 = Notebook(102, "Lenovo")

bancada1 = Bancada("B-03")

print(bancada1)

print(bancada1.colocar(notebook1))
print(bancada1)

print(bancada1.colocar(notebook2))
print(bancada1)

bancada1.retirar()
print(bancada1)
