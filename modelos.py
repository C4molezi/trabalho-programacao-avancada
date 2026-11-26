import pandas as pd
import numpy as np


class Participante:
    def __init__(self, inscricao: int, escola: str, nota_cn: float, nota_ch: float, nota_lc: float, nota_mt: float, nota_redacao: float):
        self._inscricao = inscricao
        self._escola = escola.strip().lower()
        self._nota_cn = nota_cn
        self._nota_ch = nota_ch
        self._nota_lc = nota_lc
        self._nota_mt = nota_mt
        self._nota_redacao = nota_redacao

        # Validação dos dados
        self.__validar_dados()

    def __validar_dados(self):
        if not isinstance(self._inscricao, int) or self._inscricao < 0:
            raise ValueError("A inscrição deve ser um número inteiro positivo.")
        if self._escola == '':
            raise ValueError("A escola não pode ser uma string vazia.")
        if self._escola not in ["pública", "privada", "não informada"]:
            raise ValueError("A escola deve ser 'pública', 'privada' ou 'não informada'.")
        for nota in [self._nota_cn, self._nota_ch, self._nota_lc, self._nota_mt, self._nota_redacao]:
            if pd.isna(nota):
                raise ValueError("As notas não podem ser NaN.")
            if nota < 0 or nota > 1000:
                raise ValueError("As notas devem estar entre 0 e 1000.")

    # Propertys e Setters
    @property
    def inscricao(self):
        return self._inscricao

    @inscricao.setter
    def inscricao(self, nova_inscricao):
        if not isinstance(nova_inscricao, int) or nova_inscricao < 0:
            raise ValueError("A inscrição deve ser um número inteiro positivo.")
        self._inscricao = nova_inscricao

    @property
    def escola(self):
        return self._escola

    @escola.setter
    def escola(self, nova_escola):
        if not isinstance(nova_escola, str):
            raise ValueError("A escola deve ser uma string.")
        nova_escola = nova_escola.strip().lower()
        if nova_escola == '':
            raise ValueError("A escola não pode ser uma string vazia.")
        if nova_escola not in ["pública", "privada", "não informada"]:
            raise ValueError("A escola deve ser 'pública', 'privada' ou 'não informada'.")
        self._escola = nova_escola

    @property
    def nota_cn(self):
        return self._nota_cn

    @nota_cn.setter
    def nota_cn(self, nova_nota_cn):
        if pd.isna(nova_nota_cn):
            raise ValueError("A nota de Ciências da Natureza não pode ser NaN.")
        if nova_nota_cn < 0 or nova_nota_cn > 1000:
            raise ValueError("A nota de Ciências da Natureza deve estar entre 0 e 1000.")
        self._nota_cn = nova_nota_cn

    @property
    def nota_ch(self):
        return self._nota_ch

    @nota_ch.setter
    def nota_ch(self, nova_nota_ch):
        if pd.isna(nova_nota_ch):
            raise ValueError("A nota de Ciências Humanas não pode ser NaN.")
        if nova_nota_ch < 0 or nova_nota_ch > 1000:
            raise ValueError("A nota de Ciências Humanas deve estar entre 0 e 1000.")
        self._nota_ch = nova_nota_ch

    @property
    def nota_lc(self):
        return self._nota_lc

    @nota_lc.setter
    def nota_lc(self, nova_nota_lc):
        if pd.isna(nova_nota_lc):
            raise ValueError("A nota de Linguagens e Códigos não pode ser NaN.")
        if nova_nota_lc < 0 or nova_nota_lc > 1000:
            raise ValueError("A nota de Linguagens e Códigos deve estar entre 0 e 1000.")
        self._nota_lc = nova_nota_lc

    @property
    def nota_mt(self):
        return self._nota_mt

    @nota_mt.setter
    def nota_mt(self, nova_nota_mt):
        if pd.isna(nova_nota_mt):
            raise ValueError("A nota de Matemática não pode ser NaN.")
        if nova_nota_mt < 0 or nova_nota_mt > 1000:
            raise ValueError("A nota de Matemática deve estar entre 0 e 1000.")
        self._nota_mt = nova_nota_mt

    @property
    def nota_redacao(self):
        return self._nota_redacao

    @nota_redacao.setter
    def nota_redacao(self, nova_nota_redacao):
        if pd.isna(nova_nota_redacao):
            raise ValueError("A nota da redação não pode ser NaN.")
        if nova_nota_redacao < 0 or nova_nota_redacao > 1000:
            raise ValueError("A nota da redação deve estar entre 0 e 1000.")
        self._nota_redacao = nova_nota_redacao

    @property
    def media_geral(self):
        return np.mean([self.nota_cn, self.nota_ch, self.nota_lc, self.nota_mt, self.nota_redacao])

    @property
    def situacao(self):
        if self.media_geral >= 450 and self._nota_redacao > 0:
            return "Apto ao ProUni"
        else:
            return "Não apto"

    def __str__(self):
        return f"Participante {self.inscricao} - Escola: {self.escola}, Média: {self.media_geral:.2f}, Situação: {self.situacao}"

class RegistroErro:
    def __init__(self, linha: int, inscricao: int, motivo: str):
        self._linha = linha
        self._inscricao = inscricao
        self._motivo = motivo

    # Propertys e Setters
    @property
    def linha(self):
        return self._linha

    @linha.setter
    def linha(self, nova_linha):
        if not isinstance(nova_linha, int) or nova_linha < 0:
            raise ValueError("O número da linha deve ser um número inteiro positivo.")
        self._linha = nova_linha

    @property
    def inscricao(self):
        return self._inscricao

    @inscricao.setter
    def inscricao(self, nova_inscricao):
        if not isinstance(nova_inscricao, int):
            raise ValueError("A inscrição deve ser um número inteiro.")
        self._inscricao = nova_inscricao

    @property
    def motivo(self):
        return self._motivo

    @motivo.setter
    def motivo(self, novo_motivo):
        if not isinstance(novo_motivo, str):
            raise ValueError("O motivo deve ser uma string.")
        self._motivo = novo_motivo

    def __str__(self):
        return f"Linha {self.linha} - Inscrição: {self.inscricao}, Motivo: {self.motivo}"