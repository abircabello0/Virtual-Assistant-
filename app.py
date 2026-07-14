import streamlit as st
import speech_recognition as sr
import pyttsx3 as ttx
import pywhatkit
import datetime
import google.generativeai as genai

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="Assistant Vocal IA",
    page_icon="🎙️",
    layout="centered"
)

# --- CONFIGURATION DE L'API GEMINI ---
# Remplace par ta propre clé API obtenue sur Google AI Studio
# Sécurité : Ne partage jamais cette clé publiquement !
API_KEY = "TON_API_KEY_ICI" 
genai.configure(api_key=API_KEY)

# Initialisation du modèle Gemini
@st.cache_resource
def init_gemini():
    return genai.GenerativeModel('gemini-1.5-flash') # Version rapide et efficace

model = init_gemini()

# --- INITIALISATION DE LA SYNTHÈSE VOCALE ---
@st.cache_resource
def init_engine():
    engine = ttx.init()
    return engine

engine = init_engine()

def parler(text):
    """Fait parler l'assistant."""
    engine.say(text)
    engine.runAndWait()

def ecouter():
    """Écoute le micro et convertit en texte."""
    listener = sr.Recognizer()
    command = ""
    
    try:
        with sr.Microphone() as source:
            status_placeholder.info("🎙️ Écoute en cours... Parlez maintenant.")
            listener.adjust_for_ambient_noise(source, duration=1)
            voix = listener.listen(source, timeout=5, phrase_time_limit=8)
            
            status_placeholder.info("🔄 Analyse de la voix...")
            command = listener.recognize_google(voix, language='fr-FR')
            command = command.lower()
            
    except sr.WaitTimeoutError:
        status_placeholder.warning("⚠️ Temps d'attente dépassé. Réessayez !")
    except sr.UnknownValueError:
        status_placeholder.error("🤷 Je n'ai pas compris ce que vous avez dit.")
    except Exception as e:
        status_placeholder.error(f"Erreur : {e}")
        
    return command

def interroger_ia(question):
    """Envoie la question à Gemini et retourne sa réponse."""
    try:
        # On demande à Gemini de faire des réponses courtes et adaptées à l'oral
        contexte = "Tu es un assistant vocal. Fais des réponses courtes, claires et faciles à lire à haute voix."
        response = model.generate_content(f"{contexte}\nQuestion: {question}")
        return response.text
    except Exception as e:
        return f"Désolé, je n'ai pas pu me connecter à mon cerveau IA. (Erreur : {e})"


# --- INTERFACE UTILISATEUR ---

st.title("🎙️ Assistant Vocal Intelligent")
st.write("Posez-moi des questions sur n'importe quel sujet !")

# Zone d'affichage des messages d'état (Écoute, analyse...)
status_placeholder = st.empty()

# Zone d'affichage des résultats de la conversation
container_resultat = st.container(border=True)

if st.button("🔴 Activer l'écoute", use_container_width=True):
    
    commande_detectee = ecouter()
    
    if commande_detectee:
        status_placeholder.success("✅ Voix captée !")
        
        with container_resultat:
            st.markdown(f"**Vous :** *« {commande_detectee} »*")
            
            # --- STRUCTURE DE DÉCISION (Règles vs IA) ---
            
            # Règle 1 : Musique sur YouTube
            if 'mets la chanson de' in commande_detectee:
                chanteur = commande_detectee.replace('mets la chanson de', '').strip()
                st.write(f"🎵 Lancement de la chanson : **{chanteur}** sur YouTube...")
                parler("Je lance sur YouTube")
                pywhatkit.playonyt(chanteur)
                
            # Règle 2 : L'heure
            elif 'heure' in commande_detectee:
                heure = datetime.datetime.now().strftime('%H:%M')
                st.write(f"🕒 Il est actuellement : **{heure}**")
                parler('Il est ' + heure)
                
            # Règle 3 : Bonjour simple
            elif commande_detectee == 'bonjour':
                st.write("👋 Assistant : *Bonjour, ça va ? Comment puis-je vous aider aujourd'hui ?*")
                parler('Bonjour, ça va ? Comment puis-je vous aider aujourd\'hui ?')
                
            # IA : Pour toutes les autres questions du monde !
            else:
                status_placeholder.info("🧠 Réflexion de l'IA (Gemini)...")
                
                # Interrogation du LLM
                reponse_ia = interroger_ia(commande_detectee)
                
                # Affichage et lecture de la réponse
                st.markdown(f"🤖 **Assistant :** {reponse_ia}")
                parler(reponse_ia)
                
                status_placeholder.empty()
    else:
        status_placeholder.write("Appuyez sur le bouton pour recommencer.")