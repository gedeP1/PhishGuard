import pandas as pd
import joblib
import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "phishguard_model.pkl"
FEATURES_PATH = BASE_DIR / "phishguard_features.pkl"

st.set_page_config(
    page_title="PhishGuard",
    page_icon="🛡️",
    layout="wide",
)

@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_PATH)
    features = joblib.load(FEATURES_PATH)
    return model, features

st.title("🛡️ PhishGuard")
st.subheader("Identificação inteligente de padrões associados a phishing")
st.write(
    "Informe as características do site para que o modelo Random Forest "
    "classifique o registro como potencialmente fraudulento ou legítimo."
)

st.info(
    "Este protótipo utiliza as características já estruturadas da base UCI "
    "Phishing Websites. Ele **não recebe nem verifica uma URL diretamente**."
)

try:
    modelo, features = load_artifacts()
except FileNotFoundError:
    st.error(
        "Arquivos do modelo não encontrados. Coloque "
        "`phishguard_model.pkl` e `phishguard_features.pkl` "
        "na mesma pasta de app.py."
    )
    st.stop()
except Exception as exc:
    st.error(f"Não foi possível carregar o modelo: {exc}")
    st.stop()

with st.form("phishguard_form"):
    st.markdown("### Características do registro")
    st.caption("Selecione -1, 0 ou 1 para cada característica, conforme a codificação da base de dados.")
    colunas = st.columns(2)
    valores = {}

    for indice, feature in enumerate(features):
        with colunas[indice % 2]:
            nome_exibicao = feature.replace("_", " ")
            valores[feature] = st.selectbox(
                nome_exibicao,
                options=[-1, 0, 1],
                index=1,
                key=f"feature_{indice}",
            )

    enviar = st.form_submit_button("Analisar registro", type="primary", use_container_width=True)

if enviar:
    entrada = pd.DataFrame([[valores[col] for col in features]], columns=features)
    try:
        resultado = int(modelo.predict(entrada)[0])
        st.markdown("---")
        st.markdown("### Resultado da análise")
        if resultado == -1:
            st.error("⚠️ **Possível site de phishing**")
            st.write("O modelo identificou padrões associados à classe de phishing.")
        elif resultado == 1:
            st.success("✅ **Classificado como legítimo**")
            st.write("O modelo identificou padrões associados à classe legítima.")
        else:
            st.warning(f"O modelo retornou uma classe não prevista: {resultado}")
        st.caption(
            "Resultado experimental de um modelo treinado com dados históricos. "
            "Não substitui ferramentas profissionais de segurança e não garante "
            "que um site seja seguro."
        )
    except Exception as exc:
        st.error(f"Erro ao realizar a classificação: {exc}")

with st.sidebar:
    st.markdown("## Sobre o projeto")
    st.write("**Algoritmo:** Random Forest Classifier")
    st.write("**Base:** UCI Phishing Websites")
    st.write("**Características:**", len(features))
    st.write("**Acurácia no teste:** 97,42%")
    st.caption(
        "Métrica obtida na divisão de teste utilizada no notebook do projeto. "
        "O desempenho pode variar conforme a amostra."
    )
