import csv
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Maceió em dados | Porta Aberta", page_icon="🚪", layout="wide")

DATA = Path(__file__).parent / "data" / "maceio_resumo.csv"

@st.cache_data
def load_rows():
    with DATA.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

rows = load_rows()

st.title("Maceió em dados")
st.caption("Explorador aberto da análise de deslocamento em Maceió, por Antonio Tavares.")
st.write(
    "Entre 2010 e 2022, os bairros afetados pela subsidência perderam 47,5% dos moradores, "
    "enquanto o resto da cidade cresceu 6,6%. Este app mostra esse contraste de forma simples, "
    "com fonte, método e limites visíveis."
)

col1, col2, col3 = st.columns(3)
col1.metric("Bairros afetados", "-47,5%", "2010 a 2022")
col2.metric("Resto de Maceió", "+6,6%", "2010 a 2022")
col3.metric("Diferença", "54,1 pontos", "percentuais")

st.subheader("População indexada, 2010 = 100")
chart = {
    "Bairros afetados": [100.0, 52.5],
    "Resto de Maceió": [100.0, 106.6],
}
st.line_chart(chart)
st.caption("Índice calculado a partir das variações publicadas. Não são valores absolutos de população.")

st.subheader("Simule o tamanho do impacto")
base = st.number_input(
    "Se uma área tinha quantos moradores em 2010?",
    min_value=100,
    max_value=1000000,
    value=10000,
    step=100,
)
affected = base * 0.525
rest = base * 1.066
c1, c2 = st.columns(2)
c1.metric("Aplicando -47,5%", f"{affected:,.0f}".replace(",", "."))
c2.metric("Aplicando +6,6%", f"{rest:,.0f}".replace(",", "."))
st.caption("Simulação aritmética para entender a escala. Não é uma estimativa de nenhum bairro específico.")

with st.expander("Dados usados neste app"):
    st.dataframe(rows, use_container_width=True)
    st.download_button(
        "Baixar CSV",
        DATA.read_bytes(),
        file_name="maceio_resumo.csv",
        mime="text/csv",
    )

with st.expander("Método, limites e fontes"):
    st.write(
        "Fonte principal: análise aberta do Censo para Maceió, código e dados em "
        "https://github.com/tavarestn/braskem-maceio-analysis, com DOI no repositório. "
        "Este demo usa só os dois agregados publicados, bairros afetados e resto da cidade. "
        "Ele não mostra bairros individuais, não estima causalidade sozinho e não substitui a análise completa."
    )

st.divider()
st.subheader("Porta Aberta")
st.write(
    "O mesmo princípio de dado público verificável vale para oportunidades: bolsas, grants, cursos e eventos "
    "com fonte oficial e prazo visível, num lugar só."
)
st.link_button("Abrir Porta Aberta", "https://tavarestn.github.io/porta-aberta/")
st.link_button("Ver código Maceió no GitHub", "https://github.com/tavarestn/braskem-maceio-analysis")
st.caption("Feito com Streamlit. Conteúdo em português para quem constrói ferramenta com dado público no Brasil.")
