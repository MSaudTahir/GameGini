import unreal

for i in unreal.EditorLevelLibrary.get_all_level_actors():
    if str(i.get_fname()) == 'Floor' or str(i.get_fname())[:6] == 'Static' or str(i.get_name())[:2] == 'BP' or str(i.get_name())[:2] == 'S_' or str(i.get_name())[:2] == 'SK':
        unreal.EditorLevelLibrary.destroy_actor(i)
        print(f"{str(i.get_fname())} deleted")