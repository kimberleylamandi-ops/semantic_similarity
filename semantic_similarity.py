import spacy
nlp = spacy.load("en_core_web_lg")

# Définir un mot secret
secret_word = nlp("car")

# Faire un input pour demander le mot tenté
given_word = nlp(input("What is your word? "))

#utiliser spacy pour déterminer la proximité sémantique 
secret_word.similarity(given_word)

# convertir cette proximité sur une base base de 0 à 100°c
given_word_proximity = secret_word.similarity(given_word) * 100 
print(f"Ton mot a une proximité de {given_word_proximity:.1f}%")

#selon la réponse, lui dire s'il est chaud , froid ou s'il a gagné
if given_word_proximity <= 33:
    print("Tu es froid")
elif given_word_proximity <= 66:
    print("Tu es tiède")
elif given_word_proximity < 100: 
    print ("tu es chaud")
else:
    print ("tu as gagné !")