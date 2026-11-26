import streamlit as st
import banco

st.title("Hortifruti")
st.write("Cadastro de Produto")

with st.form("cadastro", clear_on_submit=True):
    nome = st.text_input("Nome do produto")
    categoria = st.selectbox("Categoria", ["Fruta", "Verdura", "Legume"])
    preco = st.number_input("Preço R$", min_value=0.0,step=0.50)
    enviar = st.form_submit_button("Cadastrar")

# Verificar erro
if enviar:
    if nome == "" or categoria == "" or preco == "":
        st.warning("Digite o nome do produto")
    else:
        banco.cadastrar(nome, categoria, preco)
        st.success("Cadastrado")