import pandas as pd
import datetime
# ----------------------------
#   Carregando o arquivo
# ----------------------------
file_path = r"C:\Users\Usuário\Downloads\OrganizaDados\dados_brutos.csv"
df = pd.read_csv(file_path)
# ----------------------------
#   Formatando os texto
# ----------------------------
df['produto'] = (
    df['produto']
    .str.title()
    .str.strip()
)
df['vendedor'] = (
    df['vendedor']
    .str.title()
    .str.strip()
)
df = df.dropna(subset=['produto', 'vendedor'])
# ----------------------------
#   Limpeza de datas
# ----------------------------
df['data'] = (
    df['data']
    .str.replace('/','-', regex=False)
    .str.strip()
)
df['data'] = pd.to_datetime(
    df['data'],
    format='mixed',
    dayfirst=True,
    errors='coerce'
)
df['data'] = df['data'].dt.strftime('%d/%m/%Y')
df = df.dropna(subset=['data'])
# ----------------------------
#   Limpeza de numeros
# ----------------------------
df['quantidade'] = pd.to_numeric(
    df['quantidade'],
    errors='coerce'
)
df['preco'] = pd.to_numeric(
    df['preco'],
    errors='coerce'
)
df = df.dropna(subset=['quantidade', 'preco'])
df['quantidade'] = df['quantidade'].astype(int)


path_formatado = file_path.replace('.csv', '_formatado.csv')
df.to_csv(path_formatado)

print(df)