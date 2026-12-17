import os
import json
import pandas as pd
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

class ItemTabela(BaseModel):
    codigo: str = Field(description="Código do produto, ex: JAT-01, CAM-01")
    produto: str = Field(description="Nome do produto, ex: Sofá Jatobá")
    variacao: str = Field(description="Configuração/medida + acabamento/grade de tecido")
    preco: str = Field(description="Valor numérico em formato decimal (ex: 9870.00) ou 'Sob consulta' / 'Indisponível'")
    alerta_revisao: str = Field(description="Sinalizar se veio de errata, se há erro aparente de preço, promoção com data limite ou saída de linha. Caso contrário, 'OK'.")

class TabelaPrecos(BaseModel):
    itens: list[ItemTabela]

def processar_pdf_novo_ambiente(caminho_pdf: str, saida_excel: str):
    # A biblioteca vai ler a chave da variável de ambiente GEMINI_API_KEY
    client = genai.Client()
    print(f"Enviando {caminho_pdf} para análise...")
    arquivo = client.files.upload(file=caminho_pdf)

    prompt = """
    Extraia TODOS os produtos, variações (configuração + grade de tecido ou acabamento) e preços deste PDF da Oficina Modelo Móveis (páginas 2, 3, 4 e 5).
    Regras obrigatórias:
    1. Aplique a seção 'Correções desta edição' (página 4) sobre os valores impressos anteriormente (ex: CAM-01 em couro deve ser 7940.00) e registre no campo alerta_revisao.
    2. Se encontrar um preço claramente anômalo (ex: JAT-02 Grade 2 por 1389.00, muito abaixo da Grade 1), mantenha o valor lido no PDF e escreva um alerta claro em alerta_revisao para conferência humana.
    3. Inclua datas de promoção (ex: ALE-65 Freijó até 31/01/2027) e saída de linha (ex: QUA-45 Travertino em 31/03/2027) em alerta_revisao.
    4. Para células vazias, use 'Indisponível'. Para 'sob consulta', use 'Sob consulta'.
    5. Não invente itens nem preços.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[arquivo, prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=TabelaPrecos,
            temperature=0.0,
        ),
    )

    dados = json.loads(response.text)
    df = pd.DataFrame(dados["itens"])
    df.to_excel(saida_excel, index=False)
    print(f"Sucesso! Extraídos {len(df)} itens em {saida_excel}!")
    client.files.delete(name=arquivo.name)

if __name__ == "__main__":
    processar_pdf_novo_ambiente("Case_IA_Tabela_de_Precos_Exemplo.pdf", "planilha_novo_ambiente.xlsx")