import streamlit as st
from openai import OpenAI

st.title("Ma Méta-IA Gratuite")

# Récupération sécurisée de la clé API depuis les secrets Streamlit
client = OpenAI(
    base_url="https://openrouter.ai",
    api_key=st.secrets["OPENROUTER_API_KEY"],
)

def ask_model(model_id, prompt):
    try:
        res = client.chat.completions.create(
            model=model_id,
            messages=[{"role": "user", "content": prompt}],
        )
        return res.choices[0].message.content
    except Exception as e:
        return f"Erreur avec {model_id} : {e}"

question = st.text_input("Posez votre question :")

if st.button("Générer") and question:
    with st.spinner("Consultation des modèles en cours..."):
        # Modèles gratuits actuels sur OpenRouter (identifiants :free)
        rep_1 = ask_model("google/gemma-4-31b-it:free", question)
        rep_2 = ask_model("nvidia/nemotron-3.5-lightning:free", question)

        # Synthèse par un 3e modèle
        prompt_fusion = (
            f"Synthétise et améliore ces deux réponses à la question '{question}' :\n\n"
            f"Réponse A : {rep_1}\n\nRéponse B : {rep_2}"
        )
        resultat = ask_model("z-ai/glm-5.3:free", prompt_fusion)

    st.subheader("Réponse fusionnée")
    st.write(resultat)

    with st.expander("Voir les réponses individuelles"):
        st.markdown(f"**Gemma 4 :** {rep_1}")
        st.markdown(f"**Nemotron 3.5 :** {rep_2}")
