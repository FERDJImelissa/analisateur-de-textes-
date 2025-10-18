from collections import Counter

def analyse_texte():
    texte = input("Entrez un texte à analyser : ").lower()
    mots = texte.split()
    nb_mots = len(mots)
    nb_caracteres = len(texte)
    frequence = Counter(mots)
    
    print("\n📈 Résultats de l'analyse :")
    print(f"- Nombre de mots : {nb_mots}")
    print(f"- Nombre de caractères : {nb_caracteres}")
    print("- Mots les plus fréquents :")
    for mot, freq in frequence.most_common(5):
        print(f"  {mot} : {freq}")

if __name__ == "__main__":
    analyse_texte()
