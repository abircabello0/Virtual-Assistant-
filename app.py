import streamlit as st
import google.generativeai as genai
import datetime

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="Assistant Vocal IA",
    page_icon="🎙️",
    layout="centered"
)

# --- CONFIGURATION DE L'API GEMINI ---
# Pour sécuriser ton code, remplace par ta clé ou utilise les Secrets Streamlit
API_KEY = "TON_API_KEY_ICI" 
genai.configure(api_key=API_KEY)

@st.cache_resource
def init_gemini():
    return genai.GenerativeModel('gemini-1.5-flash')

model = init_gemini()

def interroger_ia(question):
    """Envoie la question à Gemini et retourne sa réponse."""
    try:
        contexte = "Tu es un assistant vocal de type chatbot. Fais des réponses courtes, claires et conviviales."
        response = model.generate_content(f"{contexte}\nQuestion: {question}")
        return response.text
    except Exception as e:
        return f"Désolé, je n'ai pas pu me connecter à mon cerveau IA. (Erreur : {e})"

# --- INTERFACE UTILISATEUR (Adaptée pour le Cloud) ---

st.title("🧠 Assistant IA Web (Gemini)")
st.write("Écris ta question ci-dessous pour discuter avec l'IA !")

# Zone de saisie de texte (idéal pour contourner les limitations de micro en ligne)
commande_detectee = st.text_input("Pose-moi une question :", placeholder="Ex: Bonjour, quelle est la capitale du Maroc ?")

if commande_detectee:
    commande_detectee = commande_detectee.lower().strip()
    
    st.markdown("---")
    st.markdown(f"**Vous :** {commande_detectee}")
    
    # --- STRUCTURE DE DÉCISION ---
    
    # Règle 1 : Recherche YouTube adaptée au Web (Pas de crash serveur !)
    if 'mets la chanson de' in commande_detectee:
        chanteur = commande_detectee.replace('mets la chanson de', '').strip()
        # On crée un lien de recherche YouTube propre
        recherche_url = f"https://www.youtube.com/results?search_query={chanteur.replace(' ', '+')}"
        
        st.success(f"🎵 J'ai trouvé des résultats pour : **{chanteur}** !")
        st.markdown(f"[➡️ Cliquez ici pour écouter {chanteur} sur YouTube]({recherche_url})")
        
    # Règle 2 : L'heure
    elif 'heure' in commande_detectee:
        heure = datetime.datetime.now().strftime('%H:%M')
        st.info(f"🕒 Il est actuellement : **{heure}** (Heure du serveur)")
        
    # Règle 3 : Bonjour simple
    elif commande_detectee == 'bonjour':
        st.write("👋 **Assistant :** Bonjour ! Comment puis-je t'aider aujourd'hui ?")
        
    # IA : Pour toutes les autres questions
    else:
        with st.spinner("🧠 Réflexion de l'IA..."):
            reponse_ia = interroger_ia(commande_detectee)
            st.markdown(f"🤖 **Assistant :** {reponse_ia}")
