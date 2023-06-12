import unreal

for i in unreal.EditorLevelLibrary.get_all_level_actors():
    if str(i.get_fname()) == 'Floor' or str(i.get_fname())[:6] == 'Static' or str(i.get_name())[:2] == 'BP' or str(i.get_name())[:2] == 'S_' or str(i.get_name())[:2] == 'SK' or str(i.get_name())[:5] == 'E_Vol':
        unreal.EditorLevelLibrary.destroy_actor(i)
        print(f"{str(i.get_fname())} deleted")


for actor in unreal.EditorLevelLibrary.get_all_level_actors():
    if str(actor.get_fname())[:4] == 'Dire':
        actor.set_actor_rotation(unreal.Rotator(0, -46, 0), False)
        break
for actor in unreal.EditorLevelLibrary.get_all_level_actors():
    if str(actor.get_fname())[:4] == 'SkyL':
        color = unreal.LinearColor()
        color.set_from_hsv(41.767975, 0.737749, 1.0, a=1.0)
        actor.get_editor_property('light_component').set_editor_property('light_color', color.to_color())