import os

import openai
import unreal
import json
import re
import pandas as pd
import nltk
import random

DEBUG = False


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
            
    print(list(f_objects))

    not_placed = list(f_objects)
    if len(not_placed) > 0:
        positions = [(not_placed[0], 5, 5, 0)]
        placed = [not_placed[0]]
        not_placed = not_placed[1:]
    else:
        positions = []
        placed = []
        

    # place objects from the objects list into poistions that are not in the f_objects list randomly
    for object in objects:
        if object not in f_objects and object not in terrains:
            random_choice_x_and_y = random.choice(
                [x for x in range(3, 7)]), random.choice([x for x in range(3, 7)])
            while is_occupied(positions, random_choice_x_and_y):
                random_choice_x_and_y = random.choice(
                    [x for x in range(3, 7)]), random.choice([x for x in range(3, 7)])
            positions.append(
                (object, random_choice_x_and_y[0], random_choice_x_and_y[1], 0))
            placed.append(object)

    if DEBUG:
        print(
            f'Objects: {f_objects}\n Placed: {placed}\n Not placed: {not_placed}')
        
    # old logic start
    # 
    # not_placed = list(objects)
    # 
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
    # 
    #                 skip_turn = True
    # 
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

    # old logic end

    # indices of dataframe that have been resolved, that is, both objects have been placed.
    resolved_indices = []
    while len(not_placed) > 0:
        # get list of placeable objects:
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
                    pos = get_position(
                        positions, f_df['l_object'][index_of_otp])
                    if DEBUG:
                        print(pos)
                    positions.append((object_to_place, pos[1] - pos_dict_range[position][0], pos[2] -
                                      pos_dict_range[position][1],
                                      pos[3] - pos_dict_range[position][2]))
                    placed.append(object_to_place)
                    resolved_indices.append(index_of_otp)

                    # delete object from not_placed
                    if DEBUG:
                        print(not_placed)
                    if object_to_place in not_placed:
                        del not_placed[not_placed.index(object_to_place)]
                    if DEBUG:
                        print(not_placed)
                else:
                    pos = get_position(
                        positions, f_df['r_object'][index_of_otp])
                    if DEBUG:
                        print(pos)
                    positions.append((object_to_place, pos[1] + pos_dict_range[position][0], pos[2] +
                                      pos_dict_range[position][1],
                                      pos[3] + pos_dict_range[position][2]))
                    placed.append(object_to_place)
                    resolved_indices.append(index_of_otp)

                    # delete object from not_placed
                    if DEBUG:
                        print(not_placed)
                    if object_to_place in not_placed:
                        del not_placed[not_placed.index(object_to_place)]
                    if DEBUG:
                        print(not_placed)
        else:  # if no object is placeable
            # place the object randomly while making sure it does not overlap with any other object
            if DEBUG:
                print(f"Placeable objects: {placeable_objects}")
                print(
                    f"Placing {not_placed[0]} randomly, as cannot be placed near any placed object {placed}")
            random_choice_x_and_y = random.choice(
                [x for x in range(3, 7)]), random.choice([x for x in range(3, 7)])
            while is_occupied(positions, random_choice_x_and_y):
                random_choice_x_and_y = random.choice(
                    [x for x in range(3, 7)]), random.choice([x for x in range(3, 7)])
            positions.append(
                (not_placed[0], random_choice_x_and_y[0], random_choice_x_and_y[1], 0))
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


# comment till another comment before submission
posses = position_dataframe_walk_heuristic(df, objects_in_story)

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

###########################################################
#           code above this line from another file        #
###########################################################


