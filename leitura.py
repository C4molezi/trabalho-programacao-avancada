import os
import pandas as pd
from modelos import Participante, RegistroErro

CAMPOS_NOTAS = ["nota_cn", "nota_ch", "nota_lc", "nota_mt", "nota_redacao"]


def _converter(dados, campo, tipo):
    """Lê e converte um campo da linha, com mensagens de erro claras."""
    if campo not in dados:
        raise ValueError(f"Coluna '{campo}' ausente.")
    valor = dados[campo]
    if pd.isna(valor):
        raise ValueError(f"Campo '{campo}' vazio.")
    try:
        return tipo(valor)
    except (TypeError, ValueError):
        raise ValueError(f"Valor inválido em '{campo}': {valor!r}.")


def _inscricao_segura(dados):
    """Tenta obter a inscrição para o registro de erro; None se não for possível."""
    try:
        return int(dados.get('inscricao'))
    except (TypeError, ValueError):
        return None


def carregar_participantes(caminho_arquivo_xlsx):
    if not os.path.exists(caminho_arquivo_xlsx):
        raise FileNotFoundError(f"Arquivo '{caminho_arquivo_xlsx}' não encontrado.")

    df = pd.read_excel(caminho_arquivo_xlsx, sheet_name='Notas')
    tabela = df.to_dict(orient="records")

    validos = []
    invalidos = []
    for linha, dados in enumerate(tabela, start=1):
        try:
            participante = Participante(
                inscricao=_converter(dados, 'inscricao', int),
                escola=('não informada' if pd.isna(dados.get('escola')) else str(dados['escola'])),
                nota_cn=_converter(dados, 'nota_cn', float),
                nota_ch=_converter(dados, 'nota_ch', float),
                nota_lc=_converter(dados, 'nota_lc', float),
                nota_mt=_converter(dados, 'nota_mt', float),
                nota_redacao=_converter(dados, 'nota_redacao', float),
            )
            validos.append(participante)
        except Exception as e:
            invalidos.append(
                RegistroErro(linha=linha, inscricao=_inscricao_segura(dados), motivo=str(e)) # type: ignore
            )

    return validos, invalidos
