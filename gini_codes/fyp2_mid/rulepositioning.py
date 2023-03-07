import json
import re
import pandas as pd


def relational_words(sentence, phrase, occ=0):
    """
        Returns preceeding and succeeding word for a
        given phrase in a sentence, with an optional
        input of which occurence to look for

        Args:
            sentence (str): sentence to look the phrase for
            phrase (str): phrase to look for in the sentence
            occ (int): optional argument for the occurence to look
                for, if there are multiple occurences in the same
                sentence.

    """
    occurrences = [m.start() for m in re.finditer(
        r'\b' + phrase + r'\b', sentence.lower())]
    if occ < len(occurrences):
        split_sentences = (sentence[:occurrences[occ] -
                                    1], sentence[occurrences[occ] + len(phrase) + 1:])
        return split_sentences
    else:
        return ('', '')


pos_dict = {'Inside': ['in the', 'in'],
            'Above': ['on the top of', 'on top of the', 'on top of', 'on the', 'on'],
            'Beneath': ['beneath', 'below', 'on the bottom'],
            'In front of': ['in front of', 'in the front of', 'ahead of'],
            'Behind': ['behind', 'on the back'],
            'To the left': ['to the left of', 'to the left'],
            'To the right': ['to the right of', 'to the right'],
            'Near': ['near'],
            'Boundary': ['at the edge of', 'on the edge of', 'near the edge of']
            }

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

sentence_no = []
position_phrase = []
category = []
indices = []
phrase_sentence = []
l_chunk = []
r_chunk = []

sentences = text.split('. ')
for s in range(len(sentences)):
    sentence = sentences[s]
    for key in pos_dict:
        already_checked = []
        for phrase in pos_dict[key]:

            query = [m for m in re.finditer(
                r'\b' + phrase + r'\b', sentence.lower())]
            for i in range(0, len(query)):
                if query[i].start() in already_checked:
                    continue
                # print(
                #     f'\nPhrase <{phrase}> denoting the "{key}" positional relationship at position {(query[i].start(), query[i].end())} in sentence "{sentence}"')
                # print(relational_words(sentence, phrase, i))
                sentence_no.append(s)
                position_phrase.append(phrase)
                category.append(key)
                indices.append((query[i].start(), query[i].end()))
                phrase_sentence.append(sentence)
                chunks = relational_words(sentence, phrase, i)
                l_chunk.append(chunks[0])
                r_chunk.append(chunks[1])
                already_checked.append(query[i].start())


df = pd.DataFrame({'s_no':sentence_no,'position_phrase':position_phrase,'category':category,'indices':indices,'sentence':phrase_sentence,'l_chunk':l_chunk, 'r_chunk': r_chunk})