import streamlit as st

# texto de inicio
st.title('Teste')
st.write('Este app é um teste')
st.divider()

# escolha das disciplinas
lista_disciplinas = ['', 'edos', 'TEFE', 'IA', 'quântica']
escolha = st.selectbox('Escolha a disciplina', lista_disciplinas)

# ambiente para botoes e geracao do pdf
sem_escolha = not bool(len(escolha))
pdf_indisponivel = True
pdf_path = ''
pdf_data = ''

# botao de geração
ha_demanda = st.button('Gerar PDF', disabled=sem_escolha)
st.write('Quando seu PDF estiver pronto, clique abaixo:')

# administra a visibilidade dos botoes
if not sem_escolha and ha_demanda:
    pdf_indisponivel = True
    ha_demanda = False
    pdf_path = escolha + '.pdf'
    pdf_indisponivel = False
    try:
        with open(pdf_path, 'rb') as arquivo:
            pdf_data = arquivo.read()
    except Exception:
        st.write('Gere um PDF e volte aqui para visualizar.')

# botão de download
st.download_button(
    'Baixar arquivo',
    data=pdf_data,
    file_name=pdf_path,
    disabled=pdf_indisponivel
)