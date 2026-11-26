import os
from modelos import RegistroErro, Participante


def gravar_relatorio(
    caminho_saida: str,
    arquivo_lido: str,
    validos: list[Participante],
    invalidos: list[RegistroErro],
    resultados_indicadores: list[tuple[str, list[str]]],
) -> None:
    """Grava o relatório final em UTF-8.

    resultados_indicadores: lista de (título do indicador, linhas de texto).
    """
    pasta = os.path.dirname(caminho_saida)
    if pasta:
        os.makedirs(pasta, exist_ok=True)

    total_validos = len(validos)
    total_invalidos = len(invalidos)

    with open(caminho_saida, mode="w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("RELATÓRIO DE PROCESSAMENTO - ENEM CACHOEIRA DO SUL\n")
        f.write("=" * 60 + "\n")
        f.write(f"Arquivo lido: {arquivo_lido}\n\n")

        f.write("-" * 60 + "\n1. RESUMO QUANTITATIVO\n" + "-" * 60 + "\n")
        f.write(f"Total de linhas lidas: {total_validos + total_invalidos}\n")
        f.write(f"Linhas válidas:        {total_validos}\n")
        f.write(f"Linhas inválidas:      {total_invalidos}\n")

        f.write("-" * 60 + "\n2. INDICADORES CALCULADOS\n" + "-" * 60 + "\n")
        if resultados_indicadores:
            for titulo, linhas in resultados_indicadores:
                f.write(f"[{titulo}]\n")
                for linha in linhas:
                    f.write(f"  {linha}\n")
                f.write("\n")
        else:
            f.write("Nenhum indicador calculado.\n\n")

        f.write("-" * 60 + "\n3. REGISTROS INVÁLIDOS\n" + "-" * 60 + "\n")
        if invalidos:
            for erro in invalidos:
                f.write(f"Linha {erro.linha}: {erro.motivo}\n")
        else:
            f.write("Nenhuma linha é inválida.\n")
