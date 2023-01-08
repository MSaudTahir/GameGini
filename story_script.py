# import random
import nltk
import unreal
import openai
import os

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


def get_objects_single(story: str):
    """
        Get names of objects in an input story.
        Args:
            story: A story as string
        Returns:
            list(): A list of objects in the story
    """
    tagged = tag_story(story)
    obj_POS = ['NN', 'NNP']
    objects = []

    for sentence in tagged:
        for tag in sentence[1]:
            if tag[1] in obj_POS:
                objects.append(tag[0])

    objects_list = list(set(objects))
    return objects_list


ACTOR_COUNT_DIMENSIONS = (
    1,  # Count in X Direction
    1,  # Count in Y Direction
    1,  # Count in Z Direction
)

# sepepration between actors
ACTOR_SEPERATION_DISTANCE = 0

object_name_synonyms = {
    'snake': ['python', 'cobra'],
    'desk': ['table', 'counter', 'workbench'],
    'chair': ['stool', 'seat'],
}

# Sequence time in seconds
SEQUENCE_LENGTH = 0

CHANNELS_TO_KEY = [
    'Location.X',
    'Location.Y',
    'Location.Z',
]


def add_actor_to_sequence(target_sequence, actor):
    # Add the specified cube into the target squence with keys
    frame_rate = target_sequence.get_display_rate()
    frame_rate = frame_rate.numerator / frame_rate.denominator

    actor_location = actor.get_actor_location()
    actor_location = [actor_location.x, actor_location.y, actor_location.z]

    sequence = target_sequence.add_possessable(actor)
    transform_track = sequence.add_track(unreal.MovieScene3DTransformTrack)

    new_section = transform_track.add_section()
    new_section.set_range_seconds(0, SEQUENCE_LENGTH)
    channels = new_section.get_channels()

    for channel in channels:
        if channel.get_name() not in CHANNELS_TO_KEY:
            continue

        # key the ranges as needed
        channel_index = CHANNELS_TO_KEY.index(channel.get_name())

        channel.add_key(
            unreal.FrameNumber(0),
            actor_location[channel_index],
            interpolation=unreal.MovieScenekeyInterpolation.LINEAR
        )

        channel.add_key(
            unreal.FrameNumber(SEQUENCE_LENGTH * frame_rate),
            actor_location[channel_index],
            interpolation=unreal.MovieScenekeyInterpolation.LINEAR
        )


def create_new_level_sequence(new_level_sequence_path, new_level_sequence_name):
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    return asset_tools.create_asset(
        asset_name=new_level_sequence_name,
        package_path=new_level_sequence_path,
        asset_class=unreal.LevelSequence,
        factory=unreal.LevelSequenceFactoryNew()
    )


def spawn_actor(location, mesh_location, material_location=None):
    new_cube = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.StaticMeshActor,
        location=location,
    )

    mesh = unreal.load_object(None, mesh_location)

    mesh_component = new_cube.get_editor_property('Static_mesh_component')
    mesh_component.set_static_mesh(mesh)

    if material_location != None:
        mesh_component.set_material(0, unreal.load_asset(material_location))
        mesh_component.set_relative_scale3d([6,6,1])
    
    return new_cube


def main():

    #TODO: Debugging printfs until next row of #s

    print("python loads, the story input is")
    user_input = ""
    if len(os.sys.argv) > 1:
        print(' '.join(os.sys.argv[1:]))
        user_input = ' '.join(os.sys.argv[1:])
    else:
        print("no input")
    
    ##########

    # subsystem = unreal.LevelEditorSubsystem()

    unreal.PlayerStart()

    world = unreal.UnrealEditorSubsystem().get_game_world()

    unreal.WidgetLayoutLibrary.remove_all_widgets(world)
    # unreal.LevelEditorSubsystem.load_level(subsystem, 'Map')
    # # remove all actors except skybox and necessities
    # for i in unreal.EditorLevelLibrary.get_all_level_actors():
    #     if i.get_fname() == 'Floor' or str(i.get_fname())[:6] == 'Static':
    #         unreal.EditorLevelLibrary.destroy_actor(i)


    # openai.api_key = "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"
    # # print("Enter starting prompt for story, or leave empty for autogeneration.")
    # # user_input = input(">>")
    # user_input = ""
    # if user_input == "":
    #     prompt = """Generate a short linear story for an interactive story video game, with no backstory or time skips. The story must be short, so that it can be made to experience in less than 2 minutes. After the story, list the characters, objects, terrain type, and buildings/places. The output should follow the pattern of the JSON object with keys {"story":"", "nouns":[""], "objects":[""], "terrain":"", "buildings":[""]}. There should be no other output after this text than the JSON object."""
    # else:
    #     prompt = """Generate a short linear story for an interactive story video game, with no backstory or time skips. The story must be short, so that it can be made to experience in less than 2 minutes. After the story, list the characters, objects, terrain type, and buildings/places. The output should follow the pattern of the JSON object with keys {"story":"", "nouns":[""], "objects":[""], "terrain":"", "buildings":[""]}. There should be no other output after this text than the JSON object. The story starts with the prompt: """ + user_input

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

    # objects = get_objects_single("wood texture with seagull and snake and ak47a and lampa and tyre and streetlamp and window and cart and stand")
    # objects = get_objects_single(response.choices[0].text)
   
    # floor = [object for object in objects if object in list(meshes_M.keys()) or object in list(meshes_MI.keys())]
    # print(floor)
    # assets = [object for object in objects if object in list(meshes_SM.keys()) and object not in floor]

    # for obj in objects:
    #     if obj not in assets and obj not in floor:
    #         print(f"Mesh/Material find error: Object {obj} has no asset or floor materials.")

    # locations = [0, 0, 0]
    # if len(floor) > 0:
    #     floor_mat = floor[0]
    #     if floor_mat in list(meshes_M.keys()):
    #         print(f"Spawning {floor_mat} as flr")
    #         spawn_actor(unreal.Vector(*locations), '/Engine/MapTemplates/SM_Template_Map_Floor.SM_Template_Map_Floor', meshes_M[floor_mat][0])
    #     elif floor_mat in list(meshes_MI.keys()):
    #         print(f"Spawning {floor_mat} as flr")
    #         spawn_actor(unreal.Vector(*locations), '/Engine/MapTemplates/SM_Template_Map_Floor.SM_Template_Map_Floor', meshes_MI[floor_mat][0])

    # for iter in range(len(assets)):
    #     object = assets[iter]

    #     locations = [(iter%4)*300 , (iter/4)*300, 10]
    #     print(f"Spawning {object}")
    #     spawn_actor(unreal.Vector(*locations), meshes_SM[object][random.randint(0, len(meshes_SM[object])-1)])

if __name__ == '__main__':
    main()