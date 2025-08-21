import streamlit as st

st.set_page_config(page_title="Calculadora de Produtos", layout="wide")
st.title("📊 Fechamento de Produtos - App Mobile")

# Configurações de embalagem
st.sidebar.header("Configurações de Embalagem")
unidades_por_fardo = st.sidebar.number_input("Quantas unidades por fardo?", value=6, min_value=1)
fardos_por_pal80 = st.sidebar.number_input("Quantos fardos por palete (80)?", value=80, min_value=1)
fardos_por_pal100 = st.sidebar.number_input("Quantos fardos por palete (100)?", value=100, min_value=1)

# Inicializa produtos no session_state
if "produtos" not in st.session_state:
    st.session_state.produtos = [{"nome": "", "pal80": "", "pal100": "", "fardo": "", "garrafa": ""} for _ in range(3)]

# Função para zerar produto
def zerar_produto(idx):
    st.session_state.produtos[idx] = {"nome": st.session_state.produtos[idx]["nome"], "pal80": "", "pal100": "", "fardo": "", "garrafa": ""}

# Converte valor para int
def to_int(valor):
    try:
        return int(valor) if valor != "" else 0
    except:
        return 0

# Função para calcular totais
def calcula_totais(produto):
    pal80_int = to_int(produto["pal80"])
    pal100_int = to_int(produto["pal100"])
    fardo_int = to_int(produto["fardo"])
    garrafa_int = to_int(produto["garrafa"])
    
    total_fardos = (pal80_int*fardos_por_pal80) + (pal100_int*fardos_por_pal100) + fardo_int + (garrafa_int//unidades_por_fardo)
    total_garrafas = total_fardos*unidades_por_fardo + (garrafa_int % unidades_por_fardo)
    return total_fardos, total_garrafas

# Layout em colunas para celular
for idx, produto in enumerate(st.session_state.produtos):
    st.markdown("---")
    st.subheader(f"Produto {idx+1}")
    
    # Nome editável
    nome = st.text_input("Nome do produto", value=produto["nome"], key=f"nome_{idx}")
    st.session_state.produtos[idx]["nome"] = nome
    
    # Colunas para entrada
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        pal80 = st.text_input("Paletes (80)", value=produto["pal80"], key=f"pal80_{idx}", max_chars=5)
    with col2:
        pal100 = st.text_input("Paletes (100)", value=produto["pal100"], key=f"pal100_{idx}", max_chars=5)
    with col3:
        fardo = st.text_input("Fardos", value=produto["fardo"], key=f"fardo_{idx}", max_chars=5)
    with col4:
        garrafa = st.text_input("Garrafas", value=produto["garrafa"], key=f"garrafa_{idx}", max_chars=5)
    
    # Atualiza valores
    st.session_state.produtos[idx]["pal80"] = pal80
    st.session_state.produtos[idx]["pal100"] = pal100
    st.session_state.produtos[idx]["fardo"] = fardo
    st.session_state.produtos[idx]["garrafa"] = garrafa
    
    # Calcula e mostra resultados grandes
    total_fardos, total_garrafas = calcula_totais(st.session_state.produtos[idx])
    st.markdown(f"<h3 style='color:green;'>Total {nome}: {total_fardos} fardos / {total_garrafas} garrafas</h3>", unsafe_allow_html=True)
    
    # Botão de zerar
    if st.button(f"🗑️ Zerar {nome}", key=f"zerar_{idx}"):
        zerar_produto(idx)

# Total Geral
total_geral_fardos = sum(calcula_totais(p)[0] for p in st.session_state.produtos)
total_geral_garrafas = sum(calcula_totais(p)[1] for p in st.session_state.produtos)

st.markdown("---")
st.markdown(f"<h2 style='color:blue;'>Total Geral: {total_geral_fardos} fardos / {total_geral_garrafas} garrafas</h2>", unsafe_allow_html=True)