def meshes_dict_SM():
    dct = {
        'godray': '/Game/GothicTemple/Effects/Blueprints/Lightshaft/SM_GodRay_Plane.SM_GodRay_Plane',
        'bigbranch': '/Game/GothicTemple/Environment/Folliage/Branches/SM_BigBranch_01.SM_BigBranch_01',
        'mediumbranch': '/Game/GothicTemple/Environment/Folliage/Branches/SM_MediumBranch_01.SM_MediumBranch_01',
        'smallbranch': '/Game/GothicTemple/Environment/Folliage/Branches/SM_SmallBranch_01.SM_SmallBranch_01',
        'bushclump': '/Game/GothicTemple/Environment/Folliage/Bush/SM_BushClump_01.SM_BushClump_01',
        'bushesclumps': '/Game/GothicTemple/Environment/Folliage/Bush/SM_BushesClumps_02.SM_BushesClumps_02',
        'busheswithleaves': '/Game/GothicTemple/Environment/Folliage/Bush/SM_BushesWithLeaves_01.SM_BushesWithLeaves_01',
        'bushwithoutsnowclump': '/Game/GothicTemple/Environment/Folliage/Bush/SM_BushWithoutSnowClump_01.SM_BushWithoutSnowClump_01',
        'bushwithoutsnow': '/Game/GothicTemple/Environment/Folliage/Bush/SM_BushWithoutSnow_01.SM_BushWithoutSnow_01',
        'bush': '/Game/GothicTemple/Environment/Folliage/Bush/SM_Bush_01.SM_Bush_01',
        'driedleaf': '/Game/GothicTemple/Environment/Folliage/DriedLeaves/SM_DriedLeaf_01.SM_DriedLeaf_01',
        'driedleaves': '/Game/GothicTemple/Environment/Folliage/DriedLeaves/SM_DriedLeaves_01.SM_DriedLeaves_01',
        'grassclump': '/Game/GothicTemple/Environment/Folliage/Grass/SM_GrassClump_01.SM_GrassClump_01',
        'grass': '/Game/GothicTemple/Environment/Folliage/Grass/SM_Grass_01.SM_Grass_01',
        'pine': '/Game/GothicTemple/Environment/Folliage/Trees/SM_Pine_01.SM_Pine_01',
        'twigs': '/Game/GothicTemple/Environment/Folliage/Twigs/SM_Twigs_01.SM_Twigs_01',
        'mountain': '/Game/GothicTemple/Environment/Mountain_01/SM_Mountain_01.SM_Mountain_01',
        'backdrop': '/Game/GothicTemple/Environment/Props/Backdrop/SM_Backdrop_01.SM_Backdrop_01',
        'basicplane': '/Game/GothicTemple/Environment/Props/Backdrop/SM_BasicPlane_01.SM_BasicPlane_01',
        'cliff': '/Game/GothicTemple/Environment/Props/Cliff/SM_Cliff_Rock_01.SM_Cliff_Rock_01',
        'floorblock': '/Game/GothicTemple/Environment/Props/FloorBlocks/SM_FloorBlock_01.SM_FloorBlock_01',
        'gothicblock': '/Game/GothicTemple/Environment/Props/GothicBlocks/SM_GothicBlock_01.SM_GothicBlock_01',
        'gothiccolumnbase': '/Game/GothicTemple/Environment/Props/GothicBlocks/SM_GothicColumnBase_01.SM_GothicColumnBase_01',
        'gothiccylinder': '/Game/GothicTemple/Environment/Props/GothicBlocks/SM_GothicCylinder_01.SM_GothicCylinder_01',
        'gothicsnowtemp': '/Game/GothicTemple/Environment/Props/GothicBlocks/SM_GothicSnowTemp.SM_GothicSnowTemp',
        'gothicarc': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicArc_01.SM_GothicArc_01',
        'gothicbrokenarc': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicBrokenArc_01.SM_GothicBrokenArc_01',
        'gothicbrokenblock': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicBrokenBlock_01.SM_GothicBrokenBlock_01',
        'gothicbrokencolumn': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicBrokenColumn_01.SM_GothicBrokenColumn_01',
        'gothiccolumncorner': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicColumnCorner_01.SM_GothicColumnCorner_01',
        'gothiccolumnsmall': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicColumnSmall_01.SM_GothicColumnSmall_01',
        'gothiccolumn': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicColumn_01.SM_GothicColumn_01',
        'gothicsmallarcs': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicSmallArcs.SM_GothicSmallArcs',
        'gothicsupport': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicSupport_01.SM_GothicSupport_01',
        'gothicwallarcs': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_GothicWallArcs_01.SM_GothicWallArcs_01',
        'wall': '/Game/GothicTemple/Environment/Props/GothicTemple/SM_Wall_01.SM_Wall_01',
        'hangingsnow': '/Game/GothicTemple/Environment/Props/HangingSnow/SM_HangingSnow_01.SM_HangingSnow_01',
        'monkbase': '/Game/GothicTemple/Environment/Props/Monk/MonkBase/SM_MonkBase.SM_MonkBase',
        'monkbody': '/Game/GothicTemple/Environment/Props/Monk/MonkBody/SM_MonkBody.SM_MonkBody',
        'monkpilar': '/Game/GothicTemple/Environment/Props/Monk/MonkPilar/SM_MonkPilar.SM_MonkPilar',
        'altarbase': '/Game/GothicTemple/Environment/Props/OldTemple/Altar/SM_AltarBase.SM_AltarBase',
        'altartable': '/Game/GothicTemple/Environment/Props/OldTemple/Altar/SM_AltarTable.SM_AltarTable',
        'cross': '/Game/GothicTemple/Environment/Props/OldTemple/Cross/SM_Cross.SM_Cross',
        'crossbase': '/Game/GothicTemple/Environment/Props/OldTemple/Cross/SM_CrossBase.SM_CrossBase',
        'crossring': '/Game/GothicTemple/Environment/Props/OldTemple/Cross/SM_CrossRing.SM_CrossRing',
        'templefloor': '/Game/GothicTemple/Environment/Props/OldTemple/Floor/SM_TempleFloor_01.SM_TempleFloor_01',
        'basesupport': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_BaseSupport.SM_BaseSupport',
        'columnbase': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_ColumnBase.SM_ColumnBase',
        'columncapital': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_ColumnCapital.SM_ColumnCapital',
        'columnpedistal': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_ColumnPedistal.SM_ColumnPedistal',
        'columnpedistalbase': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_ColumnPedistalBase.SM_ColumnPedistalBase',
        'columnshaft': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_ColumnShaft.SM_ColumnShaft',
        'columnsupportangle': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_ColumnSupportAngle.SM_ColumnSupportAngle',
        'columnsupportblock': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_ColumnSupportBlock.SM_ColumnSupportBlock',
        'supportpilar': '/Game/GothicTemple/Environment/Props/OldTemple/OldTemple/SM_SupportPilar.SM_SupportPilar',
        'big': '/Game/GothicTemple/Environment/Props/Rocks/SM_Big_Rock_01.SM_Big_Rock_01',
        'medium': '/Game/GothicTemple/Environment/Props/Rocks/SM_Medium_Rock_01.SM_Medium_Rock_01',
        'pebbles': '/Game/GothicTemple/Environment/Props/Rocks/SM_Pebbles_01.SM_Pebbles_01',
        'small': '/Game/GothicTemple/Environment/Props/Rocks/SM_Small_Rock_01.SM_Small_Rock_01',
        'snowpile': '/Game/GothicTemple/Environment/Props/SnowPiles/SM_SnowPile_01.SM_SnowPile_01',
        'steps': '/Game/GothicTemple/Environment/Props/Steps/SM_Steps_01.SM_Steps_01',
        'tomb': '/Game/GothicTemple/Environment/Props/Tombs/SM_Tomb_01.SM_Tomb_01',
        'chamfercube': '/Game/LevelPrototyping/Meshes/SM_ChamferCube.SM_ChamferCube',
        'cube': '/Game/LevelPrototyping/Meshes/SM_Cube.SM_Cube',
        'cylinder': '/Game/LevelPrototyping/Meshes/SM_Cylinder.SM_Cylinder',
        'quartercylinder': '/Game/LevelPrototyping/Meshes/SM_QuarterCylinder.SM_QuarterCylinder',
        'ramp': '/Game/LevelPrototyping/Meshes/SM_Ramp.SM_Ramp',
        'groundplane': '/Game/LogCabin/Meshes/SM_Groundplane.SM_Groundplane',
        'lc': '/Game/LogCabin/Meshes/Logcabin/SM_LC_Addon_Ceiling.SM_LC_Addon_Ceiling',
        'logcabin': '/Game/LogCabin/Blueprints/BP_LogCabin_Complete.BP_LogCabin_Complete',
        'fence': '/Game/LogCabin/Meshes/LogCabin_Components/SM_Fence_A.SM_Fence_A',
        'godraycone': '/Game/LogCabin/Meshes/LogCabin_Components/SM_GodrayCone_02.SM_GodrayCone_02',
        'mdf': '/Game/LogCabin/Meshes/LogCabin_Components/SM_MDF_Roof1.SM_MDF_Roof1',
        'stairs': '/Game/LogCabin/Meshes/LogCabin_Components/SM_Stairs.SM_Stairs',
        'apple': '/Game/LogCabin/Meshes/Props/SM_Apple.SM_Apple',
        'armchair': '/Game/LogCabin/Meshes/Props/SM_Armchair.SM_Armchair',
        'babychair': '/Game/LogCabin/Meshes/Props/SM_BabyChair.SM_BabyChair',
        'bagel': '/Game/LogCabin/Meshes/Props/SM_Bagel.SM_Bagel',
        'barrel': '/Game/LogCabin/Meshes/Props/SM_Barrel.SM_Barrel',
        'basin': '/Game/LogCabin/Meshes/Props/SM_Basin.SM_Basin',
        'basket': '/Game/LogCabin/Meshes/Props/SM_Basket.SM_Basket',
        'bed': '/Game/LogCabin/Meshes/Props/SM_Bed.SM_Bed',
        'bread': '/Game/LogCabin/Meshes/Props/SM_Bread.SM_Bread',
        'brickstack': '/Game/LogCabin/Meshes/Props/SM_BrickStack.SM_BrickStack',
        'broom': '/Game/LogCabin/Meshes/Props/SM_Broom.SM_Broom',
        'chair': '/Game/LogCabin/Meshes/Props/SM_Chair.SM_Chair',
        'coffeepot': '/Game/LogCabin/Meshes/Props/SM_Coffeepot.SM_Coffeepot',
        'crate': '/Game/LogCabin/Meshes/Props/SM_Crate.SM_Crate',
        'curtain': '/Game/LogCabin/Meshes/Props/SM_Curtain_01.SM_Curtain_01',
        'cutting': '/Game/LogCabin/Meshes/Props/SM_Cutting_Board.SM_Cutting_Board',
        'debris': '/Game/LogCabin/Meshes/Props/SM_Debris.SM_Debris',
        'deerhide': '/Game/LogCabin/Meshes/Props/SM_Deerhide.SM_Deerhide',
        'dish': '/Game/LogCabin/Meshes/Props/SM_Dish_Painted.SM_Dish_Painted',
        'furnace': '/Game/LogCabin/Meshes/Props/SM_Furnace_Logs.SM_Furnace_Logs',
        'glove': '/Game/LogCabin/Meshes/Props/SM_Glove.SM_Glove',
        'hat': '/Game/LogCabin/Meshes/Props/SM_Hat.SM_Hat',
        'jug': '/Game/LogCabin/Meshes/Props/SM_Jug_01.SM_Jug_01',
        'kettle': '/Game/LogCabin/Meshes/Props/SM_Kettle.SM_Kettle',
        'kitchenrugs': '/Game/LogCabin/Meshes/Props/SM_KitchenRugs_Hanging_KitchenRugs.SM_KitchenRugs_Hanging_KitchenRugs',
        'log': '/Game/LogCabin/Meshes/Props/SM_Log_01.SM_Log_01',
        'mortar': '/Game/LogCabin/Meshes/Props/SM_Mortar.SM_Mortar',
        'mug': '/Game/LogCabin/Meshes/Props/SM_Mug.SM_Mug',
        'nail': '/Game/LogCabin/Meshes/Props/SM_Nail.SM_Nail',
        'pants': '/Game/LogCabin/Meshes/Props/SM_Pants_Folded.SM_Pants_Folded',
        'pan': '/Game/LogCabin/Meshes/Props/SM_Pan_01.SM_Pan_01',
        'pillow': '/Game/LogCabin/Meshes/Props/SM_Pillow_01.SM_Pillow_01',
        'platestack': '/Game/LogCabin/Meshes/Props/SM_Platestack_01.SM_Platestack_01',
        'plate': '/Game/LogCabin/Meshes/Props/SM_Plate_01.SM_Plate_01',
        'rock': '/Game/LogCabin/Meshes/Props/SM_Rock_01.SM_Rock_01',
        'rug': '/Game/LogCabin/Meshes/Props/SM_Rug_01.SM_Rug_01',
        'sack': '/Game/LogCabin/Meshes/Props/SM_Sack.SM_Sack',
        'shelf': '/Game/LogCabin/Meshes/Props/SM_Shelf_01.SM_Shelf_01',
        'shoe': '/Game/LogCabin/Meshes/Props/SM_Shoe.SM_Shoe',
        'stool': '/Game/LogCabin/Meshes/Props/SM_Stool.SM_Stool',
        'strainer': '/Game/LogCabin/Meshes/Props/SM_Strainer.SM_Strainer',
        'table': '/Game/LogCabin/Meshes/Props/SM_Table.SM_Table',
        'tablecloth': '/Game/LogCabin/Meshes/Props/SM_Tablecloth_01.SM_Tablecloth_01',
        'tankard': '/Game/LogCabin/Meshes/Props/SM_Tankard.SM_Tankard',
        'trough': '/Game/LogCabin/Meshes/Props/SM_Trough_01.SM_Trough_01',
        'vase': '/Game/LogCabin/Meshes/Props/SM_Vase_01.SM_Vase_01',
        'washboard': '/Game/LogCabin/Meshes/Props/SM_Washboard.SM_Washboard',
        'woodlog': '/Game/LogCabin/Meshes/Props/SM_Woodlog.SM_Woodlog',
        'cabinet': '/Game/LogCabin/Meshes/Props/Interactive/Cabinet_01/SM_Cabinet_01_Cabinet_01_Door.SM_Cabinet_01_Cabinet_01_Door',
        'cupboard': '/Game/LogCabin/Meshes/Props/Interactive/Cupboard/SM_Cupboard_CB_Door_01.SM_Cupboard_CB_Door_01',
        'door': '/Game/LogCabin/Meshes/Props/Interactive/Door/SM_Door_Door.SM_Door_Door',
        'fire': '/Game/LogCabin/Meshes/Props/Interactive/Furnace/SM_Fire_Flames.SM_Fire_Flames',
        'lantern': '/Game/LogCabin/Meshes/Props/Interactive/Lantern/SM_Lantern_Flames.SM_Lantern_Flames',
        'ak47a': '/Game/Megapack/Meshes/Favela/SM_AK47A_01.SM_AK47A_01',
        'antennasupportpart': '/Game/Megapack/Meshes/Favela/SM_AntennaSupportPart_01.SM_AntennaSupportPart_01',
        'antennasupport': '/Game/Megapack/Meshes/Favela/SM_AntennaSupport_01.SM_AntennaSupport_01',
        'antenna': '/Game/Megapack/Meshes/Favela/SM_Antenna_01.SM_Antenna_01',
        'badpart': '/Game/Megapack/Meshes/Favela/SM_BadPart_01.SM_BadPart_01',
        'bad': '/Game/Megapack/Meshes/Favela/SM_Bad_01.SM_Bad_01',
        'building': '/Game/Megapack/Meshes/Favela/SM_building_01.SM_building_01',
        'carpet': '/Game/Megapack/Meshes/Favela/SM_Carpet_01.SM_Carpet_01',
        'christstatue': '/Game/Megapack/Meshes/Favela/SM_ChristStatue_01.SM_ChristStatue_01',
        'concretefencing': '/Game/Megapack/Meshes/Favela/SM_ConcreteFencing_01.SM_ConcreteFencing_01',
        'concrete': '/Game/Megapack/Meshes/Favela/SM_Concrete_Beam_01.SM_Concrete_Beam_01',
        'cookingstovedoor': '/Game/Megapack/Meshes/Favela/SM_CookingStoveDoor_01.SM_CookingStoveDoor_01',
        'cookingstove': '/Game/Megapack/Meshes/Favela/SM_CookingStove_01.SM_CookingStove_01',
        'electricpole': '/Game/Megapack/Meshes/Favela/SM_ElectricPole_PartA_03.SM_ElectricPole_PartA_03',
        'electrosupport': '/Game/Megapack/Meshes/Favela/SM_ElectroSupport_01.SM_ElectroSupport_01',
        'fencing': '/Game/Megapack/Meshes/Favela/SM_Fencing_01.SM_Fencing_01',
        'footbalgoal': '/Game/Megapack/Meshes/Favela/SM_FootbalGoal_01.SM_FootbalGoal_01',
        'gas': '/Game/Megapack/Meshes/Favela/SM_Gas_Pipe_01.SM_Gas_Pipe_01',
        'lampa': '/Game/Megapack/Meshes/Favela/SM_LampA_01.SM_LampA_01',
        'lampb': '/Game/Megapack/Meshes/Favela/SM_LampB_01.SM_LampB_01',
        'mainborder': '/Game/Megapack/Meshes/Favela/SM_MainBorder_01.SM_MainBorder_01',
        'mainroad': '/Game/Megapack/Meshes/Favela/SM_MainRoad_01.SM_MainRoad_01',
        'mattress': '/Game/Megapack/Meshes/Favela/SM_Mattress_01.SM_Mattress_01',
        'metalbucket': '/Game/Megapack/Meshes/Favela/SM_MetalBucket_01.SM_MetalBucket_01',
        'metalrail': '/Game/Megapack/Meshes/Favela/SM_MetalRail_01.SM_MetalRail_01',
        'metal': '/Game/Megapack/Meshes/Favela/SM_Metal_Bracket_01.SM_Metal_Bracket_01',
        'monoraila': '/Game/Megapack/Meshes/Favela/SM_MonorailA_01.SM_MonorailA_01',
        'monorailcolumna': '/Game/Megapack/Meshes/Favela/SM_MonorailColumnA_01.SM_MonorailColumnA_01',
        'old': '/Game/Megapack/Meshes/Favela/SM_Old_Stair_01.SM_Old_Stair_01',
        'pillar': '/Game/Megapack/Meshes/Favela/SM_Pillar_01.SM_Pillar_01',
        'plane': '/Game/Megapack/Meshes/Favela/SM_Plane.SM_Plane',
        'podium': '/Game/Megapack/Meshes/Favela/SM_Podium_01.SM_Podium_01',
        'rad': '/Game/Megapack/Meshes/Favela/SM_Rad_01.SM_Rad_01',
        'rain': '/Game/Megapack/Meshes/Favela/SM_Rain_Pipe_01.SM_Rain_Pipe_01',
        'refrigerator': '/Game/Megapack/Meshes/Favela/SM_Refrigerator_01.SM_Refrigerator_01',
        'scanetarpaulinclear': '/Game/Megapack/Meshes/Favela/SM_ScaneTarpaulinClear_01.SM_ScaneTarpaulinClear_01',
        'sewer': '/Game/Megapack/Meshes/Favela/SM_Sewer_01.SM_Sewer_01',
        'sidewalk': '/Game/Megapack/Meshes/Favela/SM_sidewalk_01.SM_sidewalk_01',
        'slatea': '/Game/Megapack/Meshes/Favela/SM_SlateA_02.SM_SlateA_02',
        'slate': '/Game/Megapack/Meshes/Favela/SM_Slate_01.SM_Slate_01',
        'soccernet': '/Game/Megapack/Meshes/Favela/SM_SoccerNet_01.SM_SoccerNet_01',
        'speakers': '/Game/Megapack/Meshes/Favela/SM_Speakers_01.SM_Speakers_01',
        'stair': '/Game/Megapack/Meshes/Favela/SM_Stair_01.SM_Stair_01',
        'stand': '/Game/Megapack/Meshes/Favela/SM_Stand_01.SM_Stand_01',
        'streetlamp': '/Game/Megapack/Meshes/Favela/SM_StreetLamp_02.SM_StreetLamp_02',
        'tileplate': '/Game/Megapack/Meshes/Favela/SM_TilePlate_01.SM_TilePlate_01',
        'walldoor': '/Game/Megapack/Meshes/Favela/SM_WallDoor_01.SM_WallDoor_01',
        'waterdispenserrag': '/Game/Megapack/Meshes/Favela/SM_WaterDispenserRag_01.SM_WaterDispenserRag_01',
        'waterdispenser': '/Game/Megapack/Meshes/Favela/SM_WaterDispenser_01.SM_WaterDispenser_01',
        'windows': '/Game/Megapack/Meshes/Favela/SM_windows_01.SM_windows_01',
        'window': '/Game/Megapack/Meshes/Favela/SM_Window_Frame_01.SM_Window_Frame_01',
        'wooden': '/Game/Megapack/Meshes/Favela/SM_Wooden_part_01.SM_Wooden_part_01',
        'yellow': '/Game/Megapack/Meshes/Favela/SM_Yellow_01.SM_Yellow_01',
        'brickwallcorner': '/Game/Megapack/Meshes/Favela/Decals/SM_BrickWallCorner_01.SM_BrickWallCorner_01',
        'decal': '/Game/Megapack/Meshes/Favela/Decals/SM_Decal_Corner_01.SM_Decal_Corner_01',
        'clothes': '/Game/Megapack/Meshes/Favela/Mannequin/SM_Clothes_01.SM_Clothes_01',
        'mannequin': '/Game/Megapack/Meshes/Favela/Mannequin/SM_Mannequin_01.SM_Mannequin_01',
        'plant': '/Game/Megapack/Meshes/Favela/Plants/SM_Plant_01.SM_Plant_01',
        'air': '/Game/Megapack/Meshes/MiddleEast/SM_Air_Conditioning_01.SM_Air_Conditioning_01',
        'awning': '/Game/Megapack/Meshes/MiddleEast/SM_awning_01.SM_awning_01',
        'balcony': '/Game/Megapack/Meshes/MiddleEast/SM_balcony_01.SM_balcony_01',
        'barbed': '/Game/Megapack/Meshes/MiddleEast/SM_Barbed_wire_01.SM_Barbed_wire_01',
        'bridge': '/Game/Megapack/Meshes/MiddleEast/SM_bridge_01.SM_bridge_01',
        'cardboard': '/Game/Megapack/Meshes/MiddleEast/SM_Cardboard_box_01.SM_Cardboard_box_01',
        'cart': '/Game/Megapack/Meshes/MiddleEast/SM_Cart_01.SM_Cart_01',
        'channel': '/Game/Megapack/Meshes/MiddleEast/SM_channel_01.SM_channel_01',
        'cigarette': '/Game/Megapack/Meshes/MiddleEast/SM_cigarette_butt_01.SM_cigarette_butt_01',
        'crumpled': '/Game/Megapack/Meshes/MiddleEast/SM_crumpled_cup.SM_crumpled_cup',
        'cup': '/Game/Megapack/Meshes/MiddleEast/SM_cup.SM_cup',
        'doorway': '/Game/Megapack/Meshes/MiddleEast/SM_Doorway_01.SM_Doorway_01',
        'dryer': '/Game/Megapack/Meshes/MiddleEast/SM_Dryer_01.SM_Dryer_01',
        'electrical': '/Game/Megapack/Meshes/MiddleEast/SM_electrical_contact_01.SM_electrical_contact_01',
        'electric': '/Game/Megapack/Meshes/MiddleEast/SM_Electric_Pole_01.SM_Electric_Pole_01',
        'flagpole': '/Game/Megapack/Meshes/MiddleEast/SM_flagpole_01.SM_flagpole_01',
        'garbage': '/Game/Megapack/Meshes/MiddleEast/SM_Garbage_bag_01.SM_Garbage_bag_01',
        'glass': '/Game/Megapack/Meshes/MiddleEast/SM_glass_01.SM_glass_01',
        'gravel': '/Game/Megapack/Meshes/MiddleEast/SM_gravel_01.SM_gravel_01',
        'house': '/Game/Megapack/Meshes/MiddleEast/SM_House_01.SM_House_01',
        'market': '/Game/Megapack/Meshes/MiddleEast/SM_market_table_01.SM_market_table_01',
        'paper': '/Game/Megapack/Meshes/MiddleEast/SM_Paper.SM_Paper',
        'pipe': '/Game/Megapack/Meshes/MiddleEast/SM_Pipe_01.SM_Pipe_01',
        'platform': '/Game/Megapack/Meshes/MiddleEast/SM_Platform_Water_Tank_01.SM_Platform_Water_Tank_01',
        'road': '/Game/Megapack/Meshes/MiddleEast/SM_road_02.SM_road_02',
        'support': '/Game/Megapack/Meshes/MiddleEast/SM_Support_01.SM_Support_01',
        'tent': '/Game/Megapack/Meshes/MiddleEast/SM_Tent_01.SM_Tent_01',
        'tile': '/Game/Megapack/Meshes/MiddleEast/SM_Tile_01.SM_Tile_01',
        'tin': '/Game/Megapack/Meshes/MiddleEast/SM_tin_of_paint_01.SM_tin_of_paint_01',
        'water': '/Game/Megapack/Meshes/MiddleEast/SM_Water_Pipe_01.SM_Water_Pipe_01',
        'wheel': '/Game/Megapack/Meshes/MiddleEast/SM_wheel_01.SM_wheel_01',
        'wires': '/Game/Megapack/Meshes/MiddleEast/SM_Wires_01.SM_Wires_01',
        'graffiti': '/Game/Megapack/Meshes/MiddleEast/Decals/SM_Graffiti_Decal_00.SM_Graffiti_Decal_00',
        'fieldgrass': '/Game/Megapack/Meshes/MiddleEast/Grass/SM_FieldGrass_01.SM_FieldGrass_01',
        'wire': '/Game/Megapack/Meshes/MiddleEast/Wires/SM_wire_part_01.SM_wire_part_01',
        'advertisingframe': '/Game/Megapack/Meshes/Yakohama/SM_AdvertisingFrame_01.SM_AdvertisingFrame_01',
        'advertisinglight': '/Game/Megapack/Meshes/Yakohama/SM_AdvertisingLight_01.SM_AdvertisingLight_01',
        'bench': '/Game/Megapack/Meshes/Yakohama/SM_Bench_01.SM_Bench_01',
        'bgbuilding': '/Game/Megapack/Meshes/Yakohama/SM_BGBuilding_02.SM_BGBuilding_02',
        'billboarddecal': '/Game/Megapack/Meshes/Yakohama/SM_BillboardDecal_01.SM_BillboardDecal_01',
        'billboards': '/Game/Megapack/Meshes/Yakohama/SM_Billboards_01.SM_Billboards_01',
        'blindtile': '/Game/Megapack/Meshes/Yakohama/SM_BlindTile_01.SM_BlindTile_01',
        'border': '/Game/Megapack/Meshes/Yakohama/SM_Border_01.SM_Border_01',
        'bottle': '/Game/Megapack/Meshes/Yakohama/SM_Bottle_01.SM_Bottle_01',
        'bridgesidewalk': '/Game/Megapack/Meshes/Yakohama/SM_BridgeSidewalk_01.SM_BridgeSidewalk_01',
        'bridgewall': '/Game/Megapack/Meshes/Yakohama/SM_bridgeWall_01.SM_bridgeWall_01',
        'buildingfloortipe': '/Game/Megapack/Meshes/Yakohama/SM_BuildingFloorTipe_01.SM_BuildingFloorTipe_01',
        'buildingpart': '/Game/Megapack/Meshes/Yakohama/SM_BuildingPart_02.SM_BuildingPart_02',
        'canopy': '/Game/Megapack/Meshes/Yakohama/SM_Canopy_01.SM_Canopy_01',
        'citylight': '/Game/Megapack/Meshes/Yakohama/SM_Citylight_02.SM_Citylight_02',
        'concreteblock': '/Game/Megapack/Meshes/Yakohama/SM_ConcreteBlock_02.SM_ConcreteBlock_02',
        'concretecornice': '/Game/Megapack/Meshes/Yakohama/SM_ConcreteCornice_01.SM_ConcreteCornice_01',
        'concretecurb': '/Game/Megapack/Meshes/Yakohama/SM_ConcreteCurb_01.SM_ConcreteCurb_01',
        'cycroom': '/Game/Megapack/Meshes/Yakohama/SM_CycRoom_01.SM_CycRoom_01',
        'doorpart': '/Game/Megapack/Meshes/Yakohama/SM_DoorPart_04.SM_DoorPart_04',
        'electricbox': '/Game/Megapack/Meshes/Yakohama/SM_ElectricBox_01.SM_ElectricBox_01',
        'entrance': '/Game/Megapack/Meshes/Yakohama/SM_Entrance_01.SM_Entrance_01',
        'escalatorbase': '/Game/Megapack/Meshes/Yakohama/SM_EscalatorBase_01.SM_EscalatorBase_01',
        'escalator': '/Game/Megapack/Meshes/Yakohama/SM_Escalator_01.SM_Escalator_01',
        'floor': '/Game/Megapack/Meshes/Yakohama/SM_Floor_01.SM_Floor_01',
        'flowerbed': '/Game/Megapack/Meshes/Yakohama/SM_Flowerbed_01.SM_Flowerbed_01',
        'flowerpots': '/Game/Megapack/Meshes/Yakohama/SM_FlowerPots_01.SM_FlowerPots_01',
        'glassdoor': '/Game/Megapack/Meshes/Yakohama/SM_GlassDoor_02.SM_GlassDoor_02',
        'handrail': '/Game/Megapack/Meshes/Yakohama/SM_Handrail_01.SM_Handrail_01',
        'jalousie': '/Game/Megapack/Meshes/Yakohama/SM_Jalousie_01.SM_Jalousie_01',
        'metalcan': '/Game/Megapack/Meshes/Yakohama/SM_MetalCan_01.SM_MetalCan_01',
        'metalfance': '/Game/Megapack/Meshes/Yakohama/SM_MetalFance_03.SM_MetalFance_03',
        'metalshelves': '/Game/Megapack/Meshes/Yakohama/SM_MetalShelves_02.SM_MetalShelves_02',
        'plants': '/Game/Megapack/Meshes/Yakohama/SM_Plants_01.SM_Plants_01',
        'plasticbox': '/Game/Megapack/Meshes/Yakohama/SM_PlasticBox_01.SM_PlasticBox_01',
        'polyethylene': '/Game/Megapack/Meshes/Yakohama/SM_Polyethylene_01.SM_Polyethylene_01',
        'props': '/Game/Megapack/Meshes/Yakohama/SM_Props_01.SM_Props_01',
        'pylon': '/Game/Megapack/Meshes/Yakohama/SM_Pylon_01.SM_Pylon_01',
        'railways': '/Game/Megapack/Meshes/Yakohama/SM_Railways_01.SM_Railways_01',
        'roadcone': '/Game/Megapack/Meshes/Yakohama/SM_RoadCone_01.SM_RoadCone_01',
        'signboardem': '/Game/Megapack/Meshes/Yakohama/SM_SignboardEM_02.SM_SignboardEM_02',
        'signboard': '/Game/Megapack/Meshes/Yakohama/SM_Signboard_01.SM_Signboard_01',
        'signtext': '/Game/Megapack/Meshes/Yakohama/SM_SignText_01.SM_SignText_01',
        'sign': '/Game/Megapack/Meshes/Yakohama/SM_Sign_03.SM_Sign_03',
        'streetdoorframe': '/Game/Megapack/Meshes/Yakohama/SM_StreetDoorFrame_01.SM_StreetDoorFrame_01',
        'streetdoorpart': '/Game/Megapack/Meshes/Yakohama/SM_StreetDoorPart_01.SM_StreetDoorPart_01',
        'supportforpipe': '/Game/Megapack/Meshes/Yakohama/SM_SupportForPipe_01.SM_SupportForPipe_01',
        'supportoverpassspline': '/Game/Megapack/Meshes/Yakohama/SM_SupportOverpassSpline_01.SM_SupportOverpassSpline_01',
        'supportoverpass': '/Game/Megapack/Meshes/Yakohama/SM_SupportOverpass_01.SM_SupportOverpass_01',
        'tessplane': '/Game/Megapack/Meshes/Yakohama/SM_TessPlane_01.SM_TessPlane_01',
        'ticketmachine': '/Game/Megapack/Meshes/Yakohama/SM_TicketMachine_01.SM_TicketMachine_01',
        'trainstationglass': '/Game/Megapack/Meshes/Yakohama/SM_TrainStationGlass_01.SM_TrainStationGlass_01',
        'train': '/Game/Megapack/Meshes/Yakohama/SM_Train_Lamp_01.SM_Train_Lamp_01',
        'trashbox': '/Game/Megapack/Meshes/Yakohama/SM_TrashBox_02.SM_TrashBox_02',
        'vendingmachine': '/Game/Megapack/Meshes/Yakohama/SM_VendingMachine_04.SM_VendingMachine_04',
        'ventilationtube': '/Game/Megapack/Meshes/Yakohama/SM_VentilationTube_01.SM_VentilationTube_01',
        'windowframe': '/Game/Megapack/Meshes/Yakohama/SM_WindowFrame_01.SM_WindowFrame_01',
        'windowsill': '/Game/Megapack/Meshes/Yakohama/SM_WindowSill_01.SM_WindowSill_01',
        'bgbuildingplane': '/Game/Megapack/Meshes/Yakohama/BGPlaneBuildings/SM_BGBuildingPlane_01.SM_BGBuildingPlane_01',
        'buildingwindowsplaneemi': '/Game/Megapack/Meshes/Yakohama/BGPlaneBuildings/SM_BuildingWindowsPlaneEMI_01.SM_BuildingWindowsPlaneEMI_01',
        'fl1': '/Game/Megapack/Meshes/Yakohama/Plants/SM_FL1.SM_FL1',
        'fl2': '/Game/Megapack/Meshes/Yakohama/Plants/SM_FL2.SM_FL2',
        'fl3': '/Game/Megapack/Meshes/Yakohama/Plants/SM_FL3.SM_FL3',
        'pirate': '/Game/Pirate/Mesh_UE4/Weapon/SM_Pirate_Pistol.SM_Pirate_Pistol',
        'simplefogsheet': '/Game/ProceduralBuildingGenerator/Effects/FogSheet/Mesh/SM_SimpleFogSheet.SM_SimpleFogSheet',
        'chimneysmoke': '/Game/ProceduralBuildingGenerator/Effects/Smoke/Meshes/SM_ChimneySmoke.SM_ChimneySmoke',
        'leaf': '/Game/ProceduralBuildingGenerator/Effects/Trash/Meshes/SM_leaf.SM_leaf',
        'skysphere': '/Game/ProceduralBuildingGenerator/Materials/Sky/SM_SkySphere_Cloudy.SM_SkySphere_Cloudy',
        'slums': '/Game/ProceduralBuildingGenerator/Meshes/Derived/SM_Slums_Grating_01a_2.SM_Slums_Grating_01a_2',
        'aspen': '/Game/ProceduralBuildingGenerator/Meshes/Foliage/SM_Aspen_Tree_01.SM_Aspen_Tree_01',
        'seagull': '/Game/ProceduralBuildingGenerator/Meshes/Props/SM_Seagull.SM_Seagull',
        'streetlight': '/Game/ProceduralBuildingGenerator/Meshes/Slum/SM_Streetlight.SM_Streetlight',
        's': '/Game/ProceduralBuildingGenerator/Meshes/Slum/SM_S_Searchlight_01.SM_S_Searchlight_01',
        'splash': '/Game/ProceduralBuildingGenerator/Meshes/Water/SM_Splash.SM_Splash',
        'arrows': '/Game/ProceduralNaturePack/EPIC_StarterContent/Blueprints/Assets/SM_Arrows.SM_Arrows',
        'birds': '/Game/RuralAustralia/Effects/Birds/Meshes/SM_Birds_01.SM_Birds_01',
        'twig': '/Game/RuralAustralia/Effects/FallingLeaves/Meshes/SM_Twig_01.SM_Twig_01',
        'horizon': '/Game/RuralAustralia/Landscape/Horizon_01/SM_Horizon_01.SM_Horizon_01',
        'scatter': '/Game/RuralAustralia/Scatter/SM_Scatter_01_A.SM_Scatter_01_A',
        'delineator': '/Game/RuralAustralia/StaticMeshes/Props/Delineator_01/SM_Delineator_01.SM_Delineator_01',
        'kangaroosign': '/Game/RuralAustralia/StaticMeshes/Props/KangarooSign_01/SM_KangarooSign_01.SM_KangarooSign_01',
        'reflector': '/Game/RuralAustralia/StaticMeshes/Props/Reflector_01/SM_Reflector_01.SM_Reflector_01',
        'snake': '/Game/RuralAustralia/StaticMeshes/Props/Snake_01/SM_Snake_01.SM_Snake_01',
        'ridge': '/Game/RuralAustralia/StaticMeshes/Rocks/Ridge_Dirt_01/SM_Ridge_Dirt_01_A.SM_Ridge_Dirt_01_A',
        'grasstree': '/Game/RuralAustralia/StaticMeshes/Vegetation/GrassTree_01/SM_GrassTree_01.SM_GrassTree_01',
        'roots': '/Game/RuralAustralia/StaticMeshes/Vegetation/Roots_01/SM_Roots_01.SM_Roots_01',
        'tree': '/Game/RuralAustralia/StaticMeshes/Vegetation/Tree_L_01/SM_Tree_L_01.SM_Tree_L_01',
        'assetplatform': '/Game/StarterContent/Architecture/SM_AssetPlatform.SM_AssetPlatform',
        'cornerframe': '/Game/StarterContent/Props/SM_CornerFrame.SM_CornerFrame',
        'couch': '/Game/StarterContent/Props/SM_Couch.SM_Couch',
        'doorframe': '/Game/StarterContent/Props/SM_DoorFrame.SM_DoorFrame',
        'glasswindow': '/Game/StarterContent/Props/SM_GlassWindow.SM_GlassWindow',
        'lamp': '/Game/StarterContent/Props/SM_Lamp_Ceiling.SM_Lamp_Ceiling',
        'matpreviewmesh': '/Game/StarterContent/Props/SM_MatPreviewMesh_02.SM_MatPreviewMesh_02',
        'pillarframe': '/Game/StarterContent/Props/SM_PillarFrame.SM_PillarFrame',
        'pillarframe300': '/Game/StarterContent/Props/SM_PillarFrame300.SM_PillarFrame300',
        'statue': '/Game/StarterContent/Props/SM_Statue.SM_Statue',
        'tableround': '/Game/StarterContent/Props/SM_TableRound.SM_TableRound',
    }
    return dct


