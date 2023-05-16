import json
import re
import pandas as pd
import nltk
import random

DEBUG = True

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


pos_dict = {'Inside': ['inside the', 'inside', 'in the', 'in'],
            'Above': ['on the top of', 'on top of the', 'on top of', 'on the', 'on', 'above the', 'above'],
            'Beneath': ['beneath the', 'beneath', 'below', 'on the bottom'],
            'In front of': ['in front of', 'in the front of', 'ahead of'],
            'Behind': ['behind', 'on the back'],
            'To the left': ['to the left of', 'to the left', 'next to', 'beside'],
            'To the right': ['to the right of', 'to the right'],
            'Near': ['near'],
            'Boundary': ['at the edge of', 'on the edge of', 'near the edge of']
            }

# x y z position changes from the origin of relative object
# x is left to right, y is forward to backward, z in height
# range is 0 to 1, consider grid o 0.1 to 0.9

pos_dict_range = {'Inside': [0, 0, 0],
                  'Above': [0, 0, 1],
                  'Beneath': [0, 0, -1],
                  'In front of': [0, 1, 0],
                  'Behind': [0, -1, 0],
                  'To the left': [-1, 0, 0],
                  'To the right': [1, 0, 0],
                  'Near': [1, 1, 0],
                  'Boundary': [2, 2, 0]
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

story_3 = """
{"story": "The was a person inside a hut. The hut was in a desert. The home was next to a shop. The shop was above a cliff. The cliff was near a car.",
"buildings": ["home"],
"terrain": ["desert"]}
"""

dct = json.loads(story_3)
text = dct['story']
# terrain = dct['terrain']
buildings = dct['buildings']


# get positionings and add to the dataframe
def text_to_df(text):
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

                    if DEBUG:
                        print(
                            f'\nPhrase <{phrase}> denoting the "{key}" positional relationship at position {(query[i].start(), query[i].end())} in sentence "{sentence}"')
                        print(relational_words(sentence, phrase, i))
                    sentence_no.append(s)
                    position_phrase.append(phrase)
                    category.append(key)
                    indices.append((query[i].start(), query[i].end()))
                    phrase_sentence.append(sentence)
                    chunks = relational_words(sentence, phrase, i)
                    l_chunk.append(chunks[0])
                    r_chunk.append(chunks[1])
                    already_checked.append(query[i].start())

    return pd.DataFrame({'s_no': sentence_no, 'position_phrase': position_phrase, 'category': category,
                    'indices': indices, 'sentence': phrase_sentence, 'l_chunk': l_chunk, 'r_chunk': r_chunk})

df = text_to_df(text)
# tag story
def tag_story(story: str):
    """
        Tag sentences of a story in input and return as a list of tagged sentences of that story.

        Args:
            story: A story as string

        Returns:
            list(): A list of tagged sentences of input story
    """
    tags = []
    sentences = nltk.sent_tokenize(story)
    for sentence in sentences:
        tags.append((len(tags), nltk.pos_tag(
            nltk.word_tokenize(sentence.lower()))))
    return tags



def is_occupied(positions, position):
    if DEBUG:
        print(f"Positions: {positions}\n Position: {position}")
    for pos in positions:
        if pos[1] == position[0] and pos[2] == position[1]:
            return True
    return False

def normalize(positions):
    """
        Normalize the input positions to be in positive by adding if -1 is present.

        Args:
            positions (list<tuple>): A list of tuples, of the format (object,
            position_x, position_y, position_z)

        Returns:
            list<tuple>: A list of tuples, of the format (object,
            position_x, position_y, position_z)

    """
    min_z = min(positions, key=lambda x: x[3])[3]

    if min_z < 0:
        for i in range(len(positions)):
            positions[i] = (positions[i][0], positions[i][1],
                            positions[i][2], positions[i][3] - min_z)

    return positions



# get individual objects/nouns from the story
def get_objects(story: str):
    """
        Get names of objects in an input story.

        Args:
            story: A story as string

        Returns:
            list(): A list of objects in the story
    """
    tagged = tag_story(story)
    obj_POS = ['NN', 'NNP', 'NNS']
    objects = []

    for sentence in tagged:
        for tag in sentence[1]:
            if tag[1] in obj_POS:
                objects.append(tag[0])

    objects_list = list(set(objects))
    return objects_list


objects_in_story = get_objects(text)


def object_is_present(sentence, objects):
    for word in nltk.word_tokenize(sentence):
        if word in objects:
            return word
    return False


terrains = ['snow', 'desert', 'forest']

def filter_df(df, objects):
    l_object = []
    r_object = []
    category = []
    for _, row in df.iterrows():
        l_obj = object_is_present(row['l_chunk'], objects)
        r_obj = object_is_present(row['r_chunk'], objects)
        if l_obj and r_obj and (l_obj not in terrains and r_obj not in terrains):
            l_object.append(l_obj)
            r_object.append(r_obj)
            category.append(row['category'])

    return pd.DataFrame({'category': category, 'l_object': l_object, 'r_object': r_object})


def get_position(positions, object):
    for position in positions:
        if position[0] == object:
            return position


def only_present_once(current_object, df, obj_index):
    """
        Returns true if and only if the current object has a L or R value that is only
        present with the current object only.

        Args:
            current_object (str): object in consideration
            df (DataFrame): DataFrame containing the object to object positional relations
            obj_index (int): index to be checked against

        Returns:
            bool: If object is present only once in the df
    """
    for index, row in df.iterrows():
        if obj_index != index:
            if current_object == row['l_object'] or current_object == row['r_object']:
                return None
    if current_object == df['l_object'][obj_index]:
        return df['r_object'][obj_index]
    elif current_object == df['r_object'][obj_index]:
        return df['l_object'][obj_index]


def position_dataframe_walk_heuristic(df, objects):
    """
        Walks through the input DataFrame starting from the first
        appearing object, ending at the last, to return a representation
        of the object placement in 3D space. The returned positions are in normalized
        form, and are then subject to be aligned with the world size later on.

        Args:
            df (pandas.DataFrame): A pandas DataFrame consisting of
            the information of positioning of objects based on 
            accompanying poisitional phrases in sentences.
            objects (list): List of objects in story.

        Returns:
            positions
              (list<tuple>): A list of tuples, of the format (object,
            position_x, position_y, position_z)
    """

    f_df = filter_df(df, objects)

    if DEBUG:
        print(f_df)

    f_objects = list(
        set(f_df['l_object'].tolist() + f_df['r_object'].tolist()))

    for object in f_objects:
        if object in terrains:
            f_objects.remove(object)

    not_placed = list(f_objects)
    positions = [(not_placed[0], 5, 5, 0)]
    placed = [not_placed[0]]
    not_placed = not_placed[1:]

    #place objects from the objects list into poistions that are not in the f_objects list randomly
    for object in objects:
        if object not in f_objects and object not in terrains:
            random_choice_x_and_y = random.choice([x for x in range(3, 7)]), random.choice([x for x in range(3, 7)])
            while is_occupied(positions, random_choice_x_and_y):
                random_choice_x_and_y = random.choice([x for x in range(3, 7)]), random.choice([x for x in range(3, 7)])
            positions.append((object, random_choice_x_and_y[0], random_choice_x_and_y[1], 0))
            placed.append(object) 

    if DEBUG:
        print(
            f'Objects: {f_objects}\n Placed: {placed}\n Not placed: {not_placed}')
    # OR
    # not_placed = list(objects)

    # debug_iter = 0
    # resolved_indices = []
    # while len(not_placed) > 0:
    #     debug_iter += 1
    #     current_object = not_placed[0]
    #     if DEBUG:
    #         print(f"{current_object} is to be placed now")
    #     skip_turn = False
    #     for index, row in f_df.iterrows():
    #         if index not in resolved_indices:
    #             if DEBUG:
    #                 print(
    #                     f"Objects in consideration: {row['l_object']}, {row['r_object']} where {current_object} is the current object")
    #             # ##################################
    #             # # approach 1
    #             # if row['l_object'] in placed and row['r_object'] == current_object:
    #             #     # l_object is to the <category> of the current_object (r_object),  get l_object's position in the position matrix, place position to the <category> of the current object
    #             #     pos = get_position(positions, row['l_object'])
    #             #     positions.append((current_object, pos[1] - pos_dict_range[row['category']][0], pos[2] -
    #             #                       pos_dict_range[row['category']][1], pos[3] - pos_dict_range[row['category']][2]))
    #             #     placed.append(current_object)
    #             #     del not_placed[0]
    #             #     resolved_indices.append(index)
    #             #     print(f"{current_object} placed with {row['l_object']}")
    #             #     skip_turn = True
    #             # elif row['r_object'] in placed and row['l_object'] == current_object:
    #             #     # current object (l_object) is to the <category> of the r_object, get r_object's position in the position matrix, place current object to the <category> of the position
    #             #     pos = get_position(positions, row['r_object'])
    #             #     positions.append((current_object, pos[1] + pos_dict_range[row['category']][0], pos[2] +
    #             #                       pos_dict_range[row['category']][1], pos[3] + pos_dict_range[row['category']][2]))
    #             #     placed.append(current_object)
    #             #     del not_placed[0]
    #             #     resolved_indices.append(index)
    #             #     print(f"{current_object} placed with {row['l_object']}")
    #             #     skip_turn = True
    #             # ##################################

    #             ###################################
    #             # approach 2
    #             if current_object == row['l_object']:
    #                 if row['r_object'] in placed:
    #                     # place the object in consideration on required position, move it to placed list
    #                     pos = get_position(positions, row['r_object'])
    #                     positions.append((current_object, pos[1] + pos_dict_range[row['category']][0], pos[2] +
    #                                       pos_dict_range[row['category']][1],
    #                                       pos[3] + pos_dict_range[row['category']][2]))
    #                     placed.append(current_object)
    #                     resolved_indices.append(index)
    #                     del not_placed[0]
    #                     if DEBUG:
    #                         print(
    #                             f"Remove row with {row['l_object']}, {row['r_object']} as {current_object} was found in the two")
    #                 else:
    #                     # checking to see if its necessary to place the object as it does not appear anywhere
    #                     presence = only_present_once(
    #                         current_object, f_df, index)
    #                     if presence:
    #                         if only_present_once(presence, f_df, index):
    #                             positions.append((current_object, random.choice(
    #                                 [x for x in range(1, 9)]), random.choice([x for x in range(3, 7)]), 0))
    #                             placed.append(current_object)
    #                             del not_placed[0]
    #                         else:
    #                             positions.append((presence, random.choice(
    #                                 [x for x in [2, 3, 7, 8]]), random.choice([x for x in [2, 3, 7, 8]]), 0))
    #                             placed.append(presence)
    #                             del not_placed[not_placed.index(presence)]
    #                     else:
    #                         positions.append((current_object, random.choice(
    #                             [x for x in range(1, 9)]), random.choice([x for x in range(3, 7)]), 0))
    #                         placed.append(current_object)
    #                         del not_placed[0]

    #                 skip_turn = True

    #             elif current_object == row['r_object']:
    #                 if row['l_object'] in placed:
    #                     # place the object in consideration on required position, move to placed
    #                     pos = get_position(positions, row['l_object'])
    #                     positions.append((current_object, pos[1] - pos_dict_range[row['category']][0], pos[2] -
    #                                       pos_dict_range[row['category']][1],
    #                                       pos[3] - pos_dict_range[row['category']][2]))
    #                     placed.append(current_object)
    #                     resolved_indices.append(index)
    #                     del not_placed[0]
    #                     if DEBUG:
    #                         print(
    #                             f"Remove row with {row['l_object']}, {row['r_object']} as {current_object} was found in the two")
    #                 else:
    #                     # checking to see if its necessary to place the object as it does not appear anywhere
    #                     presence = only_present_once(
    #                         current_object, f_df, index)
    #                     if presence:
    #                         if only_present_once(presence, f_df, index):
    #                             positions.append((current_object, random.choice(
    #                                 [x for x in range(1, 9)]), random.choice([x for x in range(3, 7)]), 0))
    #                             placed.append(current_object)
    #                             del not_placed[0]
    #                         else:
    #                             positions.append((presence, random.choice(
    #                                 [x for x in [2, 3, 7, 8]]), random.choice([x for x in [2, 3, 7, 8]]), 0))
    #                             placed.append(presence)
    #                             del not_placed[not_placed.index(presence)]
    #                     else:
    #                         positions.append((current_object, random.choice(
    #                             [x for x in range(1, 9)]), random.choice([x for x in range(3, 7)]), 0))
    #                         placed.append(current_object)
    #                         del not_placed[0]
    #                 skip_turn = True
    #             ###################################

    #         if skip_turn:
    #             break

    #     if skip_turn:
    #         continue

    #     if DEBUG:
    #         print(f"{current_object} randomly placed")
    #     positions.append((current_object, random.choice(
    #         [x for x in range(1, 9)]), random.choice([x for x in range(3, 7)]), 0))
    #     del not_placed[0]

    #     if debug_iter > 32:
    #         exit(0)

    resolved_indices = [] # indices of dataframe that have been resolved, that is, both objects have been placed.
    while len(not_placed) > 0:
        #get list of placeable objects:
        placeable_objects = []
        placeable_objects_inds = []
        if DEBUG:
            print(f"Resolved indices: {resolved_indices}")
        for index, row in f_df.iterrows():
            if index in resolved_indices:
                continue
            if DEBUG:
                print(f"f_df line: {row['l_object']}, {row['r_object']}")
            if row['l_object'] in placed and row['r_object'] in placed:
                resolved_indices.append(index)
                continue

            for object in placed:
                if object == row['l_object']:
                    if row['r_object'] not in placeable_objects:
                        placeable_objects.append(row['r_object'])
                        placeable_objects_inds.append((index, 'r'))
                elif object == row['r_object']: 
                    if row['l_object'] not in placeable_objects:
                        placeable_objects.append(row['l_object'])
                        placeable_objects_inds.append((index, 'l'))

        # see if any object is placeable
        if len(placeable_objects) > 0:
            # try to place the placeable objects
            for i, object in enumerate(placeable_objects):
                object_to_place = placeable_objects[i]
                if DEBUG:
                    print(f"Placing {object_to_place}")
                
                index_of_otp = placeable_objects_inds[i][0]
                side_of_otp = placeable_objects_inds[i][1]
                position = f_df['category'][index_of_otp]

                if side_of_otp == 'r':
                    pos = get_position(positions, f_df['l_object'][index_of_otp])
                    if DEBUG:
                        print(pos)
                    positions.append((object_to_place, pos[1] - pos_dict_range[position][0], pos[2] -
                                        pos_dict_range[position][1],
                                        pos[3] - pos_dict_range[position][2]))
                    placed.append(object_to_place)
                    resolved_indices.append(index_of_otp)   

                    #delete object from not_placed
                    if DEBUG:
                        print(not_placed)
                    if object_to_place in not_placed:
                        del not_placed[not_placed.index(object_to_place)]
                    if DEBUG:
                        print(not_placed)
                else:
                    pos = get_position(positions, f_df['r_object'][index_of_otp])
                    if DEBUG:
                        print(pos)
                    positions.append((object_to_place, pos[1] + pos_dict_range[position][0], pos[2] +
                                        pos_dict_range[position][1],
                                        pos[3] + pos_dict_range[position][2]))
                    placed.append(object_to_place)
                    resolved_indices.append(index_of_otp)

                    #delete object from not_placed
                    if DEBUG:
                        print(not_placed)
                    if object_to_place in not_placed:
                        del not_placed[not_placed.index(object_to_place)]
                    if DEBUG:
                        print(not_placed)
        else: # if no object is placeable
            # place the object randomly while making sure it does not overlap with any other object
            if DEBUG:
                print(f"Placeable objects: {placeable_objects}")
                print(f"Placing {not_placed[0]} randomly, as cannot be placed near any placed object {placed}")
            random_choice_x_and_y = random.choice([x for x in range(3, 7)]), random.choice([x for x in range(3, 7)])
            while is_occupied(positions, random_choice_x_and_y):
                random_choice_x_and_y = random.choice([x for x in range(3, 7)]), random.choice([x for x in range(3, 7)])
            positions.append((not_placed[0], random_choice_x_and_y[0], random_choice_x_and_y[1], 0))
            placed.append(not_placed[0]) 
            del not_placed[0]
    if len(not_placed) > 0:
        print("The following objects could not be placed:", not_placed)

    return positions


def position_dataframe_walk_chronological(story, objects=None):
    """
        Walks through the input story starting from the first sentence,
        ending at the last, to return a representation of the object
        placement in 2D space. The returned positions are in normalized
        form, and are then subject to be aligned with the world size later on.

        Args:
            story (string): A story from which objects are going to be placed.
            objects (list): List of objects in story. (optional, not used)

        Returns:
            positions
              (list<tuple>): A list of tuples, of the format (object,
            position_x, position_y)
    """
    positions = []
    sentences = nltk.sent_tokenize(story)

    step = 1 / (len(sentences) + 2)

    x_pos = {
        1: [0.5],
        2: [0.33, 0.66],
        3: [0.25, 0.5, 0.75],
        4: [0.2, 0.4, 0.6, 0.8],
        5: [0.16, 0.33, 0.5, 0.66, 0.83]
    }
    y = step

    placed = []

    for sentence in sentences:
        objects = get_objects(sentence)
        num_objects = len(objects)
        for i, object in enumerate(objects):
            if object not in placed:
                positions.append((object, x_pos[num_objects][i], y))
                placed.append(object)
        y += step

    return positions


posses = normalize(position_dataframe_walk_heuristic(df, objects_in_story))

if DEBUG:
    print(posses)

    print('Level -1')
    rows = [[' '] * 10 for x in range(10)]
    for pos in posses:
        if pos[3] == -1:
            rows[pos[2]][pos[1]] = pos[0][0]

    print('-' * 23)
    for row in rows:
        print('|', end=" ")
        for item in row:
            print(item, end=" ")
        print('|')
    print('-' * 23)

    print('\nLevel 0')
    rows = [[' '] * 10 for x in range(10)]
    for pos in posses:
        if pos[3] == 0:
            rows[pos[2]][pos[1]] = pos[0][0]

    print('-' * 23)
    for row in rows:
        print('|', end=" ")
        for item in row:
            print(item, end=" ")
        print('|')
    print('-' * 23)

    print('\nLevel 1')
    rows = [[' '] * 10 for x in range(10)]
    for pos in posses:
        if pos[3] == 1:
            rows[pos[2]][pos[1]] = pos[0][0]

    print('-' * 23)
    for row in rows:
        print('|', end=" ")
        for item in row:
            print(item, end=" ")
        print('|')
    print('-' * 23)

# print(position_dataframe_walk_chronological(text, objects_in_story))


# now time to place objects in determined positions
