import streamlit as st
import pandas as pd

st.title("📇 Questão 11 - Agenda de Contatos (Final)")
st.markdown("---")

# Inicializando a Lista de Contatos (Atributo da Classe Agenda)
if 'agenda' not in st.session_state:
    st.session_state.agenda = []

# Interface de Entrada
with st.sidebar:
    st.header("Novo Contato")
    nome_contato = st.text_input("Nome:")
    tel_contato = st.text_input("Telefone (WhatsApp):")
    
    if st.button("➕ ADICIONAR À AGENDA"):
        if nome_contato and tel_contato:
            novo = {"Nome": nome_contato, "Telefone": tel_contato}
            st.session_state.agenda.append(novo)
            st.success(f"{nome_contato} adicionado!")
        else:
            st.error("Preencha todos os campos.")
    
    st.write("---")
    if st.button("🗑️ LIMPAR TUDO"):
        st.session_state.agenda = []
        st.rerun()

# Exibição dos Dados
st.subheader("Meus Contatos Cadastrados")

if st.session_state.agenda:
    # Transformando a lista em um DataFrame para exibição bonita
    df_agenda = pd.DataFrame(st.session_state.agenda)
    st.table(df_agenda)
    
    st.write(f"📊 Total de contatos: **{len(st.session_state.agenda)}**")
else:
    st.info("Sua agenda está vazia. Use o menu lateral para cadastrar.")

# Mensagem de Conclusão do Projeto
if len(st.session_state.agenda) >= 3:
    st.balloons()
    st.success("🎉 Parabéns! Você concluiu as 11 questões do projeto de ADS!")