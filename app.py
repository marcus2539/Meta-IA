import streamlit as st
from openai import OpenAI

st.title("Ma Méta-IA Gratuite")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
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
        # Modèles gratuits actifs + routeur automatique de secours
        rep_1 = ask_model("google/gemma-4-31b-it:free", question)
        rep_2 = ask_model("nvidia/nemotron-3-ultra-550b-a55b:free", question)

        # Synthèse via le routeur gratuit OpenRouter (toujours disponible)
        prompt_fusion = (
            f"Synthétise et améliore ces deux réponses à la question '{question}' :\n\n"
            f"Réponse A : {rep_1}\n\nRéponse B : {rep_2}"
        )
        resultat = ask_model("openrouter/free", prompt_fusion)

    st.subheader("Réponse fusionnée")
    st.write(resultat)

    with st.expander("Voir les réponses individuelles"):
        st.markdown(f"**Gemma 4 :** {rep_1}")
        st.markdown(f"**Nemotron 3 Ultra :** {rep_2}")
