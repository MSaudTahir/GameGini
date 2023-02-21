import unreal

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
    unreal.PlayerStart()

    #remoce all actors except skybox and necessities
    for i in unreal.EditorLevelLibrary.get_all_level_actors():
        if i.get_fname() == 'Floor' or str(i.get_fname())[:6] == 'Static':
            unreal.EditorLevelLibrary.destroy_actor(i)

    #spawn ground with set material
    locations = [0, 0, 0]
    cube = spawn_actor(unreal.Vector(*locations), '/Engine/MapTemplates/SM_Template_Map_Floor.SM_Template_Map_Floor', '/Game/StarterContent/Materials/M_Glass.M_Glass')

if __name__ == '__main__':
    main()