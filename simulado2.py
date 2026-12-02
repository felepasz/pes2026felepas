
'''2 - Chamado, RegistroDeAbertura e Anotacao (1..1 e 0..N).
Objetivo: Implementar um relacionamento obrigatório (Composição) e um relacionamento de zero
a vários.
Classes: RegistroDeAbertura, Anotacao e Chamado.
Regras:
• A classe principal é Chamado. Ela tem um atributo titulo.
• Um Chamado deve ter exatamente um RegistroDeAbertura para ser criado (1..1).
• O __init__ do Chamado deve receber titulo, data_hora e descricao, e criar sua própria instância
de RegistroDeAbertura. O atributo chamado.registro nunca pode ser None.
• Um Chamado reúne anotações feitas depois: pode ainda não ter nenhuma e pode passar a ter
várias (0..N). A lista começa vazia.
• A classe RegistroDeAbertura deve ter data_hora e descricao. O método resumo() devolve esses
dois dados.
• A classe Anotacao deve ter texto e autor. Quem cria a anotação é o Chamado.
• Crie adicionar_anotacao(texto, autor) na classe Chamado. Este método cria uma Anotacao
e inclui na lista.
• Crie relato() na classe Chamado. Este método deve usar o resumo() do registro e as anotações.
Comprove o funcionamento da sua implementação no programa principal.
Veja, na figura abaixo, o Diagrama de Classes completo:'''

class RegistroDeAbertura:
    def __init__(self, data_hora, descricao):
        self.data_hora = data_hora
        self.descricao = descricao

    def __repr__(self):
        return f"Data: {self.data_hora} | Descricao: {self.descricao}"

    def resumo(self):
        return f"Data: {self.data_hora}\nDescricao: {self.descricao}"


class Anotacao:
    def __init__(self, texto, autor):
        self.texto = texto
        self.autor = autor

    def __repr__(self):
        return f"Anotacao: {self.texto} | Autor: {self.autor}"


class Chamado:
    def __init__(self, titulo, data_hora, descricao):
        self.titulo = titulo
        self.registro = RegistroDeAbertura(data_hora, descricao)
        self.anotacoes = []

    def __repr__(self):
        return f"Chamado: {self.titulo}"

    def adicionar_anotacao(self, texto, autor):
        anotacao = Anotacao(texto, autor)
        self.anotacoes.append(anotacao)

    def relato(self):
        resultado = f"CHAMADO: {self.titulo}\n"
        resultado = resultado + self.registro.resumo()

        resultado = resultado + "\n\nANOTACOES:\n"

        for anotacao in self.anotacoes:
            resultado = resultado + f"{anotacao.texto} - {anotacao.autor}\n"

        return resultado


# Programa principal

chamado1 = Chamado(
    "Computador nao liga",
    "01/12/2026 10:30",
    "Computador apresenta problemas ao iniciar"
)

chamado1.adicionar_anotacao(
    "Verificado o cabo de energia",
    "Felipe"
)

chamado1.adicionar_anotacao(
    "Problema pode estar na fonte",
    "Marcus"
)

print(chamado1)
print()
print(chamado1.relato())