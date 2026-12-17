# Automação de Extração de Tabelas de Preços (Case Novo Ambiente)

Protótipo desenvolvido em Python para leitura multimodal de tabelas de preços em PDF, extração estruturada de produtos, variações e preços, e geração automática de planilha Excel com alertas para conferência humana (*Human-in-the-Loop*).

## Funcionalidades
- Leitura de PDFs com layouts mistos (tabelas gradeadas, blocos de texto e erratas).
- Aplicação automática de correções de edição (ex: atualização de preços via errata).
- Sinalização de anomalias de preço, promoções com data limite, itens fora de linha e opções "sob consulta" na coluna `alerta_revisao`.
- Exportação padronizada para Excel (`.xlsx`).

## Tecnologias Utilizadas
- **Python**
- **Google Gemini API** (`gemini-3.5-flash-lite`) com *Structured Outputs*
- **Pydantic** (validação de esquema JSON)
- **Pandas & OpenPyXL** (manipulação de dados e geração da planilha Excel)

## Como executar localmente

1. Instale as dependências:
```bash
pip install google-genai pandas openpyxl pydantic
```

2. Configure sua chave de API do Google AI Studio no terminal (PowerShell):
```powershell
$env:GEMINI_API_KEY="SUA_CHAVE_AQUI"
```

3. Coloque o arquivo PDF na mesma pasta do script e execute:
```bash
python extrair_precos.py
```

O arquivo `planilha_novo_ambiente.xlsx` será gerado automaticamente na pasta do projeto.
