import json
import spacy
import pandas as pd


story_0 = """
{"story": "The player starts in their hometown, walking down the street. They notice a strange object in the sky that nobody else seems to be paying attention to. Suddenly, the object falls to the ground, crashing nearby. The player runs over to investigate, when they are confronted by a hostile creature, who demands they hand over the object. The player manages to fend off the creature and take the object. With their newfound power, the player realizes they have the power to save their hometown. They then set off to help their community.", 
"characters":["Player", "Hostile Creature"],
"objects":["Strange Object"],
"buildings":["Player's Hometown"]}
"""

story_1 = """
{"story":"The protagonist starts out in a village near the edge of the forest. As they explore, they come across an abandoned farmhouse and investigate it. Inside, they find a key that unlocks the door to an old library. After exploring the library for some time, they stumble upon a secret room filled with ancient books about magic. The protagonist decides to take one of these books home with them as souvenir before leaving back for their village.", "nouns":["protagonist", "village", "forest",  "farmhouse","key","library","room","books"], "objects":["key"], 
"terrain":"forest", 
"buildings":["village","farmhouse","library"]}
"""

story_2 = """
{"story": "A young man named Tom is walking through a small town. He hears the sound of drums coming from the local market square and decides to investigate. When he arrives, he finds that there is a festival happening in the square and everyone seems to be having a great time. Tom joins in on the fun and soon discovers that there are some strange items being sold at one of the stalls. He buys one of them and when he looks closer, it turns out to be an ancient map! With this newfound discovery, Tom sets off on an adventure to find what lies beyond his small town. After days of trekking across plains and hills, Tom finally reaches his destination - a secret cave hidden deep within the mountain range! Inside, he finds something incredible: an old chest containing valuable artifacts from long ago.", 
"nouns":["Tom", "market square", "festival"], 
"objects":["map", "chest"], 
"terrain":"plains & hills", 
"buildings":["secret cave"]}
"""

dct = json.loads(story_0)
text = dct['story']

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



triples_story_lines = pd.DataFrame({'s':subjects,'p':predicates,'o':objects})
print(triples_story_lines)