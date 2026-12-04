import pandas as pd # importa a biblioteca pandas
import plotly.express as px # importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") # importa a base de dados

print(df.head())
''''
dados = df.groupby("produto", as_index=False)["faturamento_rs"].sum()

fig = px.bar(
    dados,
    x="produto",
    y="faturamento_rs",
    color="produto",
    title="Faturamento total por produto",
    text_auto=True
)

fig.show()

dados = df.groupby("produto", as_index=False)["unidades_vendidas"].sum()

fig = px.bar(
    dados,
    x="unidades_vendidas",
    y="produto",
    color="produto",
    orientation="h",
    title="Quantidade vendida por produto",
    text_auto=True
)

fig.show()

fig = px.bar(
    dados,
    x="unidades_vendidas",
    y="produto",
    orientation="h",
    title="Quantidade vendida por produto",
    color_discrete_sequence=["blue"],
    text_auto=True
)

fig.show()

#38BDF8

#2563EB

#14B8A6

#F59E0B

#8B5CF6





cores_produtos = {
    "CLP": "#2563EB",
    "Inversor de frequência": "#14B8A6",
    "Motor elétrico": "#F59E0B",
    "Produto A": "#8B5CF6",
    "Sensor indutivo": "#EF4444"
}

fig = px.bar(
    dados,
    x="unidades_vendidas",
    y="produto",
    color="produto",
    orientation="h",
    title="Quantidade vendida por produto",
    color_discrete_map=cores_produtos,
    text_auto=True
)

fig.show()

dados = df.groupby("produto", as_index=False)["faturamento_rs"].sum()

fig = px.pie(
    dados,
    names="produto",
    values="faturamento_rs",
    title="Participação no faturamento"
)

fig.show()

dados = df.groupby("produto", as_index=False)["unidades_vendidas"].sum()

fig = px.pie(
    dados,
    names="produto",
    values="unidades_vendidas",
    hole=0.5,
    title="Distribuição das unidades vendidas"
)

fig.show()

dados = df.groupby("mes", as_index=False)["faturamento_rs"].sum()

dados = dados.sort_values("mes")

fig = px.line(
    dados,
    x="mes",
    y="faturamento_rs",
    markers=True,
    title="Evolução mensal do faturamento"
)

fig.show()

dados = df.sort_values("mes")

fig = px.line(
    dados,
    x="mes",
    y="faturamento_rs",
    color="produto",
    markers=True,
    title="Evolução do faturamento por produto"
)

fig.show()

dados = df.sort_values("mes")

fig = px.area(
    dados,
    x="mes",
    y="faturamento_rs",
    color="produto",
    title="Composição do faturamento mensal"
)

fig.show()

fig = px.histogram(
    df,
    x="unidades_vendidas",
    nbins=20,
    title="Distribuição das quantidades vendidas"
)

fig.show()

fig = px.histogram(
    df,
    x="unidades_vendidas",
    color="produto",
    nbins=20,
    barmode="overlay",
    opacity=0.7,
    title="Distribuição das vendas por produto"
)

fig.show()

fig = px.box(
    df,
    x="produto",
    y="faturamento_rs",
    color="produto",
    points="outliers",
    title="Distribuição do faturamento por produto"
)

fig.show()

fig = px.scatter(
    df,
    x="unidades_vendidas",
    y="faturamento_rs",
    color="produto",
    title="Quantidade vendida x Faturamento"
)

fig.show()

fig = px.scatter(
    df,
    x="unidades_vendidas",
    y="faturamento_rs",
    color="produto",
    hover_name="produto",
    hover_data=["mes", "preco_unitario_rs"],
    title="Análise de vendas"
)

fig.show()
'''''

fig = px.treemap(
    df,
    path=["produto", "mes"],
    values="faturamento_rs",
    color="produto",
    title="Faturamento por produto e mês"
)

fig.show()