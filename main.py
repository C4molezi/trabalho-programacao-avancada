import sys
from indicadores import IndicadoresEscola, IndicadoresSituacao, IndicadoresMedias
from leitura import carregar_participantes
from relatorio import gravar_relatorio


if __name__ == "__main__":
    caminho_entrada = "dados/enem2025_cachoeira_do_sul.xlsx"
    caminho_saida = "saida/relatorio.txt"

    try:
        validos, invalidos = carregar_participantes(caminho_entrada)
    except FileNotFoundError as e:
        print(f"Erro: {e}")
        sys.exit(1)
    except ValueError as e:  # ex.: aba 'Notas' inexistente
        print(f"Erro ao ler a planilha: {e}")
        sys.exit(1)

    indicadores = [
        IndicadoresMedias('Indicadores de Médias'),
        IndicadoresSituacao('Indicadores por Situação'),
        IndicadoresEscola('Indicadores por Escola'),
    ]

    # Polimorfismo: mesma chamada, comportamento de cada classe filha
    resultados = [(ind.titulo, ind.calcular(validos)) for ind in indicadores]

    gravar_relatorio(caminho_saida, caminho_entrada, validos, invalidos, resultados)
    print(f"Relatório gravado em {caminho_saida} "
          f"({len(validos)} válidas, {len(invalidos)} inválidas).")
