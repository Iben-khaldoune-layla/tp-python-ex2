import string
# analyse lexicale
def nombre_mots(texte):
  return len(texte.split())

def occurrence_mots(texte):
  dict = {}
  for mot in texte.split():
    dict[mot] = dict.get(mot,0) + 1
  return dict
  
def longeur_mots(texte):
  mots = texte.split()
  longeurs = [len(mot) for mot in mots]
  moy = sum(longeurs) / len(longeurs)

  occ = occurrence_mots(texte)
  occMax = max(occ.values())
  plus_utilises = [k for k,v in occ.items() if v == occMax]

  return plus_utilises , occMax , moy

def palindromes(texte):
  return [mot for mot in texte.split() if mot == mot[::-1] and 
          len(mot) > 1] 

# analyse grammaticale
def nombre_phrases(texte):
  phrases = []
  temp = ""
  for c in texte :
    if c in ",.!?":
      phrases.append(temp.strip())
      temp = ""
    else:
      temp += c
  if temp :
      phrases.append(temp.strip())
  return len(phrases) , phrases

def longeur_phrases(phrases):
  longeurs = [len(phrase.split()) for phrase in phrases]
  return sum(longeurs) / len(longeurs)

def types_ponctuation(texte):
  ponctuations = set([c for c in texte if c in string.punctuation])
  return ponctuations

# rapports
def top_10_mots(texte):
  occ = occurrence_mots(texte)
  return sorted(occ.items(), key=lambda x: x[1], reverse = True)[:10]

def phrases_plus_longues(phrases):
  return sorted(phrases, key=lambda phrase: len(phrase.split()), 
                reverse = True)[:3]
def diversite_vocabulaire(texte):
    mots = [mot.strip()  for mot in texte.split()]
    uniques = set(mots)
    return len(uniques) / len(mots)

def patterns_repetitifs(texte):
    mots = texte.split()
    repetitifs = []
    for i in range(1, len(mots)):
        if mots[i].lower() == mots[i-1].lower():
            repetitifs.append(mots[i])
    return repetitifs

with open('./data.txt','rt',encoding='utf-8') as f:
  data = f.read()
print(f"le nombre des mots dans le texte est {nombre_mots(data)}")
print(f"frequemce d'occurrence des mots : {occurrence_mots(data)}")
mots_max , occ_max , moy = longeur_mots(data)
print(f"les mots les plus utilises dans le texte sont : {mots_max} ({occ_max} fois)")
print(f"la longueur moyenne des mots : {moy:.2f}")
print(f"palindromes detectes : {palindromes(data)}")


nb_phr, phrases = nombre_phrases(data)
print(f"nombre de phrases : {nb_phr}")
print(f"la longueur moyenne des phrases : {longeur_phrases(phrases):.2f} mots")
print(f"Ponctuations utilisées : {types_ponctuation(data)}")


print(f"les top 10 des mots : {top_10_mots(data)}")
print(f"les phrases les plus longues : {phrases_plus_longues(phrases)}")
print(f" la diversite du vocabulaire : {diversite_vocabulaire(data)*100:.2f}%")
print(f"les patterns repetitifs : {patterns_repetitifs(data)}")