def meshes_dict_SK():
    dct = {
        'crocodile': '/Game/AfricanAnimalsPack/Crocodile/Meshes/SK_Crocodile.SK_Crocodile',
        'elephant': '/Game/AfricanAnimalsPack/Elephant/Meshes/SK_Elephant.SK_Elephant',
        'elephanttusksbig': '/Game/AfricanAnimalsPack/Elephant/Meshes/SK_ElephantTusksBig.SK_ElephantTusksBig',
        'elephanttusksmedium': '/Game/AfricanAnimalsPack/Elephant/Meshes/SK_ElephantTusksMedium.SK_ElephantTusksMedium',
        'elephanttuskssmall': '/Game/AfricanAnimalsPack/Elephant/Meshes/SK_ElephantTusksSmall.SK_ElephantTusksSmall',
        'hippopotamus': '/Game/AfricanAnimalsPack/Hippopotamus/Meshes/SK_Hippopotamus.SK_Hippopotamus',
        'lioness': '/Game/AfricanAnimalsPack/LionAndLioness/Meshes/SK_Lioness_LOD0.SK_Lioness_LOD0',
        'lion': '/Game/AfricanAnimalsPack/LionAndLioness/Meshes/SK_Lion_LOD0.SK_Lion_LOD0',
        'rhinoceros': '/Game/AfricanAnimalsPack/Rhinoceros/Meshes/SK_Rhinoceros.SK_Rhinoceros',
        'zebra': '/Game/AfricanAnimalsPack/Zebra/Meshes/SK_Zebra.SK_Zebra',
        'mannequin': '/Game/Characters/Mannequins/Meshes/SK_Mannequin.SK_Mannequin',
        'flag': '/Game/Megapack/Meshes/MiddleEast/SK_flag_01.SK_flag_01',
        'pirate': '/Game/Pirate/Mesh_UE4/Full/SK_Pirate_Full_01.SK_Pirate_Full_01',
    }
    return dct


