import numpy as np


class Indicadores:
    def __init__(self, titulo: str):
        self.titulo = titulo  # passa pelo setter, que valida

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, novo_titulo):
        if not isinstance(novo_titulo, str) or novo_titulo.strip() == '':
            raise ValueError("O título deve ser uma string não vazia.")
        self._titulo = novo_titulo.strip()

    def calcular(self, participantes) -> list[str]:
        """Retorna linhas de texto prontas para o relatório."""
        raise NotImplementedError("O método calcular() deve ser implementado nas classes filhas.")


class IndicadoresMedias(Indicadores):
    """Média, mínimo e máximo das médias gerais (NumPy) e filtro booleano de médias < 450."""

    def calcular(self, participantes) -> list[str]:
        if not participantes:
            return ["Sem participantes válidos para calcular médias."]
        
        medias = np.array([p.media_geral for p in participantes])
        abaixo_de_450 = medias[medias < 450]  # máscara booleana
        return [
            f"Média geral: {np.mean(medias):.2f}",
            f"Mínimo: {np.min(medias):.2f}",
            f"Máximo: {np.max(medias):.2f}",
            f"Participantes com média abaixo de 450: {len(abaixo_de_450)}"
        ]


class IndicadoresSituacao(Indicadores):
    """Conta aptos e não aptos ao ProUni com máscaras booleanas."""

    def calcular(self, participantes) -> list[str]:
        situacoes = np.array([p.situacao for p in participantes])
        return [
            f"Aptos ao ProUni: {int(np.sum(situacoes == 'Apto ao ProUni'))}",
            f"Não aptos: {int(np.sum(situacoes == 'Não apto'))}",
        ]


class IndicadoresEscola(Indicadores):
    """Quantidade e média geral por tipo de escola, com máscaras booleanas."""

    TIPOS = ("pública", "privada", "não informada")

    def calcular(self, participantes) -> list[str]:
        escolas = np.array([p.escola for p in participantes])
        medias = np.array([p.media_geral for p in participantes])
        linhas = []

        for tipo in self.TIPOS:
            mascara = escolas == tipo # Marca como True participantes do tipo de escola atual
            qtd = int(np.sum(mascara)) # Conta quantos True existem na máscara, ou seja, quantos participantes são do tipo de escola atual
            media = f"{np.mean(medias[mascara]):.2f}" if qtd else "—" # Calcula a média das médias gerais dos participantes do tipo de escola atual, se houver algum; caso contrário, coloca "—"
            linhas.append(f"Escola {tipo}: {qtd} participante(s), média {media}")

        return linhas
