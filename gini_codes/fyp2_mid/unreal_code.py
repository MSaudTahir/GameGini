import unreal
import os
import json
import nltk
import pandas as pd
from rulepositioning import objects_in_story, position_dataframe_walk_heuristic, text_to_df

meshes_SM = {
    'forest_pcg_volume': '',
    'desert_pcg_volume': '',
    'snow_pcg_volume': '',
}

terrain_materials = {
    'forest': '',
    'desert': '',
    'snow': '',
}


def spawn_actor(location, mesh_location):
    new_cube = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.StaticMeshActor,
        location=location,
    )

    mesh = unreal.load_object(None, mesh_location)

    mesh_component = new_cube.get_editor_property('Static_mesh_component')
    mesh_component.set_static_mesh(mesh)


def main():
    unreal.PlayerStart()

    # openai.api_key = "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"
    # # print("Enter starting prompt for story, or leave empty for autogeneration.")
    # # user_input = input(">>")
    # user_input = ""
    # if user_input == "":
    #     prompt = "Generate a linear story for an interactive story video game that takes place in a desert, with no backstory or time skips."
    # else:
    #     prompt = "Generate a linear story for an interactive story video game that takes place in a desert, with no backstory or time skips, that continues from below prompt.\n" + user_input

    # response = openai.Completion.create(
    # model="text-davinci-003",
    # prompt=prompt,
    # temperature=1,
    # max_tokens=1000,
    # top_p=1,
    # frequency_penalty=0.5,
    # presence_penalty=0
    # )

    # print(response.choices[0].text)

    # # objects = get_objects_single("wood texture with seagull and snake and ak47a and lampa and tyre and streetlamp and window and cart and stand")
    # objects = get_objects_single(response.choices[0].text)

    # load the story input.
    print("python loads, the story input is")
    if len(os.sys.argv) > 1:
        print(' '.join(os.sys.argv[1:]))
        user_input = ' '.join(os.sys.argv[1:])
    else:
        print("no input, using predefined story")
        story = """
        {"story": "The was a person inside a hut. The hut was in a desert. The home was next to a shop. The shop was behind a cliff. The cliff was near a car.",
        "buildings": ["home"],
        "terrain": ["desert"]}
        """
        dct = json.loads(story)
        user_input = dct['story']

    # remoce all actors except skybox and necessities
    for i in unreal.EditorLevelLibrary.get_all_level_actors():
        if i.get_fname() == 'Floor' or str(i.get_fname())[:6] == 'Static':
            unreal.EditorLevelLibrary.destroy_actor(i)

    # get objects in text story
    objects = objects_in_story(user_input)

    # text to dataframe
    df = text_to_df(user_input)

    # separate terrain and other assets
    terrain = [object for object in objects if object in list(
        terrain_materials.keys())]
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
            if 'Landscape' in i.get_fname():
                i.set_material(0, unreal.load_asset(
                    terrain_materials[terrain_mat]))
    else:
        print("No terrain texture found, not applying textures.")

    grid = [[None for x in range(0, 10)] for x in range(0, 10)]
    
    # dataframe to positioning
    locations = position_dataframe_walk_heuristic(df, assets)

    for loc in locations:
        grid[loc[1]][loc[2]] = loc
    # place pcg volumes on edges
    if terrain_mat:
        for i in range(0, 10):
            for j in range(0, 10):
                if i == 0 or j == 0 or i == 9 or j == 9:
                    grid[i][j] = (terrain_mat + '_pcg_volume', i, j, 0)

    for location in locations:
        print(f"Spawning {loc[0]}")
        try:
            spawn_actor(unreal.Vector(loc[1]*20, loc[2]*20, loc[3]*10), meshes_SM[loc[0]])
        except:
            print(f'Mesh does not exist for {loc[0]}')