meshes_SM = {
    'forest_pcg_volume': '/Game/Blueprints/BP_ProceduralGrass.BP_ProceduralGrass',
    'desert_pcg_volume': '/Game/Blueprints/BP_ProceduralDesert.BP_ProceduralDesert',
    'snow_pcg_volume': '/Game/Blueprints/BP_ProceduralSnow.BP_ProceduralSnow',
    'forest_pcg_volume_low': '/Game/Blueprints/BP_ProceduralGrass_Low.BP_ProceduralGrass_Low',
    'forest_pcg_volume_high': '/Game/Blueprints/BP_ProceduralGrass_High.BP_ProceduralGrass_High',
    'desert_pcg_volume_low': '/Game/Blueprints/BP_ProceduralDesert_Low.BP_ProceduralDesert_Low',
    'desert_pcg_volume_high': '/Game/Blueprints/BP_ProceduralDesert_High.BP_ProceduralDesert_High',
    'snow_pcg_volume_low': '/Game/Blueprints/BP_ProceduralSnow_Low.BP_ProceduralSnow_Low',
    'snow_pcg_volume_high': '/Game/Blueprints/BP_ProceduralSnow_High.BP_ProceduralSnow_High',
}


meshes_SM.update(meshes_dict_SM())
meshes_SM.update(meshes_dict_SK())

