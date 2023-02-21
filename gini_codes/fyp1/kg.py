import json
import spacy
import pandas as pd



dct = json.loads("""
{"story": "The player starts in their hometown, walking down the street. They notice a strange object in the sky that nobody else seems to be paying attention to. Suddenly, the object falls to the ground, crashing nearby. The player runs over to investigate, when they are confronted by a hostile creature, who demands they hand over the object. The player manages to fend off the creature and take the object. With their newfound power, the player realizes they have the power to save their hometown. They then set off to help their community.", 
"characters":["Player", "Hostile Creature"],
"objects":["Strange Object"],
"buildings":["Player's Hometown"]}
""")

subjects = []
predicates = []
objects = []

nlp = spacy.load('en_core_web_sm')

text = dct['story']

doc = nlp(text)

for ent in doc.ents:
    print(ent.text, ent.label)
    
for i in range(len(doc)):
    token = doc[i]
    if token.dep_ == 'ROOT':
        pred = []
        for j in range(i-1, i+10):
            
            if doc[j].dep_ not in ['dobj', 'eobj', 'xcomp', 'pobj']:
                print(doc[j].text, end=" ")
                if j != i-1:
                    pred += [doc[j].text]
            else:
                print(doc[j].text, end=" ")
                subjects += [doc[i-1].text]
                predicates += [' '.join(pred)]
                objects += [doc[j].text]
                break
        print()



triples = pd.DataFrame({'s':subjects,'p':predicates,'o':objects})
print(triples)