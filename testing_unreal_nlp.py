import nltk
import unreal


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

# meshes
object_meshes = {
    'snake': '/Game/RuralAustralia/StaticMeshes/Props/Snake_01/SM_Snake_01.SM_Snake_01',
    'desk': '/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Desk_C01_N1.SM_Desk_C01_N1',
    'chair': '/Game/Deko_MatrixDemo/Apartment/Meshes/SM_DeskChair_A01_N1.SM_DeskChair_A01_N1',
}

object_name_synonyms = {
    'snake': ['python', 'cobra'],
    'desk': ['table', 'counter', 'workbench'],
    'chair': ['stool', 'seat'],
}

terrains = {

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


def spawn_actor(location, mesh_location):
    new_cube = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.StaticMeshActor,
        location=location,
    )

    mesh = unreal.load_object(None, mesh_location)

    mesh_component = new_cube.get_editor_property('Static_mesh_component')
    mesh_component.set_static_mesh(mesh)

    return new_cube


def main():
    unreal.PlayerStart()

    new_sequence = create_new_level_sequence(
        '/Game', 'GameGini')

    objects = get_objects_single(input("Enter a story: "))
    for iter in range(len(objects)):
        object = objects[iter]

        if object in list(object_meshes.keys()):
            locations = [0, iter*50, 0]
            cube = spawn_actor(unreal.Vector(*locations), object_meshes[object])
            add_actor_to_sequence(new_sequence, cube)
        else:
            for key in list(object_name_synonyms.keys()):
                if object in object_name_synonyms[key]:
                    locations = [0, iter*50, 0]
                cube = spawn_actor(unreal.Vector(*locations), object_meshes[key])
                add_actor_to_sequence(new_sequence, cube)
                break
            else:
                print(f"Mesh Find Error: Object mesh not available for {object}, or the name is different.")

if __name__ == '__main__':
    main()