events = {
    'discovery': '/Game/E_Volume.E_Volume'
}

terrain_materials = {
    'forest': '/Game/Megascans/Surfaces/Dried_Grass_On_Damp_Soil_scnmstp0/MI_Dried_Grass_On_Damp_Soil_scnmstp0_1K.MI_Dried_Grass_On_Damp_Soil_scnmstp0_1K',
    'desert': '/Game/Megascans/Surfaces/Canyon_Sandy_Mud_wdvcaca/MI_Canyon_Sandy_Mud_wdvcaca_1K.MI_Canyon_Sandy_Mud_wdvcaca_1K',
    'snow': '/Game/Megascans/Surfaces/Fresh_Snow_ugkieimdy/MI_Fresh_Snow_ugkieimdy_1K.MI_Fresh_Snow_ugkieimdy_1K',
}


def spawn_actor(location, mesh_location, is_mesh=True, size_mod=True, is_e=False, e_name=None):

    new_cube = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.StaticMeshActor if is_mesh else unreal.EditorAssetLibrary.load_blueprint_class(
            mesh_location),
        # mesh_location,
        location=location,
    )

    if is_e:
        print("Adding e for", e_name)
        new_cube.set_editor_properties({"Object_name": e_name + " discovered"})

    if is_mesh:
        mesh = unreal.load_object(None, mesh_location)
        mesh_component = new_cube.get_editor_property('Static_mesh_component')
        mesh_component.set_static_mesh(mesh)
    else:
        if size_mod:
            if is_e:
                new_cube.set_actor_scale3d([15, 15, 5])
            else:
                new_cube.set_actor_scale3d([15, 15, 1])


