
# Importer la bibliothèque speech_recognition
# Cette bibliothèque permet de capter la voix via le microphone
import speech_recognition as sr

# Importer la bibliothèque pyttsx3
# Elle permet à Python de parler avec une voix de synthèse
import pyttsx3 as ttx

# Importer la bibliothèque pywhatkit
# Elle permet ici d’ouvrir YouTube et de lancer une recherche
import pywhatkit

# Importer le module datetime
# Il permet de récupérer l’heure actuelle
import datetime


# Créer un objet de reconnaissance vocale
listener = sr.Recognizer()

# Initialiser le moteur de synthèse vocale
engine = ttx.init()


# Définir une fonction qui permet à l’assistant de parler
def parler(text):
    
    # Dire le texte reçu en paramètre
    engine.say(text)
    
    # Exécuter la parole
    engine.runAndWait()


# Définir une fonction pour écouter la voix de l’utilisateur
def ecouter():
    
    # Initialiser la variable command avec une chaîne vide
    command = ""
    
    try:
        
        # Ouvrir le microphone comme source audio
        with sr.Microphone() as source:
            
            # Afficher un message pour demander à l’utilisateur de parler
            print("Parlez maintenant...")
            
            # Ajuster le micro au bruit ambiant pendant 1 seconde
            listener.adjust_for_ambient_noise(source, duration=1)
            
            # Écouter la voix de l’utilisateur
            voix = listener.listen(source)
            
            # Convertir la voix en texte en utilisant Google
            # Le paramètre language='fr-FR' signifie français
            command = listener.recognize_google(voix, language='fr-FR')
            
            # Convertir le texte reconnu en minuscules
            command = command.lower()
    
    # En cas d’erreur, afficher le message d’erreur
    except Exception as e:
        print("Erreur :", e)
    
    # Retourner la commande reconnue
    return command


# Définir la fonction principale de l’assistant
def lancer_assistant():
    
    # Appeler la fonction ecouter() pour récupérer la commande vocale
    command = ecouter()
    
    # Afficher la commande reconnue dans la console
    print(command)


    # Si l’utilisateur dit "mets la chanson de ..."
    if 'mets la chanson de' in command:
        
        # Supprimer l’expression "mets la chanson de"
        # puis garder uniquement le nom du chanteur ou de la chanson
        chanteur = command.replace('mets la chanson de', '').strip()
        
        # Faire parler l’assistant
        parler("Je lance sur YouTube")
        
        # Ouvrir YouTube et lancer la recherche
        pywhatkit.playonyt(chanteur)


    # Si l’utilisateur demande l’heure
    elif 'heure' in command:
        
        # Récupérer l’heure actuelle au format heure:minute
        heure = datetime.datetime.now().strftime('%H:%M')
        
        # Faire annoncer l’heure par l’assistant
        parler('Il est ' + heure)


    # Si l’utilisateur dit bonjour
    elif 'bonjour' in command:
        
        # Réponse vocale de l’assistant
        parler('Bonjour, ça va ?')


    # Si aucune commande n’est reconnue
    else:
        
        # L’assistant dit qu’il ne comprend pas
        parler("Je ne comprends pas")


# Boucle infinie
# Le programme continue à écouter tant qu’on ne l’arrête pas manuellement
while True:
    
    # Lancer l’assistant
    lancer_assistant()