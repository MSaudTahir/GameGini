import unreal
import time
import os

unreal.EditorLevelLibrary.editor_end_play()
time.sleep(2)
e_subsystem = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
world = unreal.UnrealEditorSubsystem.get_editor_world(e_subsystem)
world_name = world.get_name()
print("Save success.") if unreal.EditorLoadingAndSavingUtils().save_map(world, f'\\Game\\{world_name}') else print("Save failed.")

user_path = os.path.expanduser('~')
dir_path = user_path + "\\Desktop\\SavedMaps"
proj_path = unreal.SystemLibrary.get_project_directory().replace('/', '\\')

if not os.path.exists(dir_path):
   os.makedirs(dir_path)


map_num = len([entry for entry in os.listdir(dir_path) if os.path.isfile(os.path.join(dir_path, entry))])
os.system(f'copy "{proj_path}Content\\{world_name}.umap" "{user_path}\\Desktop\\SavedMaps\\Map{map_num}.umap"')