def main():
    unreal.PlayerStart()
    # 
    openai.api_key = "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"
    # # print("Enter starting prompt for story, or leave empty for autogeneration.")
    # # user_input = input(">>")
    # user_input = ""
    # if user_input == "":
    #     prompt = "Generate a linear story for an interactive story video game that takes place in a desert, with no backstory or time skips."
    # else:
    #     prompt = "Generate a linear story for an interactive story video game that takes place in a desert, with no backstory or time skips, that continues from below prompt.\n" + user_input
    # 
    # response = openai.Completion.create(
    # model="text-davinci-003",
    # prompt=prompt,
    # temperature=1,
    # max_tokens=1000,
    # top_p=1,
    # frequency_penalty=0.5,
    # presence_penalty=0
    # )
    # 
    # print(response.choices[0].text)
    # 
    # # objects = get_objects_single("wood texture with seagull and snake and ak47a and lampa and tyre and streetlamp and window and cart and stand")
    # objects = get_objects_single(response.choices[0].text)

    # load the story input.
    print("python loads, the story input is")

    user_input = ''
    if len(os.sys.argv) > 1:
        print(' '.join(os.sys.argv[1:]))
        user_input = ' '.join(os.sys.argv[1:])
    elif os.path.isfile(r'C:\Users\Moaz Tahir\Documents\GitHub\GameGini\gini_codes\fyp2_mid\input.txt'):
        user_input = open(
            r'C:\Users\Moaz Tahir\Documents\GitHub\GameGini\gini_codes\fyp2_mid\input.txt', 'r').read()
        print(user_input)
    if user_input == '':
        print("no input, using predefined story")
        story = """
        {"story": "The was a person inside a hut. The hut was in a desert. The home was next to a shop. The shop was behind a cliff. The cliff was near a car.",
        "buildings": ["home"],
        "terrain": ["desert"]}
        """
        dct = json.loads(story)
        user_input = dct['story']
    elif len(user_input) < 20:
        #generate story further
        prompt = "Generate a linear story for an interactive experience with proper textual descriptions of scene objects placement relative to each other (e.g., a house in front of a table), with no backstory or time skips, that continues from below prompt.\n" + user_input
        response = openai.Completion.create(
        model="text-davinci-003",
        prompt=prompt,
        temperature=1,
        max_tokens=1000,
        top_p=1,
        frequency_penalty=0.5,
        presence_penalty=0
        )
        user_input = response.choices[0].text

    # unreal.EditorLevelLibrary.get_all_level_actors()[0].get_owner().get_component_by_class(unreal.WidgetInteractionComponent)

    # remoce all actors except skybox and necessities
    for i in unreal.EditorLevelLibrary.get_all_level_actors():
        if i.get_fname() == 'Floor' or str(i.get_fname())[:6] == 'Static' or str(i.get_name())[:2] == 'BP' or str(i.get_name())[:2] == 'S_' or str(i.get_name())[:2] == 'SK':
            unreal.EditorLevelLibrary.destroy_actor(i)

    if user_input.find('night') != -1:
        for actor in unreal.EditorLevelLibrary.get_all_level_actors():
            if str(actor.get_fname())[:4] == 'Dire':
                actor.set_actor_rotation(unreal.Rotator(0, 2, 0), False)
                break
        for actor in unreal.EditorLevelLibrary.get_all_level_actors():
            if str(actor.get_fname())[:4] == 
                color = unreal.LinearColor()'SkyL':
                color.set_from_hsv(204, 1, 0.155926, a=1.0)
                actor.get_editor_property('light_component').set_editor_property(
                    'light_color', color.to_color())
                break
    else:
        for actor in unreal.EditorLevelLibrary.get_all_level_actors():
            if str(actor.get_fname())[:4] == 'Dire':
                actor.set_actor_rotation(unreal.Rotator(0, -46, 0), False)
                break
        for actor in unreal.EditorLevelLibrary.get_all_level_actors():
            if str(actor.get_fname())[:4] == 'SkyL':
                color = unreal.LinearColor()
                color.set_from_hsv(41.767975, 0.737749, 1.0, a=1.0)
                actor.get_editor_property('light_component').set_editor_property(
                    'light_color', color.to_color())
                break

    # get objects in text story
    objects = get_objects(user_input)

    # text to dataframe
    df = text_to_df(user_input)

    # separate terrain and other assets
    terrain = [object for object in objects if object in list(
        terrain_materials.keys())]
    
    for terrain_type in terrains:
        if user_input.find(terrain_type) != -1:
            terrain = [terrain_type]
            break
    
    if len(terrain) == 0:
        print("No terrain keyword found, using default (forest).")
        terrain = ['forest']
    print(f'Terrain is: {terrain}')
    assets = [object for object in objects if object not in terrain]

    for obj in objects:
        if obj not in assets and obj not in terrain:
            print(
                f"Mesh/Material find error: Object {obj} has no asset or terrain materials.")

    terrain_mat = None
    if len(terrain) > 0:
        terrain_mat = terrain[0]
        print(f"Setting material {terrain_mat} on floor")
        for i in unreal.EditorLevelLibrary.get_all_level_actors():
            if str(i.get_fname())[:9] == 'Landscape':
                i.landscape_material = unreal.load_asset(
                    terrain_materials[terrain_mat])
    else:
        print("No terrain texture found, not applying textures.")

    grid = [[None for _ in range(0, 12)] for _ in range(0, 12)]

    # dataframe to positioning
    locations = normalize(position_dataframe_walk_heuristic(df, assets))

    for loc in locations:
        grid[loc[1]][loc[2]] = loc

    # place pcg volumes on edges
    if terrain_mat:
        for i in range(0, 12):
            for j in range(0, 12):
                if i in [0, 11] or j in [0, 11]:
                    grid[i][j] = (terrain_mat + '_pcg_volume_high', i, j, 0)
                elif i in [1, 2, 9, 10] or j in [1, 2, 9, 10]:
                    grid[i][j] = (terrain_mat + '_pcg_volume', i, j, 0)
                else:
                    grid[i][j] = (terrain_mat + '_pcg_volume_low', i, j, 0)
            print(f"Placed at {i}")

    # spawn pcg volumes
    for x in range(0, 12):
        for y in range(0, 12):
            asset = grid[x][y]
            if asset:
                # print(f"Spawning {asset[0]}")
                try:
                    spawn_actor(unreal.Vector(
                        asset[1]*5000 - 22000, asset[2]*5000 - 22000, asset[3]*1), meshes_SM[asset[0]], False)
                except:
                    print(f"Actor {asset[0]} unable to be spawned.")

    # spawn other assets
    for loc in locations:
        try:
            if loc[0] in list(meshes_SM.keys()):
                spawn_actor(unreal.Vector(
                    (loc[1] + 1)*3000 - 13000 + random.randint(-200, 200), (loc[2] + 1)*3000 - 13000 + random.randint(-200, 200), (loc[3])*500), meshes_SM[loc[0]], True if meshes_SM[loc[0]].split('.')[-1][:2] != 'BP' else False, False)
                
                for key in list(events.keys()):
                    if key in user_input:
                        spawn_actor(unreal.Vector(
                            (loc[1] + 1)*3000 - 13000 + random.randint(-200, 200), (loc[2] + 1)*3000 - 13000 + random.randint(-200, 200), (loc[3])*500), events[key], False, True, True, loc[0])
                print(f"Actor {loc[0]} unable to be spawned due to missing asset.")
        except:
            print(f"Actor {loc[0]} unable to be spawned due to error.")


main()
