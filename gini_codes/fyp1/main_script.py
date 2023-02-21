# import random
import nltk
import unreal
import openai
import os
import json
import random
import time
# from mesh_dict import meshes_dict_M, meshes_dict_MI, meshes_dict_SM


def meshes_dict_SM():
    dct = {
        'shrub': ['/Game/BeachScene/Meshes/Foliage/SM_Shrub_01.SM_Shrub_01'],
        'tallweed': ['/Game/BeachScene/Meshes/Foliage/SM_TallWeed_01.SM_TallWeed_01'],
        'weed': ['/Game/BeachScene/Meshes/Foliage/SM_Weed_01.SM_Weed_01'],
        'allenwrench': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_AllenWrench_A01_N1.SM_AllenWrench_A01_N1'],
        'bookspamphlets': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_BooksPamphlets_A01_N1.SM_BooksPamphlets_A01_N1'],
        'cleaingsolution': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_CleaingSolution_A01_N1.SM_CleaingSolution_A01_N1'],
        'computercards': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerCards_A01_N1.SM_ComputerCards_A01_N1'],
        'computerkeyboard': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerKeyboard_A01_N1.SM_ComputerKeyboard_A01_N1'],
        'computermonitor': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerMonitor_A01_N1.SM_ComputerMonitor_A01_N1'],
        'computermousepad': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerMousePad_A01_N1.SM_ComputerMousePad_A01_N1'],
        'computermouse': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerMouse_A01_N1.SM_ComputerMouse_A01_N1'],
        'computerparts': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerParts_A04_N1.SM_ComputerParts_A04_N1'],
        'computerprinter': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerPrinter_A01_N1.SM_ComputerPrinter_A01_N1'],
        'computerspeakers': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerSpeakers_A01_N1.SM_ComputerSpeakers_A01_N1'],
        'computertower': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ComputerTower_A01_N1.SM_ComputerTower_A01_N1'],
        'deskchair': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_DeskChair_A01_N1.SM_DeskChair_A01_N1'],
        'desklamp': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_DeskLamp_A01_N1.SM_DeskLamp_A01_N1'],
        'desk': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Desk_A01_N1.SM_Desk_A01_N1'],
        'food': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Food_Leftover_AO1_N1.SM_Food_Leftover_AO1_N1'],
        'headset': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Headset_A01_N1.SM_Headset_A01_N1'],
        'ironhammer': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_IronHammer_A01_N1.SM_IronHammer_A01_N1'],
        'officetape': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_OfficeTape_A01_N1.SM_OfficeTape_A01_N1'],
        'phone': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Phone_A01_N1.SM_Phone_A01_N1'],
        'plastictoolbox': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_PlasticToolbox_A01_N1.SM_PlasticToolbox_A01_N1'],
        'plastictray': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_PlasticTray_A01_N1.SM_PlasticTray_A01_N1'],
        'pliers': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Pliers_A01_N1.SM_Pliers_A01_N1'],
        'record': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Record_Case_A01_N1.SM_Record_Case_A01_N1'],
        'rubbermallet': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_RubberMallet_A01_N1.SM_RubberMallet_A01_N1'],
        'scissors': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Scissors_A01_N1.SM_Scissors_A01_N1'],
        'screwdriver': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_ScrewDriver_A01_N1.SM_ScrewDriver_A01_N1'],
        'toolbox': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Toolbox_A01_N1.SM_Toolbox_A01_N1'],
        'washer': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Washer_A01_N1.SM_Washer_A01_N1'],
        'wire': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Wire_A01.SM_Wire_A01'],
        'wrench': ['/Game/Deko_MatrixDemo/Apartment/Meshes/SM_Wrench_A01_N1.SM_Wrench_A01_N1'],
        'chamfercube': ['/Game/LevelPrototyping/Meshes/SM_ChamferCube.SM_ChamferCube'],
        'cube': ['/Game/LevelPrototyping/Meshes/SM_Cube.SM_Cube'],
        'cylinder': ['/Game/LevelPrototyping/Meshes/SM_Cylinder.SM_Cylinder'],
        'quartercylinder': ['/Game/LevelPrototyping/Meshes/SM_QuarterCylinder.SM_QuarterCylinder'],
        'ramp': ['/Game/LevelPrototyping/Meshes/SM_Ramp.SM_Ramp'],
        'groundplane': ['/Game/LogCabin/Meshes/SM_Groundplane.SM_Groundplane'],
        'lc': ['/Game/LogCabin/Meshes/Logcabin/SM_LC_Addon_Ceiling.SM_LC_Addon_Ceiling'],
        'logcabin': ['/Game/LogCabin/Meshes/Logcabin/SM_Logcabin_Beams.SM_Logcabin_Beams'],
        'fence': ['/Game/LogCabin/Meshes/LogCabin_Components/SM_Fence_A.SM_Fence_A'],
        'godraycone': ['/Game/LogCabin/Meshes/LogCabin_Components/SM_GodrayCone_02.SM_GodrayCone_02'],
        'mdf': ['/Game/LogCabin/Meshes/LogCabin_Components/SM_MDF_Roof1.SM_MDF_Roof1'],
        'stairs': ['/Game/LogCabin/Meshes/LogCabin_Components/SM_Stairs.SM_Stairs'],
        'apple': ['/Game/LogCabin/Meshes/Props/SM_Apple.SM_Apple'],
        'armchair': ['/Game/LogCabin/Meshes/Props/SM_Armchair.SM_Armchair'],
        'babychair': ['/Game/LogCabin/Meshes/Props/SM_BabyChair.SM_BabyChair'],
        'bagel': ['/Game/LogCabin/Meshes/Props/SM_Bagel.SM_Bagel'],
        'barrel': ['/Game/LogCabin/Meshes/Props/SM_Barrel.SM_Barrel'],
        'basin': ['/Game/LogCabin/Meshes/Props/SM_Basin.SM_Basin'],
        'basket': ['/Game/LogCabin/Meshes/Props/SM_Basket.SM_Basket'],
        'bed': ['/Game/LogCabin/Meshes/Props/SM_Bed.SM_Bed'],
        'bread': ['/Game/LogCabin/Meshes/Props/SM_Bread.SM_Bread'],
        'brickstack': ['/Game/LogCabin/Meshes/Props/SM_BrickStack.SM_BrickStack'],
        'broom': ['/Game/LogCabin/Meshes/Props/SM_Broom.SM_Broom'],
        'chair': ['/Game/LogCabin/Meshes/Props/SM_Chair.SM_Chair'],
        'coffeepot': ['/Game/LogCabin/Meshes/Props/SM_Coffeepot.SM_Coffeepot'],
        'crate': ['/Game/LogCabin/Meshes/Props/SM_Crate.SM_Crate'],
        'curtain': ['/Game/LogCabin/Meshes/Props/SM_Curtain_01.SM_Curtain_01'],
        'cutting': ['/Game/LogCabin/Meshes/Props/SM_Cutting_Board.SM_Cutting_Board'],
        'debris': ['/Game/LogCabin/Meshes/Props/SM_Debris.SM_Debris'],
        'deerhide': ['/Game/LogCabin/Meshes/Props/SM_Deerhide.SM_Deerhide'],
        'dish': ['/Game/LogCabin/Meshes/Props/SM_Dish_Painted.SM_Dish_Painted'],
        'furnace': ['/Game/LogCabin/Meshes/Props/SM_Furnace_Logs.SM_Furnace_Logs'],
        'glove': ['/Game/LogCabin/Meshes/Props/SM_Glove.SM_Glove'],
        'hat': ['/Game/LogCabin/Meshes/Props/SM_Hat.SM_Hat'],
        'jug': ['/Game/LogCabin/Meshes/Props/SM_Jug_01.SM_Jug_01'],
        'kettle': ['/Game/LogCabin/Meshes/Props/SM_Kettle.SM_Kettle'],
        'kitchenrugs': ['/Game/LogCabin/Meshes/Props/SM_KitchenRugs_Hanging_KitchenRugs.SM_KitchenRugs_Hanging_KitchenRugs'],
        'log': ['/Game/LogCabin/Meshes/Props/SM_Log_01.SM_Log_01'],
        'mortar': ['/Game/LogCabin/Meshes/Props/SM_Mortar.SM_Mortar'],
        'mug': ['/Game/LogCabin/Meshes/Props/SM_Mug.SM_Mug'],
        'nail': ['/Game/LogCabin/Meshes/Props/SM_Nail.SM_Nail'],
        'pants': ['/Game/LogCabin/Meshes/Props/SM_Pants_Folded.SM_Pants_Folded'],
        'pan': ['/Game/LogCabin/Meshes/Props/SM_Pan_01.SM_Pan_01'],
        'pillow': ['/Game/LogCabin/Meshes/Props/SM_Pillow_01.SM_Pillow_01'],
        'platestack': ['/Game/LogCabin/Meshes/Props/SM_Platestack_01.SM_Platestack_01'],
        'plate': ['/Game/LogCabin/Meshes/Props/SM_Plate_01.SM_Plate_01'],
        'rock': ['/Game/LogCabin/Meshes/Props/SM_Rock_01.SM_Rock_01'],
        'rug': ['/Game/LogCabin/Meshes/Props/SM_Rug_01.SM_Rug_01'],
        'sack': ['/Game/LogCabin/Meshes/Props/SM_Sack.SM_Sack'],
        'shelf': ['/Game/LogCabin/Meshes/Props/SM_Shelf_01.SM_Shelf_01'],
        'shoe': ['/Game/LogCabin/Meshes/Props/SM_Shoe.SM_Shoe'],
        'stool': ['/Game/LogCabin/Meshes/Props/SM_Stool.SM_Stool'],
        'strainer': ['/Game/LogCabin/Meshes/Props/SM_Strainer.SM_Strainer'],
        'table': ['/Game/LogCabin/Meshes/Props/SM_Table.SM_Table'],
        'tablecloth': ['/Game/LogCabin/Meshes/Props/SM_Tablecloth_01.SM_Tablecloth_01'],
        'tankard': ['/Game/LogCabin/Meshes/Props/SM_Tankard.SM_Tankard'],
        'trough': ['/Game/LogCabin/Meshes/Props/SM_Trough_01.SM_Trough_01'],
        'vase': ['/Game/LogCabin/Meshes/Props/SM_Vase_01.SM_Vase_01'],
        'washboard': ['/Game/LogCabin/Meshes/Props/SM_Washboard.SM_Washboard'],
        'woodlog': ['/Game/LogCabin/Meshes/Props/SM_Woodlog.SM_Woodlog'],
        'cabinet': ['/Game/LogCabin/Meshes/Props/Interactive/Cabinet_01/SM_Cabinet_01_Cabinet_01_Door.SM_Cabinet_01_Cabinet_01_Door'],
        'cupboard': ['/Game/LogCabin/Meshes/Props/Interactive/Cupboard/SM_Cupboard_CB_Door_01.SM_Cupboard_CB_Door_01'],
        'door': ['/Game/LogCabin/Meshes/Props/Interactive/Door/SM_Door_Door.SM_Door_Door'],
        'fire': ['/Game/LogCabin/Meshes/Props/Interactive/Furnace/SM_Fire_Flames.SM_Fire_Flames'],
        'lantern': ['/Game/LogCabin/Meshes/Props/Interactive/Lantern/SM_Lantern_Flames.SM_Lantern_Flames'],
        'ak47a': ['/Game/Megapack/Meshes/Favela/SM_AK47A_01.SM_AK47A_01'],
        'antennasupportpart': ['/Game/Megapack/Meshes/Favela/SM_AntennaSupportPart_01.SM_AntennaSupportPart_01'],
        'antennasupport': ['/Game/Megapack/Meshes/Favela/SM_AntennaSupport_01.SM_AntennaSupport_01'],
        'antenna': ['/Game/Megapack/Meshes/Favela/SM_Antenna_01.SM_Antenna_01'],
        'badpart': ['/Game/Megapack/Meshes/Favela/SM_BadPart_01.SM_BadPart_01'],
        'bad': ['/Game/Megapack/Meshes/Favela/SM_Bad_01.SM_Bad_01'],
        'building': ['/Game/Megapack/Meshes/Favela/SM_building_01.SM_building_01'],
        'carpet': ['/Game/Megapack/Meshes/Favela/SM_Carpet_01.SM_Carpet_01'],
        'christstatue': ['/Game/Megapack/Meshes/Favela/SM_ChristStatue_01.SM_ChristStatue_01'],
        'concretefencing': ['/Game/Megapack/Meshes/Favela/SM_ConcreteFencing_01.SM_ConcreteFencing_01'],
        'concrete': ['/Game/Megapack/Meshes/Favela/SM_Concrete_Beam_01.SM_Concrete_Beam_01'],
        'cookingstovedoor': ['/Game/Megapack/Meshes/Favela/SM_CookingStoveDoor_01.SM_CookingStoveDoor_01'],
        'cookingstove': ['/Game/Megapack/Meshes/Favela/SM_CookingStove_01.SM_CookingStove_01'],
        'electricpole': ['/Game/Megapack/Meshes/Favela/SM_ElectricPole_PartA_03.SM_ElectricPole_PartA_03'],
        'electrosupport': ['/Game/Megapack/Meshes/Favela/SM_ElectroSupport_01.SM_ElectroSupport_01'],
        'fencing': ['/Game/Megapack/Meshes/Favela/SM_Fencing_01.SM_Fencing_01'],
        'footbalgoal': ['/Game/Megapack/Meshes/Favela/SM_FootbalGoal_01.SM_FootbalGoal_01'],
        'gas': ['/Game/Megapack/Meshes/Favela/SM_Gas_Pipe_01.SM_Gas_Pipe_01'],
        'lampa': ['/Game/Megapack/Meshes/Favela/SM_LampA_01.SM_LampA_01'],
        'lampb': ['/Game/Megapack/Meshes/Favela/SM_LampB_01.SM_LampB_01'],
        'mainborder': ['/Game/Megapack/Meshes/Favela/SM_MainBorder_01.SM_MainBorder_01'],
        'mainroad': ['/Game/Megapack/Meshes/Favela/SM_MainRoad_01.SM_MainRoad_01'],
        'mattress': ['/Game/Megapack/Meshes/Favela/SM_Mattress_01.SM_Mattress_01'],
        'metalbucket': ['/Game/Megapack/Meshes/Favela/SM_MetalBucket_01.SM_MetalBucket_01'],
        'metalrail': ['/Game/Megapack/Meshes/Favela/SM_MetalRail_01.SM_MetalRail_01'],
        'metal': ['/Game/Megapack/Meshes/Favela/SM_Metal_Bracket_01.SM_Metal_Bracket_01'],
        'monoraila': ['/Game/Megapack/Meshes/Favela/SM_MonorailA_01.SM_MonorailA_01'],
        'monorailcolumna': ['/Game/Megapack/Meshes/Favela/SM_MonorailColumnA_01.SM_MonorailColumnA_01'],
        'old': ['/Game/Megapack/Meshes/Favela/SM_Old_Stair_01.SM_Old_Stair_01'],
        'pillar': ['/Game/Megapack/Meshes/Favela/SM_Pillar_01.SM_Pillar_01'],
        'plane': ['/Game/Megapack/Meshes/Favela/SM_Plane.SM_Plane'],
        'podium': ['/Game/Megapack/Meshes/Favela/SM_Podium_01.SM_Podium_01'],
        'rad': ['/Game/Megapack/Meshes/Favela/SM_Rad_01.SM_Rad_01'],
        'rain': ['/Game/Megapack/Meshes/Favela/SM_Rain_Pipe_01.SM_Rain_Pipe_01'],
        'refrigerator': ['/Game/Megapack/Meshes/Favela/SM_Refrigerator_01.SM_Refrigerator_01'],
        'scanetarpaulinclear': ['/Game/Megapack/Meshes/Favela/SM_ScaneTarpaulinClear_01.SM_ScaneTarpaulinClear_01'],
        'sewer': ['/Game/Megapack/Meshes/Favela/SM_Sewer_01.SM_Sewer_01'],
        'sidewalk': ['/Game/Megapack/Meshes/Favela/SM_sidewalk_01.SM_sidewalk_01'],
        'slatea': ['/Game/Megapack/Meshes/Favela/SM_SlateA_02.SM_SlateA_02'],
        'slate': ['/Game/Megapack/Meshes/Favela/SM_Slate_01.SM_Slate_01'],
        'soccernet': ['/Game/Megapack/Meshes/Favela/SM_SoccerNet_01.SM_SoccerNet_01'],
        'speakers': ['/Game/Megapack/Meshes/Favela/SM_Speakers_01.SM_Speakers_01'],
        'stair': ['/Game/Megapack/Meshes/Favela/SM_Stair_01.SM_Stair_01'],
        'stand': ['/Game/Megapack/Meshes/Favela/SM_Stand_01.SM_Stand_01'],
        'streetlamp': ['/Game/Megapack/Meshes/Favela/SM_StreetLamp_02.SM_StreetLamp_02'],
        'tileplate': ['/Game/Megapack/Meshes/Favela/SM_TilePlate_01.SM_TilePlate_01'],
        'walldoor': ['/Game/Megapack/Meshes/Favela/SM_WallDoor_01.SM_WallDoor_01'],
        'wall': ['/Game/Megapack/Meshes/Favela/SM_Wall_017.SM_Wall_017'],
        'waterdispenserrag': ['/Game/Megapack/Meshes/Favela/SM_WaterDispenserRag_01.SM_WaterDispenserRag_01'],
        'waterdispenser': ['/Game/Megapack/Meshes/Favela/SM_WaterDispenser_01.SM_WaterDispenser_01'],
        'windows': ['/Game/Megapack/Meshes/Favela/SM_windows_01.SM_windows_01'],
        'window': ['/Game/Megapack/Meshes/Favela/SM_Window_Frame_01.SM_Window_Frame_01'],
        'wooden': ['/Game/Megapack/Meshes/Favela/SM_Wooden_part_01.SM_Wooden_part_01'],
        'yellow': ['/Game/Megapack/Meshes/Favela/SM_Yellow_01.SM_Yellow_01'],
        'brickwallcorner': ['/Game/Megapack/Meshes/Favela/Decals/SM_BrickWallCorner_01.SM_BrickWallCorner_01'],
        'decal': ['/Game/Megapack/Meshes/Favela/Decals/SM_Decal_Corner_01.SM_Decal_Corner_01'],
        'clothes': ['/Game/Megapack/Meshes/Favela/Mannequin/SM_Clothes_01.SM_Clothes_01'],
        'mannequin': ['/Game/Megapack/Meshes/Favela/Mannequin/SM_Mannequin_01.SM_Mannequin_01'],
        'plant': ['/Game/Megapack/Meshes/Favela/Plants/SM_Plant_01.SM_Plant_01'],
        'air': ['/Game/Megapack/Meshes/MiddleEast/SM_Air_Conditioning_01.SM_Air_Conditioning_01'],
        'awning': ['/Game/Megapack/Meshes/MiddleEast/SM_awning_01.SM_awning_01'],
        'balcony': ['/Game/Megapack/Meshes/MiddleEast/SM_balcony_01.SM_balcony_01'],
        'barbed': ['/Game/Megapack/Meshes/MiddleEast/SM_Barbed_wire_01.SM_Barbed_wire_01'],
        'bridge': ['/Game/Megapack/Meshes/MiddleEast/SM_bridge_01.SM_bridge_01'],
        'cardboard': ['/Game/Megapack/Meshes/MiddleEast/SM_Cardboard_box_01.SM_Cardboard_box_01'],
        'cart': ['/Game/Megapack/Meshes/MiddleEast/SM_Cart_01.SM_Cart_01'],
        'channel': ['/Game/Megapack/Meshes/MiddleEast/SM_channel_01.SM_channel_01'],
        'cigarette': ['/Game/Megapack/Meshes/MiddleEast/SM_cigarette_butt_01.SM_cigarette_butt_01'],
        'crumpled': ['/Game/Megapack/Meshes/MiddleEast/SM_crumpled_cup.SM_crumpled_cup'],
        'cup': ['/Game/Megapack/Meshes/MiddleEast/SM_cup.SM_cup'],
        'doorway': ['/Game/Megapack/Meshes/MiddleEast/SM_Doorway_01.SM_Doorway_01'],
        'dryer': ['/Game/Megapack/Meshes/MiddleEast/SM_Dryer_01.SM_Dryer_01'],
        'electrical': ['/Game/Megapack/Meshes/MiddleEast/SM_electrical_contact_01.SM_electrical_contact_01'],
        'electric': ['/Game/Megapack/Meshes/MiddleEast/SM_Electric_Pole_01.SM_Electric_Pole_01'],
        'flagpole': ['/Game/Megapack/Meshes/MiddleEast/SM_flagpole_01.SM_flagpole_01'],
        'garbage': ['/Game/Megapack/Meshes/MiddleEast/SM_Garbage_bag_01.SM_Garbage_bag_01'],
        'glass': ['/Game/Megapack/Meshes/MiddleEast/SM_glass_01.SM_glass_01'],
        'gravel': ['/Game/Megapack/Meshes/MiddleEast/SM_gravel_01.SM_gravel_01'],
        'house': ['/Game/Megapack/Meshes/MiddleEast/SM_House_01.SM_House_01'],
        'market': ['/Game/Megapack/Meshes/MiddleEast/SM_market_table_01.SM_market_table_01'],
        'paper': ['/Game/Megapack/Meshes/MiddleEast/SM_Paper.SM_Paper'],
        'pipe': ['/Game/Megapack/Meshes/MiddleEast/SM_Pipe_01.SM_Pipe_01'],
        'platform': ['/Game/Megapack/Meshes/MiddleEast/SM_Platform_Water_Tank_01.SM_Platform_Water_Tank_01'],
        'road': ['/Game/Megapack/Meshes/MiddleEast/SM_road_02.SM_road_02'],
        'support': ['/Game/Megapack/Meshes/MiddleEast/SM_Support_01.SM_Support_01'],
        'tent': ['/Game/Megapack/Meshes/MiddleEast/SM_Tent_01.SM_Tent_01'],
        'tile': ['/Game/Megapack/Meshes/MiddleEast/SM_Tile_01.SM_Tile_01'],
        'tin': ['/Game/Megapack/Meshes/MiddleEast/SM_tin_of_paint_01.SM_tin_of_paint_01'],
        'water': ['/Game/Megapack/Meshes/MiddleEast/SM_Water_Pipe_01.SM_Water_Pipe_01'],
        'wheel': ['/Game/Megapack/Meshes/MiddleEast/SM_wheel_01.SM_wheel_01'],
        'wires': ['/Game/Megapack/Meshes/MiddleEast/SM_Wires_01.SM_Wires_01'],
        'graffiti': ['/Game/Megapack/Meshes/MiddleEast/Decals/SM_Graffiti_Decal_00.SM_Graffiti_Decal_00'],
        'fieldgrass': ['/Game/Megapack/Meshes/MiddleEast/Grass/SM_FieldGrass_01.SM_FieldGrass_01'],
        'advertisingframe': ['/Game/Megapack/Meshes/Yakohama/SM_AdvertisingFrame_01.SM_AdvertisingFrame_01'],
        'advertisinglight': ['/Game/Megapack/Meshes/Yakohama/SM_AdvertisingLight_01.SM_AdvertisingLight_01'],
        'bench': ['/Game/Megapack/Meshes/Yakohama/SM_Bench_01.SM_Bench_01'],
        'bgbuilding': ['/Game/Megapack/Meshes/Yakohama/SM_BGBuilding_02.SM_BGBuilding_02'],
        'billboarddecal': ['/Game/Megapack/Meshes/Yakohama/SM_BillboardDecal_01.SM_BillboardDecal_01'],
        'billboards': ['/Game/Megapack/Meshes/Yakohama/SM_Billboards_01.SM_Billboards_01'],
        'blindtile': ['/Game/Megapack/Meshes/Yakohama/SM_BlindTile_01.SM_BlindTile_01'],
        'border': ['/Game/Megapack/Meshes/Yakohama/SM_Border_01.SM_Border_01'],
        'bottle': ['/Game/Megapack/Meshes/Yakohama/SM_Bottle_01.SM_Bottle_01'],
        'bridgesidewalk': ['/Game/Megapack/Meshes/Yakohama/SM_BridgeSidewalk_01.SM_BridgeSidewalk_01'],
        'bridgewall': ['/Game/Megapack/Meshes/Yakohama/SM_bridgeWall_01.SM_bridgeWall_01'],
        'buildingfloortipe': ['/Game/Megapack/Meshes/Yakohama/SM_BuildingFloorTipe_01.SM_BuildingFloorTipe_01'],
        'buildingpart': ['/Game/Megapack/Meshes/Yakohama/SM_BuildingPart_02.SM_BuildingPart_02'],
        'canopy': ['/Game/Megapack/Meshes/Yakohama/SM_Canopy_01.SM_Canopy_01'],
        'citylight': ['/Game/Megapack/Meshes/Yakohama/SM_Citylight_02.SM_Citylight_02'],
        'concreteblock': ['/Game/Megapack/Meshes/Yakohama/SM_ConcreteBlock_02.SM_ConcreteBlock_02'],
        'concretecornice': ['/Game/Megapack/Meshes/Yakohama/SM_ConcreteCornice_01.SM_ConcreteCornice_01'],
        'concretecurb': ['/Game/Megapack/Meshes/Yakohama/SM_ConcreteCurb_01.SM_ConcreteCurb_01'],
        'cycroom': ['/Game/Megapack/Meshes/Yakohama/SM_CycRoom_01.SM_CycRoom_01'],
        'doorpart': ['/Game/Megapack/Meshes/Yakohama/SM_DoorPart_04.SM_DoorPart_04'],
        'electricbox': ['/Game/Megapack/Meshes/Yakohama/SM_ElectricBox_01.SM_ElectricBox_01'],
        'entrance': ['/Game/Megapack/Meshes/Yakohama/SM_Entrance_01.SM_Entrance_01'],
        'escalatorbase': ['/Game/Megapack/Meshes/Yakohama/SM_EscalatorBase_01.SM_EscalatorBase_01'],
        'escalator': ['/Game/Megapack/Meshes/Yakohama/SM_Escalator_01.SM_Escalator_01'],
        'floor': ['/Game/Megapack/Meshes/Yakohama/SM_Floor_01.SM_Floor_01'],
        'flowerbed': ['/Game/Megapack/Meshes/Yakohama/SM_Flowerbed_01.SM_Flowerbed_01'],
        'flowerpots': ['/Game/Megapack/Meshes/Yakohama/SM_FlowerPots_01.SM_FlowerPots_01'],
        'glassdoor': ['/Game/Megapack/Meshes/Yakohama/SM_GlassDoor_02.SM_GlassDoor_02'],
        'handrail': ['/Game/Megapack/Meshes/Yakohama/SM_Handrail_01.SM_Handrail_01'],
        'jalousie': ['/Game/Megapack/Meshes/Yakohama/SM_Jalousie_01.SM_Jalousie_01'],
        'metalcan': ['/Game/Megapack/Meshes/Yakohama/SM_MetalCan_01.SM_MetalCan_01'],
        'metalfance': ['/Game/Megapack/Meshes/Yakohama/SM_MetalFance_03.SM_MetalFance_03'],
        'metalshelves': ['/Game/Megapack/Meshes/Yakohama/SM_MetalShelves_02.SM_MetalShelves_02'],
        'plants': ['/Game/Megapack/Meshes/Yakohama/SM_Plants_01.SM_Plants_01'],
        'plasticbox': ['/Game/Megapack/Meshes/Yakohama/SM_PlasticBox_01.SM_PlasticBox_01'],
        'polyethylene': ['/Game/Megapack/Meshes/Yakohama/SM_Polyethylene_01.SM_Polyethylene_01'],
        'props': ['/Game/Megapack/Meshes/Yakohama/SM_Props_01.SM_Props_01'],
        'pylon': ['/Game/Megapack/Meshes/Yakohama/SM_Pylon_01.SM_Pylon_01'],
        'railways': ['/Game/Megapack/Meshes/Yakohama/SM_Railways_01.SM_Railways_01'],
        'roadcone': ['/Game/Megapack/Meshes/Yakohama/SM_RoadCone_01.SM_RoadCone_01'],
        'signboardem': ['/Game/Megapack/Meshes/Yakohama/SM_SignboardEM_02.SM_SignboardEM_02'],
        'signboard': ['/Game/Megapack/Meshes/Yakohama/SM_Signboard_01.SM_Signboard_01'],
        'signtext': ['/Game/Megapack/Meshes/Yakohama/SM_SignText_01.SM_SignText_01'],
        'sign': ['/Game/Megapack/Meshes/Yakohama/SM_Sign_03.SM_Sign_03'],
        'steps': ['/Game/Megapack/Meshes/Yakohama/SM_Steps_01.SM_Steps_01'],
        'streetdoorframe': ['/Game/Megapack/Meshes/Yakohama/SM_StreetDoorFrame_01.SM_StreetDoorFrame_01'],
        'streetdoorpart': ['/Game/Megapack/Meshes/Yakohama/SM_StreetDoorPart_01.SM_StreetDoorPart_01'],
        'supportforpipe': ['/Game/Megapack/Meshes/Yakohama/SM_SupportForPipe_01.SM_SupportForPipe_01'],
        'supportoverpassspline': ['/Game/Megapack/Meshes/Yakohama/SM_SupportOverpassSpline_01.SM_SupportOverpassSpline_01'],
        'supportoverpass': ['/Game/Megapack/Meshes/Yakohama/SM_SupportOverpass_01.SM_SupportOverpass_01'],
        'tessplane': ['/Game/Megapack/Meshes/Yakohama/SM_TessPlane_01.SM_TessPlane_01'],
        'ticketmachine': ['/Game/Megapack/Meshes/Yakohama/SM_TicketMachine_01.SM_TicketMachine_01'],
        'trainstationglass': ['/Game/Megapack/Meshes/Yakohama/SM_TrainStationGlass_01.SM_TrainStationGlass_01'],
        'train': ['/Game/Megapack/Meshes/Yakohama/SM_Train_Lamp_01.SM_Train_Lamp_01'],
        'trashbox': ['/Game/Megapack/Meshes/Yakohama/SM_TrashBox_02.SM_TrashBox_02'],
        'vendingmachine': ['/Game/Megapack/Meshes/Yakohama/SM_VendingMachine_04.SM_VendingMachine_04'],
        'ventilationtube': ['/Game/Megapack/Meshes/Yakohama/SM_VentilationTube_01.SM_VentilationTube_01'],
        'windowframe': ['/Game/Megapack/Meshes/Yakohama/SM_WindowFrame_01.SM_WindowFrame_01'],
        'windowsill': ['/Game/Megapack/Meshes/Yakohama/SM_WindowSill_01.SM_WindowSill_01'],
        'bgbuildingplane': ['/Game/Megapack/Meshes/Yakohama/BGPlaneBuildings/SM_BGBuildingPlane_01.SM_BGBuildingPlane_01'],
        'buildingwindowsplaneemi': ['/Game/Megapack/Meshes/Yakohama/BGPlaneBuildings/SM_BuildingWindowsPlaneEMI_01.SM_BuildingWindowsPlaneEMI_01'],
        'fl1': ['/Game/Megapack/Meshes/Yakohama/Plants/SM_FL1.SM_FL1'],
        'fl2': ['/Game/Megapack/Meshes/Yakohama/Plants/SM_FL2.SM_FL2'],
        'fl3': ['/Game/Megapack/Meshes/Yakohama/Plants/SM_FL3.SM_FL3'],
        'grass': ['/Game/PhotoR_Backgrounds/Textures/SM_grass_c_d.SM_grass_c_d'],
        'ground': ['/Game/PhotoR_Backgrounds/Textures/SM_ground_gravel_a_d.SM_ground_gravel_a_d'],
        'sand': ['/Game/PhotoR_Backgrounds/Textures/SM_sand_pebbles_a_d.SM_sand_pebbles_a_d'],
        'snow': ['/Game/PhotoR_Backgrounds/Textures/SM_snow_a_d.SM_snow_a_d'],
        'soil': ['/Game/PhotoR_Backgrounds/Textures/SM_soil_desert_a_d.SM_soil_desert_a_d'],
        'simplefogsheet': ['/Game/ProceduralBuildingGenerator/Effects/FogSheet/Mesh/SM_SimpleFogSheet.SM_SimpleFogSheet'],
        'chimneysmoke': ['/Game/ProceduralBuildingGenerator/Effects/Smoke/Meshes/SM_ChimneySmoke.SM_ChimneySmoke'],
        'leaf': ['/Game/ProceduralBuildingGenerator/Effects/Trash/Meshes/SM_leaf.SM_leaf'],
        'skysphere': ['/Game/ProceduralBuildingGenerator/Materials/Sky/SM_SkySphere_Cloudy.SM_SkySphere_Cloudy'],
        'slums': ['/Game/ProceduralBuildingGenerator/Meshes/Derived/SM_Slums_Grating_01a_2.SM_Slums_Grating_01a_2'],
        'aspen': ['/Game/ProceduralBuildingGenerator/Meshes/Foliage/SM_Aspen_Tree_01.SM_Aspen_Tree_01'],
        'seagull': ['/Game/ProceduralBuildingGenerator/Meshes/Props/SM_Seagull.SM_Seagull'],
        'streetlight': ['/Game/ProceduralBuildingGenerator/Meshes/Slum/SM_Streetlight.SM_Streetlight'],
        's': ['/Game/ProceduralBuildingGenerator/Meshes/Slum/SM_S_Searchlight_01.SM_S_Searchlight_01'],
        'splash': ['/Game/ProceduralBuildingGenerator/Meshes/Water/SM_Splash.SM_Splash'],
        'arrows': ['/Game/ProceduralNaturePack/EPIC_StarterContent/Blueprints/Assets/SM_Arrows.SM_Arrows'],
        'birds': ['/Game/RuralAustralia/Effects/Birds/Meshes/SM_Birds_01.SM_Birds_01'],
        'twig': ['/Game/RuralAustralia/Effects/FallingLeaves/Meshes/SM_Twig_01.SM_Twig_01'],
        'horizon': ['/Game/RuralAustralia/Landscape/Horizon_01/SM_Horizon_01.SM_Horizon_01'],
        'scatter': ['/Game/RuralAustralia/Scatter/SM_Scatter_01_A.SM_Scatter_01_A'],
        'delineator': ['/Game/RuralAustralia/StaticMeshes/Props/Delineator_01/SM_Delineator_01.SM_Delineator_01'],
        'kangaroosign': ['/Game/RuralAustralia/StaticMeshes/Props/KangarooSign_01/SM_KangarooSign_01.SM_KangarooSign_01'],
        'reflector': ['/Game/RuralAustralia/StaticMeshes/Props/Reflector_01/SM_Reflector_01.SM_Reflector_01'],
        'snake': ['/Game/RuralAustralia/StaticMeshes/Props/Snake_01/SM_Snake_01.SM_Snake_01'],
        'cliff': ['/Game/RuralAustralia/StaticMeshes/Rocks/Cliff_L_01/SM_Cliff_L_01_A.SM_Cliff_L_01_A'],
        'ridge': ['/Game/RuralAustralia/StaticMeshes/Rocks/Ridge_Dirt_01/SM_Ridge_Dirt_01_A.SM_Ridge_Dirt_01_A'],
        'grasstree': ['/Game/RuralAustralia/StaticMeshes/Vegetation/GrassTree_01/SM_GrassTree_01.SM_GrassTree_01'],
        'roots': ['/Game/RuralAustralia/StaticMeshes/Vegetation/Roots_01/SM_Roots_01.SM_Roots_01'],
        'tree': ['/Game/RuralAustralia/StaticMeshes/Vegetation/Tree_L_01/SM_Tree_L_01.SM_Tree_L_01'],
        'scifi': ['/Game/SpaceshipInterior/Meshes/SM_Scifi_Bag.SM_Scifi_Bag'],
        'assetplatform': ['/Game/StarterContent/Architecture/SM_AssetPlatform.SM_AssetPlatform'],
        'bush': ['/Game/StarterContent/Props/SM_Bush.SM_Bush'],
        'cornerframe': ['/Game/StarterContent/Props/SM_CornerFrame.SM_CornerFrame'],
        'couch': ['/Game/StarterContent/Props/SM_Couch.SM_Couch'],
        'doorframe': ['/Game/StarterContent/Props/SM_DoorFrame.SM_DoorFrame'],
        'glasswindow': ['/Game/StarterContent/Props/SM_GlassWindow.SM_GlassWindow'],
        'lamp': ['/Game/StarterContent/Props/SM_Lamp_Ceiling.SM_Lamp_Ceiling'],
        'matpreviewmesh': ['/Game/StarterContent/Props/SM_MatPreviewMesh_02.SM_MatPreviewMesh_02'],
        'pillarframe': ['/Game/StarterContent/Props/SM_PillarFrame.SM_PillarFrame'],
        'pillarframe300': ['/Game/StarterContent/Props/SM_PillarFrame300.SM_PillarFrame300'],
        'statue': ['/Game/StarterContent/Props/SM_Statue.SM_Statue'],
        'tableround': ['/Game/StarterContent/Props/SM_TableRound.SM_TableRound'],
        'apple01': ['/Game/Windmills/Meshes/SM_Apple01.SM_Apple01'],
        'barnbackbeams': ['/Game/Windmills/Meshes/SM_BarnBackBeams.SM_BarnBackBeams'],
        'barnbackboards': ['/Game/Windmills/Meshes/SM_BarnBackBoards.SM_BarnBackBoards'],
        'barnbackroof': ['/Game/Windmills/Meshes/SM_BarnBackRoof.SM_BarnBackRoof'],
        'barnbackroofsupport': ['/Game/Windmills/Meshes/SM_BarnBackRoofSupport.SM_BarnBackRoofSupport'],
        'barnbackwindowdoor': ['/Game/Windmills/Meshes/SM_BarnBackWindowDoor.SM_BarnBackWindowDoor'],
        'barnbackwindowframes': ['/Game/Windmills/Meshes/SM_BarnBackWindowFrames.SM_BarnBackWindowFrames'],
        'barnbase01': ['/Game/Windmills/Meshes/SM_BarnBase01.SM_BarnBase01'],
        'barnroofsupport': ['/Game/Windmills/Meshes/SM_BarnRoofSupport.SM_BarnRoofSupport'],
        'barnsidebeams': ['/Game/Windmills/Meshes/SM_BarnSideBeams.SM_BarnSideBeams'],
        'barnsideroof': ['/Game/Windmills/Meshes/SM_BarnSideRoof.SM_BarnSideRoof'],
        'barn': ['/Game/Windmills/Meshes/SM_Barn_TopBoards.SM_Barn_TopBoards'],
        'basketpicnic': ['/Game/Windmills/Meshes/SM_BasketPicnic.SM_BasketPicnic'],
        'board4m': ['/Game/Windmills/Meshes/SM_Board4m_01.SM_Board4m_01'],
        'boards4m': ['/Game/Windmills/Meshes/SM_Boards4m_01.SM_Boards4m_01'],
        'boardwalk': ['/Game/Windmills/Meshes/SM_Boardwalk.SM_Boardwalk'],
        'doorbig': ['/Game/Windmills/Meshes/SM_DoorBig_Left.SM_DoorBig_Left'],
        'doorboltparta': ['/Game/Windmills/Meshes/SM_DoorBoltPartA.SM_DoorBoltPartA'],
        'doorboltpartb': ['/Game/Windmills/Meshes/SM_DoorBoltPartB.SM_DoorBoltPartB'],
        'doorboltpartc': ['/Game/Windmills/Meshes/SM_DoorBoltPartC.SM_DoorBoltPartC'],
        'doorsmall': ['/Game/Windmills/Meshes/SM_DoorSmall_DoorFrame.SM_DoorSmall_DoorFrame'],
        'fenceboarda': ['/Game/Windmills/Meshes/SM_FenceBoardA.SM_FenceBoardA'],
        'fenceboardb': ['/Game/Windmills/Meshes/SM_FenceBoardB.SM_FenceBoardB'],
        'fenceboardc': ['/Game/Windmills/Meshes/SM_FenceBoardC.SM_FenceBoardC'],
        'fencepost01': ['/Game/Windmills/Meshes/SM_FencePost01.SM_FencePost01'],
        'fencepost02': ['/Game/Windmills/Meshes/SM_FencePost02.SM_FencePost02'],
        'fenceprefab01': ['/Game/Windmills/Meshes/SM_FencePrefab01.SM_FencePrefab01'],
        'gardenbench': ['/Game/Windmills/Meshes/SM_GardenBench.SM_GardenBench'],
        'gardentable': ['/Game/Windmills/Meshes/SM_GardenTable.SM_GardenTable'],
        'haybale01': ['/Game/Windmills/Meshes/SM_HayBale01.SM_HayBale01'],
        'haybale02': ['/Game/Windmills/Meshes/SM_HayBale02.SM_HayBale02'],
        'haystack': ['/Game/Windmills/Meshes/SM_Haystack_01.SM_Haystack_01'],
        'latern': ['/Game/Windmills/Meshes/SM_Latern.SM_Latern'],
        'latern02': ['/Game/Windmills/Meshes/SM_Latern02.SM_Latern02'],
        'overviewplatform': ['/Game/Windmills/Meshes/SM_OverviewPlatform.SM_OverviewPlatform'],
        'pitchfork': ['/Game/Windmills/Meshes/SM_Pitchfork.SM_Pitchfork'],
        'potato': ['/Game/Windmills/Meshes/SM_Potato.SM_Potato'],
        'rock01': ['/Game/Windmills/Meshes/SM_Rock01.SM_Rock01'],
        'roofplatesprefab01': ['/Game/Windmills/Meshes/SM_RoofPlatesPrefab01.SM_RoofPlatesPrefab01'],
        'roofplatesprefab02': ['/Game/Windmills/Meshes/SM_RoofPlatesPrefab02.SM_RoofPlatesPrefab02'],
        'roofplatesprefab03': ['/Game/Windmills/Meshes/SM_RoofPlatesPrefab03.SM_RoofPlatesPrefab03'],
        'roof': ['/Game/Windmills/Meshes/SM_Roof_Top_Tiles.SM_Roof_Top_Tiles'],
        'rye': ['/Game/Windmills/Meshes/SM_Rye.SM_Rye'],
        'topboards': ['/Game/Windmills/Meshes/SM_TopBoards_Broken.SM_TopBoards_Broken'],
        'waterplane40m': ['/Game/Windmills/Meshes/SM_WaterPlane40m.SM_WaterPlane40m'],
        'windmillbasebackwall': ['/Game/Windmills/Meshes/SM_WindmillBaseBackWall.SM_WindmillBaseBackWall'],
        'windmillbasefloor': ['/Game/Windmills/Meshes/SM_WindmillBaseFloor.SM_WindmillBaseFloor'],
        'windmillbasefrontwall': ['/Game/Windmills/Meshes/SM_WindmillBaseFrontWall.SM_WindmillBaseFrontWall'],
        'windmillbasesidewall': ['/Game/Windmills/Meshes/SM_WindmillBaseSideWall.SM_WindmillBaseSideWall'],
        'windmillbeamhorizontal': ['/Game/Windmills/Meshes/SM_WindmillBeamHorizontal.SM_WindmillBeamHorizontal'],
        'windmillbeamverticall': ['/Game/Windmills/Meshes/SM_WindmillBeamVerticall.SM_WindmillBeamVerticall'],
        'windmilldoor': ['/Game/Windmills/Meshes/SM_WindmillDoor.SM_WindmillDoor'],
        'windmillfan': ['/Game/Windmills/Meshes/SM_WindmillFan.SM_WindmillFan'],
        'windmillroofandbeams': ['/Game/Windmills/Meshes/SM_WindmillRoofAndBeams.SM_WindmillRoofAndBeams'],
        'windmillstairs': ['/Game/Windmills/Meshes/SM_WindmillStairs.SM_WindmillStairs'],
        'cranerig': ['/Game/oked/Windows/Engine/Content/EditorMeshes/Camera/SM_CraneRig_Arm.SM_CraneRig_Arm'],
        'railrig': ['/Game/oked/Windows/Engine/Content/EditorMeshes/Camera/SM_RailRig_Mount.SM_RailRig_Mount'],
        'sequencer': ['/Game/oked/Windows/Engine/Content/VREditor/TransformGizmo/SM_Sequencer_Node.SM_Sequencer_Node'],
    }
    return dct


def meshes_dict_MI():
    dct = {
        'basicblackblocker1': ['/Game/BeachScene/Materials/Environment/MI_BasicBlackBlocker1.MI_BasicBlackBlocker1'],
        'manny': ['/Game/Characters/Mannequins/Materials/Instances/Manny/MI_Manny_01.MI_Manny_01'],
        'quinn': ['/Game/Characters/Mannequins/Materials/Instances/Quinn/MI_Quinn_01.MI_Quinn_01'],
        'computercards': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_ComputerCards_A01.MI_ComputerCards_A01'],
        'computerkeyboard': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_ComputerKeyboard_A01.MI_ComputerKeyboard_A01'],
        'computermonitor': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_ComputerMonitor_A01.MI_ComputerMonitor_A01'],
        'computermouse': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_ComputerMouse_A01.MI_ComputerMouse_A01'],
        'computerparts': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_ComputerParts_A04.MI_ComputerParts_A04'],
        'computerprinter': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_ComputerPrinter_A01.MI_ComputerPrinter_A01'],
        'computerspeakers': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_ComputerSpeakers_A01.MI_ComputerSpeakers_A01'],
        'computertower': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_ComputerTower_A01.MI_ComputerTower_A01'],
        'cordsnwires': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_CordsNWires_A01.MI_CordsNWires_A01'],
        'deskchair': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_DeskChair_A01.MI_DeskChair_A01'],
        'desklamp': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_DeskLamp_A01.MI_DeskLamp_A01'],
        'desk': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Desk_A01.MI_Desk_A01'],
        'disksandfloppys': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_DisksAndFloppys_A01.MI_DisksAndFloppys_A01'],
        'food': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Food_Leftover_A01.MI_Food_Leftover_A01'],
        'headset': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Headset_A01.MI_Headset_A01'],
        'magazines': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Magazines_Only_A01.MI_Magazines_Only_A01'],
        'newspaper': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Newspaper_WobblyMag_OpenMagTight_A01.MI_Newspaper_WobblyMag_OpenMagTight_A01'],
        'phone': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Phone_A01.MI_Phone_A01'],
        'post': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Post_It_A5_Books_A01.MI_Post_It_A5_Books_A01'],
        'thin': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Thin_Magazines_CodingBooks_A01.MI_Thin_Magazines_CodingBooks_A01'],
        'toolbox': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Toolbox_A01.MI_Toolbox_A01'],
        'unit': ['/Game/Deko_MatrixDemo/Apartment/Materials/MI_Unit_A01.MI_Unit_A01'],
        'glass': ['/Game/Deko_MatrixDemo/Shared/Material/Instances/MI_Glass_01.MI_Glass_01'],
        'prototypegrid': ['/Game/LevelPrototyping/Materials/MI_PrototypeGrid_Gray.MI_PrototypeGrid_Gray'],
        'solid': ['/Game/LevelPrototyping/Materials/MI_Solid_Blue.MI_Solid_Blue'],
        'snowyground': ['/Game/LogCabin/Materials/Instances/MI_SnowyGround.MI_SnowyGround'],
        'candleflam': ['/Game/LogCabin/Materials/Instances/FX/MI_CandleFlam.MI_CandleFlam'],
        'd': ['/Game/LogCabin/Materials/Instances/FX/MI_D_MudDirt.MI_D_MudDirt'],
        'fire': ['/Game/LogCabin/Materials/Instances/FX/MI_Fire_Flames.MI_Fire_Flames'],
        'godray': ['/Game/LogCabin/Materials/Instances/FX/MI_Godray_Main.MI_Godray_Main'],
        'door': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/MI_Door.MI_Door'],
        'floor': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/MI_Floor.MI_Floor'],
        'logs': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/MI_Logs.MI_Logs'],
        'mud': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/MI_Mud.MI_Mud'],
        'planks': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/MI_Planks_01.MI_Planks_01'],
        'roofsingles': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/MI_RoofSingles.MI_RoofSingles'],
        'stonewall': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/MI_StoneWall.MI_StoneWall'],
        'window': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/MI_Window.MI_Window'],
        'dry': ['/Game/LogCabin/Materials/Instances/LogCabinComponents/Dry_Version/MI_DRY_Logs.MI_DRY_Logs'],
        'apple': ['/Game/LogCabin/Materials/Instances/Props/MI_Apple.MI_Apple'],
        'armchair': ['/Game/LogCabin/Materials/Instances/Props/MI_Armchair.MI_Armchair'],
        'babychair': ['/Game/LogCabin/Materials/Instances/Props/MI_BabyChair.MI_BabyChair'],
        'bagel': ['/Game/LogCabin/Materials/Instances/Props/MI_Bagel.MI_Bagel'],
        'barrel': ['/Game/LogCabin/Materials/Instances/Props/MI_Barrel.MI_Barrel'],
        'basin': ['/Game/LogCabin/Materials/Instances/Props/MI_Basin.MI_Basin'],
        'basket': ['/Game/LogCabin/Materials/Instances/Props/MI_Basket.MI_Basket'],
        'bed': ['/Game/LogCabin/Materials/Instances/Props/MI_Bed.MI_Bed'],
        'bread': ['/Game/LogCabin/Materials/Instances/Props/MI_Bread.MI_Bread'],
        'brickstack': ['/Game/LogCabin/Materials/Instances/Props/MI_Brickstack.MI_Brickstack'],
        'broom': ['/Game/LogCabin/Materials/Instances/Props/MI_Broom.MI_Broom'],
        'crate': ['/Game/LogCabin/Materials/Instances/Props/MI_Crate.MI_Crate'],
        'cupboard': ['/Game/LogCabin/Materials/Instances/Props/MI_Cupboard.MI_Cupboard'],
        'curtains': ['/Game/LogCabin/Materials/Instances/Props/MI_Curtains.MI_Curtains'],
        'deerhide': ['/Game/LogCabin/Materials/Instances/Props/MI_Deerhide.MI_Deerhide'],
        'dish': ['/Game/LogCabin/Materials/Instances/Props/MI_Dish_Painted.MI_Dish_Painted'],
        'furnace': ['/Game/LogCabin/Materials/Instances/Props/MI_Furnace.MI_Furnace'],
        'glove': ['/Game/LogCabin/Materials/Instances/Props/MI_Glove.MI_Glove'],
        'hat': ['/Game/LogCabin/Materials/Instances/Props/MI_Hat.MI_Hat'],
        'jugs': ['/Game/LogCabin/Materials/Instances/Props/MI_Jugs.MI_Jugs'],
        'kettle': ['/Game/LogCabin/Materials/Instances/Props/MI_Kettle.MI_Kettle'],
        'kitchenrugs': ['/Game/LogCabin/Materials/Instances/Props/MI_KitchenRugs.MI_KitchenRugs'],
        'lantern': ['/Game/LogCabin/Materials/Instances/Props/MI_Lantern.MI_Lantern'],
        'log': ['/Game/LogCabin/Materials/Instances/Props/MI_Log_01_Burned.MI_Log_01_Burned'],
        'mortar': ['/Game/LogCabin/Materials/Instances/Props/MI_Mortar.MI_Mortar'],
        'mugs': ['/Game/LogCabin/Materials/Instances/Props/MI_Mugs.MI_Mugs'],
        'pans': ['/Game/LogCabin/Materials/Instances/Props/MI_Pans.MI_Pans'],
        'pants': ['/Game/LogCabin/Materials/Instances/Props/MI_Pants_Folded.MI_Pants_Folded'],
        'pillow': ['/Game/LogCabin/Materials/Instances/Props/MI_Pillow_01.MI_Pillow_01'],
        'plates': ['/Game/LogCabin/Materials/Instances/Props/MI_Plates.MI_Plates'],
        'rock': ['/Game/LogCabin/Materials/Instances/Props/MI_Rock_01.MI_Rock_01'],
        'rug': ['/Game/LogCabin/Materials/Instances/Props/MI_Rug_01.MI_Rug_01'],
        'sack': ['/Game/LogCabin/Materials/Instances/Props/MI_Sack_02.MI_Sack_02'],
        'shelf': ['/Game/LogCabin/Materials/Instances/Props/MI_Shelf_02.MI_Shelf_02'],
        'shelves': ['/Game/LogCabin/Materials/Instances/Props/MI_Shelves_01.MI_Shelves_01'],
        'shoe': ['/Game/LogCabin/Materials/Instances/Props/MI_Shoe.MI_Shoe'],
        'stool': ['/Game/LogCabin/Materials/Instances/Props/MI_Stool.MI_Stool'],
        'tablecloth': ['/Game/LogCabin/Materials/Instances/Props/MI_Tablecloth_01.MI_Tablecloth_01'],
        'tableset': ['/Game/LogCabin/Materials/Instances/Props/MI_TableSet.MI_TableSet'],
        'table': ['/Game/LogCabin/Materials/Instances/Props/MI_Table_02.MI_Table_02'],
        'vase': ['/Game/LogCabin/Materials/Instances/Props/MI_Vase_01.MI_Vase_01'],
        'washboard': ['/Game/LogCabin/Materials/Instances/Props/MI_Washboard.MI_Washboard'],
        'woodlog': ['/Game/LogCabin/Materials/Instances/Props/MI_Woodlog.MI_Woodlog'],
        'sn': ['/Game/LogCabin/Materials/Instances/SnowCovered/MI_SN_Barrel.MI_SN_Barrel'],
        'strobo': ['/Game/Megapack/Blueprints/Favela/MI_Strobo_01.MI_Strobo_01'],
        'ak47': ['/Game/Megapack/Material/Favela/MI_AK47_01.MI_AK47_01'],
        'antenna': ['/Game/Megapack/Material/Favela/MI_Antenna_01.MI_Antenna_01'],
        'bad': ['/Game/Megapack/Material/Favela/MI_Bad_01.MI_Bad_01'],
        'base': ['/Game/Megapack/Material/Favela/MI_Base_01.MI_Base_01'],
        'bituminous': ['/Game/Megapack/Material/Favela/MI_Bituminous_Roof_01.MI_Bituminous_Roof_01'],
        'bricks': ['/Game/Megapack/Material/Favela/MI_Bricks_01.MI_Bricks_01'],
        'carpet': ['/Game/Megapack/Material/Favela/MI_Carpet_01.MI_Carpet_01'],
        'clothes': ['/Game/Megapack/Material/Favela/MI_Clothes_0.MI_Clothes_0'],
        'concretefencing': ['/Game/Megapack/Material/Favela/MI_ConcreteFencing_01.MI_ConcreteFencing_01'],
        'concrete': ['/Game/Megapack/Material/Favela/MI_Concrete_01.MI_Concrete_01'],
        'electricpole': ['/Game/Megapack/Material/Favela/MI_ElectricPole_01.MI_ElectricPole_01'],
        'emissiv': ['/Game/Megapack/Material/Favela/MI_Emissiv_02.MI_Emissiv_02'],
        'fencing': ['/Game/Megapack/Material/Favela/MI_Fencing_02.MI_Fencing_02'],
        'footbolgoal': ['/Game/Megapack/Material/Favela/MI_FootbolGoal_0.MI_FootbolGoal_0'],
        'intprops': ['/Game/Megapack/Material/Favela/MI_IntProps_01.MI_IntProps_01'],
        'mainborderblack': ['/Game/Megapack/Material/Favela/MI_MainBorderBlack_01.MI_MainBorderBlack_01'],
        'mainborderbright': ['/Game/Megapack/Material/Favela/MI_MainBorderBright_01.MI_MainBorderBright_01'],
        'mainroad': ['/Game/Megapack/Material/Favela/MI_MainRoad_01.MI_MainRoad_01'],
        'main': ['/Game/Megapack/Material/Favela/MI_Main_01.MI_Main_01'],
        'mattress': ['/Game/Megapack/Material/Favela/MI_Mattress_01.MI_Mattress_01'],
        'metalbucket': ['/Game/Megapack/Material/Favela/MI_MetalBucket_01.MI_MetalBucket_01'],
        'metalgate': ['/Game/Megapack/Material/Favela/MI_MetalGate_01.MI_MetalGate_01'],
        'metal': ['/Game/Megapack/Material/Favela/MI_Metal_Window_Frame_Green.MI_Metal_Window_Frame_Green'],
        'monorail': ['/Game/Megapack/Material/Favela/MI_Monorail_01.MI_Monorail_01'],
        'old': ['/Game/Megapack/Material/Favela/MI_Old_Stair_01.MI_Old_Stair_01'],
        'pipe': ['/Game/Megapack/Material/Favela/MI_Pipe_01.MI_Pipe_01'],
        'podium': ['/Game/Megapack/Material/Favela/MI_Podium_01.MI_Podium_01'],
        'road': ['/Game/Megapack/Material/Favela/MI_Road_02.MI_Road_02'],
        'scanetarpaulinclear': ['/Game/Megapack/Material/Favela/MI_ScaneTarpaulinClear_03.MI_ScaneTarpaulinClear_03'],
        'sceneprops': ['/Game/Megapack/Material/Favela/MI_SceneProps_01.MI_SceneProps_01'],
        'scenetarpaulinclear': ['/Game/Megapack/Material/Favela/MI_SceneTarpaulinClear_01.MI_SceneTarpaulinClear_01'],
        'scenetarpaulin': ['/Game/Megapack/Material/Favela/MI_SceneTarpaulin_02.MI_SceneTarpaulin_02'],
        'sidewalk': ['/Game/Megapack/Material/Favela/MI_sidewalk_01.MI_sidewalk_01'],
        'slate': ['/Game/Megapack/Material/Favela/MI_Slate_01.MI_Slate_01'],
        'speakers': ['/Game/Megapack/Material/Favela/MI_Speakers_01.MI_Speakers_01'],
        'stair': ['/Game/Megapack/Material/Favela/MI_Stair_01.MI_Stair_01'],
        'stand': ['/Game/Megapack/Material/Favela/MI_Stand_01.MI_Stand_01'],
        'stopsupport': ['/Game/Megapack/Material/Favela/MI_StopSupport_01.MI_StopSupport_01'],
        'streetlampa': ['/Game/Megapack/Material/Favela/MI_StreetLampA_03.MI_StreetLampA_03'],
        'streetlamp': ['/Game/Megapack/Material/Favela/MI_StreetLamp_03.MI_StreetLamp_03'],
        'tileold': ['/Game/Megapack/Material/Favela/MI_TileOld_01.MI_TileOld_01'],
        't': ['/Game/Megapack/Material/Favela/MI_T_WindowGlass_01.MI_T_WindowGlass_01'],
        'ue4man': ['/Game/Megapack/Material/Favela/MI_UE4Man_Body.MI_UE4Man_Body'],
        'wall': ['/Game/Megapack/Material/Favela/MI_Wall_02.MI_Wall_02'],
        'waterdispenser': ['/Game/Megapack/Material/Favela/MI_WaterDispenser.MI_WaterDispenser'],
        'waterdispensertwosided': ['/Game/Megapack/Material/Favela/MI_WaterDispenserTwoSided.MI_WaterDispenserTwoSided'],
        'windows': ['/Game/Megapack/Material/Favela/MI_Windows_02.MI_Windows_02'],
        'wooden': ['/Game/Megapack/Material/Favela/MI_wooden_part_01.MI_wooden_part_01'],
        'bflag': ['/Game/Megapack/Material/Favela/Decals/MI_BFlag_01.MI_BFlag_01'],
        'dbruno': ['/Game/Megapack/Material/Favela/Decals/MI_DBruno.MI_DBruno'],
        'decala': ['/Game/Megapack/Material/Favela/Decals/MI_DecalA_06.MI_DecalA_06'],
        'decalroaddirt': ['/Game/Megapack/Material/Favela/Decals/MI_DecalRoadDirt_02.MI_DecalRoadDirt_02'],
        'decal': ['/Game/Megapack/Material/Favela/Decals/MI_Decal_02.MI_Decal_02'],
        'fgrobots': ['/Game/Megapack/Material/Favela/Decals/MI_FGRobots_01.MI_FGRobots_01'],
        'graffiti': ['/Game/Megapack/Material/Favela/Decals/MI_Graffiti_01.MI_Graffiti_01'],
        'paintline': ['/Game/Megapack/Material/Favela/Decals/MI_PaintLine_03.MI_PaintLine_03'],
        'robotsd': ['/Game/Megapack/Material/Favela/Decals/MI_RobotsD.MI_RobotsD'],
        'robotsd1': ['/Game/Megapack/Material/Favela/Decals/MI_RobotsD1.MI_RobotsD1'],
        'sc': ['/Game/Megapack/Material/Favela/Decals/MI_SC_01.MI_SC_01'],
        'wcup2028': ['/Game/Megapack/Material/Favela/Decals/MI_WCup2028.MI_WCup2028'],
        'oldwall': ['/Game/Megapack/Material/Favela/OldWalls/MI_OldWall_01.MI_OldWall_01'],
        'plant': ['/Game/Megapack/Material/Favela/Plants/MI_Plant_02.MI_Plant_02'],
        'air': ['/Game/Megapack/Material/MiddleEast/MI_Air_Conditioner_01.MI_Air_Conditioner_01'],
        'awning': ['/Game/Megapack/Material/MiddleEast/MI_awning_cloth_01.MI_awning_cloth_01'],
        'balcony': ['/Game/Megapack/Material/MiddleEast/MI_balcony_02.MI_balcony_02'],
        'bland': ['/Game/Megapack/Material/MiddleEast/MI_bland_floor_03.MI_bland_floor_03'],
        'bridge': ['/Game/Megapack/Material/MiddleEast/MI_bridge_01.MI_bridge_01'],
        'cardboard': ['/Game/Megapack/Material/MiddleEast/MI_Cardboard_box_01.MI_Cardboard_box_01'],
        'cart': ['/Game/Megapack/Material/MiddleEast/MI_Cart_01.MI_Cart_01'],
        'channel': ['/Game/Megapack/Material/MiddleEast/MI_channel_dirt_01.MI_channel_dirt_01'],
        'dabris': ['/Game/Megapack/Material/MiddleEast/MI_dabris_02.MI_dabris_02'],
        'dirty': ['/Game/Megapack/Material/MiddleEast/MI_dirty_road_01.MI_dirty_road_01'],
        'dirt': ['/Game/Megapack/Material/MiddleEast/MI_Dirt_01.MI_Dirt_01'],
        'electric': ['/Game/Megapack/Material/MiddleEast/MI_Electric_Pole_01.MI_Electric_Pole_01'],
        'fieldgrass': ['/Game/Megapack/Material/MiddleEast/MI_FieldGrass_Inst_01.MI_FieldGrass_Inst_01'],
        'flagpole': ['/Game/Megapack/Material/MiddleEast/MI_flagpole_01.MI_flagpole_01'],
        'flag': ['/Game/Megapack/Material/MiddleEast/MI_flag_01.MI_flag_01'],
        'garbage': ['/Game/Megapack/Material/MiddleEast/MI_Garbage_bag_01.MI_Garbage_bag_01'],
        'gravel': ['/Game/Megapack/Material/MiddleEast/MI_gravel_01.MI_gravel_01'],
        'int': ['/Game/Megapack/Material/MiddleEast/MI_int_wall_06.MI_int_wall_06'],
        'market': ['/Game/Megapack/Material/MiddleEast/MI_market_table_01.MI_market_table_01'],
        'paving': ['/Game/Megapack/Material/MiddleEast/MI_paving_slab_01.MI_paving_slab_01'],
        'platform': ['/Game/Megapack/Material/MiddleEast/MI_Platform_Water_Tank_01.MI_Platform_Water_Tank_01'],
        'roof': ['/Game/Megapack/Material/MiddleEast/MI_Roof_01.MI_Roof_01'],
        'stairs': ['/Game/Megapack/Material/MiddleEast/MI_stairs_01.MI_stairs_01'],
        'tent': ['/Game/Megapack/Material/MiddleEast/MI_Tent_01.MI_Tent_01'],
        'tile': ['/Game/Megapack/Material/MiddleEast/MI_tile_bland_01.MI_tile_bland_01'],
        'water': ['/Game/Megapack/Material/MiddleEast/MI_Water_Tank_01.MI_Water_Tank_01'],
        'wheel': ['/Game/Megapack/Material/MiddleEast/MI_wheel_01.MI_wheel_01'],
        'wood': ['/Game/Megapack/Material/MiddleEast/MI_wood_01.MI_wood_01'],
        'advertisingframe': ['/Game/Megapack/Material/Yakohama/MI_AdvertisingFrame_01.MI_AdvertisingFrame_01'],
        'asphalt': ['/Game/Megapack/Material/Yakohama/MI_Asphalt.MI_Asphalt'],
        'asphaltcontrast': ['/Game/Megapack/Material/Yakohama/MI_AsphaltContrast_01.MI_AsphaltContrast_01'],
        'bench01': ['/Game/Megapack/Material/Yakohama/MI_Bench01.MI_Bench01'],
        'bgbuildingdecal': ['/Game/Megapack/Material/Yakohama/MI_BGBuildingDecal_03.MI_BGBuildingDecal_03'],
        'bgbuildingwall': ['/Game/Megapack/Material/Yakohama/MI_BGBuildingWall_01.MI_BGBuildingWall_01'],
        'bgbuildingwindows': ['/Game/Megapack/Material/Yakohama/MI_BGBuildingWindows_01.MI_BGBuildingWindows_01'],
        'billboards': ['/Game/Megapack/Material/Yakohama/MI_Billboards_01.MI_Billboards_01'],
        'blindtile': ['/Game/Megapack/Material/Yakohama/MI_BlindTile_01.MI_BlindTile_01'],
        'border': ['/Game/Megapack/Material/Yakohama/MI_Border_01.MI_Border_01'],
        'bottle01': ['/Game/Megapack/Material/Yakohama/MI_Bottle01.MI_Bottle01'],
        'bottle02': ['/Game/Megapack/Material/Yakohama/MI_Bottle02.MI_Bottle02'],
        'bottle03': ['/Game/Megapack/Material/Yakohama/MI_Bottle03.MI_Bottle03'],
        'bridgewall': ['/Game/Megapack/Material/Yakohama/MI_BridgeWall_01.MI_BridgeWall_01'],
        'buildingpart': ['/Game/Megapack/Material/Yakohama/MI_BuildingPart_Column_01.MI_BuildingPart_Column_01'],
        'canopy': ['/Game/Megapack/Material/Yakohama/MI_Canopy_01.MI_Canopy_01'],
        'citylight': ['/Game/Megapack/Material/Yakohama/MI_Citylight_01.MI_Citylight_01'],
        'entrance': ['/Game/Megapack/Material/Yakohama/MI_Entrance_01.MI_Entrance_01'],
        'escalator': ['/Game/Megapack/Material/Yakohama/MI_Escalator_01.MI_Escalator_01'],
        'floorparquet': ['/Game/Megapack/Material/Yakohama/MI_FloorParquet_01.MI_FloorParquet_01'],
        'flowerbed': ['/Game/Megapack/Material/Yakohama/MI_Flowerbed_01.MI_Flowerbed_01'],
        'flowerpots': ['/Game/Megapack/Material/Yakohama/MI_FlowerPots_01.MI_FlowerPots_01'],
        'jalousie': ['/Game/Megapack/Material/Yakohama/MI_Jalousie_02.MI_Jalousie_02'],
        'metalfance': ['/Game/Megapack/Material/Yakohama/MI_MetalFance_03.MI_MetalFance_03'],
        'metalgrid': ['/Game/Megapack/Material/Yakohama/MI_MetalGrid_02.MI_MetalGrid_02'],
        'metashelves01': ['/Game/Megapack/Material/Yakohama/MI_MetaShelves01.MI_MetaShelves01'],
        'pipes': ['/Game/Megapack/Material/Yakohama/MI_Pipes_01.MI_Pipes_01'],
        'plasticbox': ['/Game/Megapack/Material/Yakohama/MI_PlasticBox_id1_01.MI_PlasticBox_id1_01'],
        'polyethylene': ['/Game/Megapack/Material/Yakohama/MI_Polyethylene_01.MI_Polyethylene_01'],
        'props': ['/Game/Megapack/Material/Yakohama/MI_Props_01.MI_Props_01'],
        'railways': ['/Game/Megapack/Material/Yakohama/MI_Railways_01.MI_Railways_01'],
        'roadcone': ['/Game/Megapack/Material/Yakohama/MI_RoadCone_01.MI_RoadCone_01'],
        'signboard': ['/Game/Megapack/Material/Yakohama/MI_Signboard_03.MI_Signboard_03'],
        'signtext': ['/Game/Megapack/Material/Yakohama/MI_SignText_01.MI_SignText_01'],
        'sign': ['/Game/Megapack/Material/Yakohama/MI_Sign_03.MI_Sign_03'],
        'steps': ['/Game/Megapack/Material/Yakohama/MI_Steps_01.MI_Steps_01'],
        'streetdoorpart': ['/Game/Megapack/Material/Yakohama/MI_StreetDoorPart_01.MI_StreetDoorPart_01'],
        'streetsign': ['/Game/Megapack/Material/Yakohama/MI_StreetSign_02.MI_StreetSign_02'],
        'stuccopainted': ['/Game/Megapack/Material/Yakohama/MI_StuccoPainted_02.MI_StuccoPainted_02'],
        'stucco': ['/Game/Megapack/Material/Yakohama/MI_Stucco_01.MI_Stucco_01'],
        'supportoverpass': ['/Game/Megapack/Material/Yakohama/MI_SupportOverpass_01.MI_SupportOverpass_01'],
        'ticketmachine': ['/Game/Megapack/Material/Yakohama/MI_TicketMachine_01.MI_TicketMachine_01'],
        'tilesetup': ['/Game/Megapack/Material/Yakohama/MI_TileSetup_07_Inst.MI_TileSetup_07_Inst'],
        'tilesidewalk': ['/Game/Megapack/Material/Yakohama/MI_TileSidewalk_01.MI_TileSidewalk_01'],
        'tilestone': ['/Game/Megapack/Material/Yakohama/MI_TileStone_01.MI_TileStone_01'],
        'train': ['/Game/Megapack/Material/Yakohama/MI_Train_ID1.MI_Train_ID1'],
        'trashbo': ['/Game/Megapack/Material/Yakohama/MI_TrashBo_01.MI_TrashBo_01'],
        'vendingmachine': ['/Game/Megapack/Material/Yakohama/MI_VendingMachine_01.MI_VendingMachine_01'],
        'ventilationtube': ['/Game/Megapack/Material/Yakohama/MI_VentilationTube_01.MI_VentilationTube_01'],
        'wheelbase': ['/Game/Megapack/Material/Yakohama/MI_Wheelbase_01.MI_Wheelbase_01'],
        'windowframe': ['/Game/Megapack/Material/Yakohama/MI_WindowFrame_02.MI_WindowFrame_02'],
        'windowsframe': ['/Game/Megapack/Material/Yakohama/MI_WindowsFrame_03.MI_WindowsFrame_03'],
        'decaldirt': ['/Game/Megapack/Material/Yakohama/Decals/MI_DecalDirt_03.MI_DecalDirt_03'],
        'decalsidewalks': ['/Game/Megapack/Material/Yakohama/Decals/MI_DecalSidewalks_10.MI_DecalSidewalks_10'],
        'decalstopline': ['/Game/Megapack/Material/Yakohama/Decals/MI_DecalStopLine_02.MI_DecalStopLine_02'],
        'flare': ['/Game/ProceduralBuildingGenerator/Effects/Engine/Materials/MI_Flare_Blue.MI_Flare_Blue'],
        'fogsheet': ['/Game/ProceduralBuildingGenerator/Effects/FogSheet/Material/MI_FogSheet_Cheap.MI_FogSheet_Cheap'],
        'splashbase': ['/Game/ProceduralBuildingGenerator/Effects/Materials/Water/MI_SplashBase.MI_SplashBase'],
        'waterdrop': ['/Game/ProceduralBuildingGenerator/Effects/Materials/Water/MI_WaterDrop_SubUV.MI_WaterDrop_SubUV'],
        'landscape': ['/Game/ProceduralBuildingGenerator/Landscape/Materials/MI_Landscape.MI_Landscape'],
        'signs': ['/Game/ProceduralBuildingGenerator/Materials/Building/MI_Signs_Diffuse_Orange.MI_Signs_Diffuse_Orange'],
        'slums': ['/Game/ProceduralBuildingGenerator/Materials/Building/MI_Slums_2.MI_Slums_2'],
        'wires': ['/Game/ProceduralBuildingGenerator/Materials/Building/MI_Wires_01.MI_Wires_01'],
        'seagull': ['/Game/ProceduralBuildingGenerator/Materials/Effects/MI_Seagull_00.MI_Seagull_00'],
        'spark': ['/Game/ProceduralBuildingGenerator/Materials/Effects/MI_Spark_Bits.MI_Spark_Bits'],
        'aspen': ['/Game/ProceduralBuildingGenerator/Materials/Foliage/MI_Aspen_Tree_Lit_Blowing.MI_Aspen_Tree_Lit_Blowing'],
        'ground': ['/Game/RuralAustralia/Landscape/Non-LandscapeMaterials/MI_Ground_Dirt_01.MI_Ground_Dirt_01'],
        'scatter': ['/Game/RuralAustralia/Scatter/MI_Scatter_01.MI_Scatter_01'],
        'fence': ['/Game/RuralAustralia/StaticMeshes/Props/Fence_01/MI_Fence_01.MI_Fence_01'],
        'cliff': ['/Game/RuralAustralia/StaticMeshes/Rocks/Cliff_L_01/MI_Cliff_L_01.MI_Cliff_L_01'],
        'ridge': ['/Game/RuralAustralia/StaticMeshes/Rocks/Ridge_Dirt_01/MI_Ridge_Dirt_01.MI_Ridge_Dirt_01'],
        'grasstree': ['/Game/RuralAustralia/StaticMeshes/Vegetation/GrassTree_01/MI_GrassTree_01.MI_GrassTree_01'],
        'roots': ['/Game/RuralAustralia/StaticMeshes/Vegetation/Roots_01/MI_Roots_01.MI_Roots_01'],
        'tree': ['/Game/RuralAustralia/StaticMeshes/Vegetation/Tree_L_01/MI_Tree_L_01_Base.MI_Tree_L_01_Base'],
        'scifi': ['/Game/SpaceshipInterior/Materials/MI_Scifi_Bag_01.MI_Scifi_Bag_01'],
        'apple01': ['/Game/Windmills/Materials/MI_Apple01.MI_Apple01'],
        'barn': ['/Game/Windmills/Materials/MI_Barn_HeavyBeam01.MI_Barn_HeavyBeam01'],
        'boards4m': ['/Game/Windmills/Materials/MI_Boards4m.MI_Boards4m'],
        'doorbig': ['/Game/Windmills/Materials/MI_DoorBig.MI_DoorBig'],
        'doorbolt': ['/Game/Windmills/Materials/MI_DoorBolt.MI_DoorBolt'],
        'doorsmall': ['/Game/Windmills/Materials/MI_DoorSmall.MI_DoorSmall'],
        'fence01': ['/Game/Windmills/Materials/MI_Fence01.MI_Fence01'],
        'haybale': ['/Game/Windmills/Materials/MI_HayBale.MI_HayBale'],
        'haystack': ['/Game/Windmills/Materials/MI_HayStack.MI_HayStack'],
        'latern': ['/Game/Windmills/Materials/MI_Latern.MI_Latern'],
        'masterlandscape': ['/Game/Windmills/Materials/MI_MasterLandscape_Tessellation.MI_MasterLandscape_Tessellation'],
        'pitchfork': ['/Game/Windmills/Materials/MI_Pitchfork.MI_Pitchfork'],
        'potato': ['/Game/Windmills/Materials/MI_Potato.MI_Potato'],
        'potatoleaves': ['/Game/Windmills/Materials/MI_PotatoLeaves.MI_PotatoLeaves'],
        'potatostick': ['/Game/Windmills/Materials/MI_PotatoStick.MI_PotatoStick'],
        'roofplates': ['/Game/Windmills/Materials/MI_RoofPlates.MI_RoofPlates'],
        'rooftiles': ['/Game/Windmills/Materials/MI_RoofTiles.MI_RoofTiles'],
        'rye': ['/Game/Windmills/Materials/MI_Rye.MI_Rye'],
        'ryestatic': ['/Game/Windmills/Materials/MI_RyeStatic.MI_RyeStatic'],
        'strawtransparent': ['/Game/Windmills/Materials/MI_StrawTransparent.MI_StrawTransparent'],
        'windmillbackstairs': ['/Game/Windmills/Materials/MI_WindmillBackStairs.MI_WindmillBackStairs'],
        'windmillbaseboards': ['/Game/Windmills/Materials/MI_WindmillBaseBoards.MI_WindmillBaseBoards'],
        'windmillfan': ['/Game/Windmills/Materials/MI_WindmillFan.MI_WindmillFan'],
        'windmillroofandbeams': ['/Game/Windmills/Materials/MI_WindmillRoofAndBeams.MI_WindmillRoofAndBeams'],
        'woodtileable01': ['/Game/Windmills/Materials/MI_WoodTileable01.MI_WoodTileable01'],
        'cinemat': ['/Game/oked/Windows/Engine/Content/EditorMaterials/Camera/MI_CineMat_Rig.MI_CineMat_Rig'],
    }
    return dct


def meshes_dict_M():
    dct = {
        'grass': ['/Game/BeachScene/Materials/Foliage/M_Grass_01.M_Grass_01'],
        'shrub': ['/Game/BeachScene/Materials/Foliage/M_Shrub_01.M_Shrub_01'],
        'tallweed': ['/Game/BeachScene/Materials/Foliage/M_TallWeed.M_TallWeed'],
        'weed': ['/Game/BeachScene/Materials/Foliage/M_Weed.M_Weed'],
        'mannequin': ['/Game/Characters/Mannequins/Materials/M_Mannequin.M_Mannequin'],
        'mannequinue4': ['/Game/Characters/Mannequin_UE4/Materials/M_MannequinUE4_Body.M_MannequinUE4_Body'],
        'matlayer': ['/Game/Deko_MatrixDemo/Shared/Material/MaterialLayer/M_MatLayer_Prop_Master_01.M_MatLayer_Prop_Master_01'],
        'prototypegrid': ['/Game/LevelPrototyping/Materials/M_PrototypeGrid.M_PrototypeGrid'],
        'solid': ['/Game/LevelPrototyping/Materials/M_Solid.M_Solid'],
        'animated': ['/Game/LogCabin/Materials/Masters/M_Animated_Cloth.M_Animated_Cloth'],
        'decals': ['/Game/LogCabin/Materials/Masters/M_Decals.M_Decals'],
        'dualsided': ['/Game/LogCabin/Materials/Masters/M_Dualsided_Animated_Cloth.M_Dualsided_Animated_Cloth'],
        'godrays': ['/Game/LogCabin/Materials/Masters/M_Godrays.M_Godrays'],
        'masked': ['/Game/LogCabin/Materials/Masters/M_Masked.M_Masked'],
        'opaque': ['/Game/LogCabin/Materials/Masters/M_Opaque.M_Opaque'],
        'snowcovers': ['/Game/LogCabin/Materials/Masters/M_SnowCovers.M_SnowCovers'],
        'spritesheetanimation': ['/Game/LogCabin/Materials/Masters/M_SpriteSheetAnimation.M_SpriteSheetAnimation'],
        'subsurface': ['/Game/LogCabin/Materials/Masters/M_SubSurface.M_SubSurface'],
        'tessellation': ['/Game/LogCabin/Materials/Masters/M_Tessellation.M_Tessellation'],
        'translucent': ['/Game/LogCabin/Materials/Masters/M_Translucent.M_Translucent'],
        'dust': ['/Game/LogCabin/Materials/Masters/Particles/M_Dust.M_Dust'],
        'dustpuff': ['/Game/LogCabin/Materials/Masters/Particles/M_DustPuff.M_DustPuff'],
        'heatwave': ['/Game/LogCabin/Materials/Masters/Particles/M_Heatwave.M_Heatwave'],
        'smoke': ['/Game/LogCabin/Materials/Masters/Particles/M_Smoke.M_Smoke'],
        'snowing': ['/Game/LogCabin/Materials/Masters/Particles/M_Snowing.M_Snowing'],
        'concrete': ['/Game/Megapack/Landscape/M_Concrete_Grime.M_Concrete_Grime'],
        'bricks': ['/Game/Megapack/Material/Favela/M_Bricks_01.M_Bricks_01'],
        'cycroom': ['/Game/Megapack/Material/Favela/M_CycRoom_01.M_CycRoom_01'],
        'door': ['/Game/Megapack/Material/Favela/M_Door_02.M_Door_02'],
        'emissiv': ['/Game/Megapack/Material/Favela/M_Emissiv_01.M_Emissiv_01'],
        'greymat': ['/Game/Megapack/Material/Favela/M_GreyMat_01.M_GreyMat_01'],
        'grid': ['/Game/Megapack/Material/Favela/M_Grid_01.M_Grid_01'],
        'lamp': ['/Game/Megapack/Material/Favela/M_Lamp_01.M_Lamp_01'],
        'plate': ['/Game/Megapack/Material/Favela/M_Plate_03.M_Plate_03'],
        'road': ['/Game/Megapack/Material/Favela/M_Road_01.M_Road_01'],
        'streetlamp': ['/Game/Megapack/Material/Favela/M_StreetLamp_02.M_StreetLamp_02'],
        'ue4man': ['/Game/Megapack/Material/Favela/M_UE4Man_Body.M_UE4Man_Body'],
        'bflag': ['/Game/Megapack/Material/Favela/Decals/M_BFlag_01.M_BFlag_01'],
        'corner': ['/Game/Megapack/Material/Favela/Decals/M_Corner_decal_01.M_Corner_decal_01'],
        'decal': ['/Game/Megapack/Material/Favela/Decals/M_Decal_01.M_Decal_01'],
        'paintline': ['/Game/Megapack/Material/Favela/Decals/M_PaintLine_01.M_PaintLine_01'],
        'roaddecal': ['/Game/Megapack/Material/Favela/Decals/M_RoadDecal_01.M_RoadDecal_01'],
        'clay': ['/Game/Megapack/Material/Favela/Ground/M_Clay_01.M_Clay_01'],
        'landscape': ['/Game/Megapack/Material/Favela/Ground/M_Landscape.M_Landscape'],
        'plant': ['/Game/Megapack/Material/Favela/Plants/M_Plant_01.M_Plant_01'],
        'barbed': ['/Game/Megapack/Material/MiddleEast/M_Barbed_wire_01.M_Barbed_wire_01'],
        'black': ['/Game/Megapack/Material/MiddleEast/M_black_rubber.M_black_rubber'],
        'fieldgrass': ['/Game/Megapack/Material/MiddleEast/M_FieldGrass_01.M_FieldGrass_01'],
        'flag': ['/Game/Megapack/Material/MiddleEast/M_flag_Anim_01.M_flag_Anim_01'],
        'garbage': ['/Game/Megapack/Material/MiddleEast/M_Garbage_bag_colors_03.M_Garbage_bag_colors_03'],
        'glass': ['/Game/Megapack/Material/MiddleEast/M_Glass.M_Glass'],
        'glass2': ['/Game/Megapack/Material/MiddleEast/M_Glass2.M_Glass2'],
        'graffiti': ['/Game/Megapack/Material/MiddleEast/M_graffiti_01.M_graffiti_01'],
        'market': ['/Game/Megapack/Material/MiddleEast/M_market_table_02.M_market_table_02'],
        'paving': ['/Game/Megapack/Material/MiddleEast/M_paving_slab_bland_01.M_paving_slab_bland_01'],
        'tent': ['/Game/Megapack/Material/MiddleEast/M_Tent_01.M_Tent_01'],
        'wall': ['/Game/Megapack/Material/MiddleEast/M_wall_01.M_wall_01'],
        'water': ['/Game/Megapack/Material/MiddleEast/M_Water_Pipe_01.M_Water_Pipe_01'],
        'asphalt': ['/Game/Megapack/Material/Yakohama/M_Asphalt.M_Asphalt'],
        'asphaltcontrast': ['/Game/Megapack/Material/Yakohama/M_AsphaltContrast_01.M_AsphaltContrast_01'],
        'asphaltrain': ['/Game/Megapack/Material/Yakohama/M_AsphaltRain.M_AsphaltRain'],
        'asphaltwet': ['/Game/Megapack/Material/Yakohama/M_AsphaltWet.M_AsphaltWet'],
        'bgplanebuildings': ['/Game/Megapack/Material/Yakohama/M_BGPlaneBuildings_01.M_BGPlaneBuildings_01'],
        'entrance': ['/Game/Megapack/Material/Yakohama/M_Entrance_transp.M_Entrance_transp'],
        'glass1': ['/Game/Megapack/Material/Yakohama/M_Glass1.M_Glass1'],
        'jalousie': ['/Game/Megapack/Material/Yakohama/M_Jalousie_01.M_Jalousie_01'],
        'plantmain': ['/Game/Megapack/Material/Yakohama/M_PlantMain_01.M_PlantMain_01'],
        'plasticboxpainte': ['/Game/Megapack/Material/Yakohama/M_PlasticBoxPainte.M_PlasticBoxPainte'],
        'plasticboxpaintetransp01': ['/Game/Megapack/Material/Yakohama/M_PlasticBoxPainteTransp01.M_PlasticBoxPainteTransp01'],
        'signboard': ['/Game/Megapack/Material/Yakohama/M_Signboard_01.M_Signboard_01'],
        'tilesetup': ['/Game/Megapack/Material/Yakohama/M_TileSetup_07.M_TileSetup_07'],
        'tile': ['/Game/Megapack/Material/Yakohama/M_Tile_01.M_Tile_01'],
        'whitebox': ['/Game/Megapack/Material/Yakohama/M_WhiteBox.M_WhiteBox'],
        'windowglass': ['/Game/Megapack/Material/Yakohama/M_WindowGlass_01.M_WindowGlass_01'],
        'bgbuildingdecal': ['/Game/Megapack/Material/Yakohama/Decals/M_BGBuildingDecal_01.M_BGBuildingDecal_01'],
        'decalstopline': ['/Game/Megapack/Material/Yakohama/Decals/M_DecalStopLine_01.M_DecalStopLine_01'],
        'leakage': ['/Game/Megapack/Material/Yakohama/Decals/M_Leakage_01.M_Leakage_01'],
        'roaddirt': ['/Game/Megapack/Material/Yakohama/Decals/M_RoadDirt_01.M_RoadDirt_01'],
        'flare': ['/Game/ProceduralBuildingGenerator/Effects/Engine/Materials/M_Flare_Master.M_Flare_Master'],
        'lensflare': ['/Game/ProceduralBuildingGenerator/Effects/Engine/Materials/M_Lensflare_01.M_Lensflare_01'],
        'fogsheet': ['/Game/ProceduralBuildingGenerator/Effects/FogSheet/Material/M_Fogsheet_cheap.M_Fogsheet_cheap'],
        'leaves': ['/Game/ProceduralBuildingGenerator/Effects/Leaves/Materials/M_Leaves.M_Leaves'],
        'snow': ['/Game/ProceduralBuildingGenerator/Effects/Materials/Snow/M_Snow_Blowing_Lit.M_Snow_Blowing_Lit'],
        'meshemitwater': ['/Game/ProceduralBuildingGenerator/Effects/Materials/Water/M_MeshEmitWater_MASTER.M_MeshEmitWater_MASTER'],
        'particlewater': ['/Game/ProceduralBuildingGenerator/Effects/Materials/Water/M_ParticleWater_MASTER.M_ParticleWater_MASTER'],
        'waterdrop': ['/Game/ProceduralBuildingGenerator/Effects/Materials/Water/M_WaterDrop_SubUV.M_WaterDrop_SubUV'],
        'chimney': ['/Game/ProceduralBuildingGenerator/Effects/Smoke/Materials/M_chimney.M_chimney'],
        'softsmoke': ['/Game/ProceduralBuildingGenerator/Effects/Smoke/Materials/M_SoftSmoke.M_SoftSmoke'],
        'paper': ['/Game/ProceduralBuildingGenerator/Effects/Trash/Materials/M_paper.M_paper'],
        'splashfoam': ['/Game/ProceduralBuildingGenerator/Effects/Water/Materials/M_SplashFoam.M_SplashFoam'],
        'emissive': ['/Game/ProceduralBuildingGenerator/Materials/Building/M_Emissive.M_Emissive'],
        'signs': ['/Game/ProceduralBuildingGenerator/Materials/Building/M_Signs.M_Signs'],
        'slums': ['/Game/ProceduralBuildingGenerator/Materials/Building/M_Slums.M_Slums'],
        'trashcan': ['/Game/ProceduralBuildingGenerator/Materials/Building/M_Trashcan.M_Trashcan'],
        't': ['/Game/ProceduralBuildingGenerator/Materials/Building/M_T_COG_PaintMask_D_Mat.M_T_COG_PaintMask_D_Mat'],
        'wires': ['/Game/ProceduralBuildingGenerator/Materials/Building/M_Wires.M_Wires'],
        'seagull': ['/Game/ProceduralBuildingGenerator/Materials/Effects/M_seagull_00_Mat.M_seagull_00_Mat'],
        'searchlight': ['/Game/ProceduralBuildingGenerator/Materials/Effects/M_Searchlight_Base.M_Searchlight_Base'],
        'single': ['/Game/ProceduralBuildingGenerator/Materials/Effects/M_Single_Master.M_Single_Master'],
        'spark': ['/Game/ProceduralBuildingGenerator/Materials/Effects/M_Spark_Core_Master.M_Spark_Core_Master'],
        'aspen': ['/Game/ProceduralBuildingGenerator/Materials/Foliage/M_Aspen_Tree_Bark.M_Aspen_Tree_Bark'],
        'wires02': ['/Game/ProceduralBuildingGenerator/Materials/Props/M_Wires02.M_Wires02'],
        'skyclouds': ['/Game/ProceduralBuildingGenerator/Materials/Sky/M_SkyClouds.M_SkyClouds'],
        'smallsplash': ['/Game/ProceduralBuildingGenerator/Materials/Water/M_SmallSplash_1.M_SmallSplash_1'],
        'wavesplash': ['/Game/ProceduralBuildingGenerator/Materials/Water/M_WaveSplash_01.M_WaveSplash_01'],
        'lightstage': ['/Game/ProceduralNaturePack/EPIC_StarterContent/Blueprints/Assets/M_LightStage_Arrows.M_LightStage_Arrows'],
        'birds': ['/Game/RuralAustralia/Effects/Birds/Meshes/M_Birds_01.M_Birds_01'],
        'horizon': ['/Game/RuralAustralia/Landscape/Horizon_01/M_Horizon_01.M_Horizon_01'],
        'ground': ['/Game/RuralAustralia/Presets/M_Ground_01.M_Ground_01'],
        'nature': ['/Game/RuralAustralia/Presets/M_Nature_01.M_Nature_01'],
        'vegetation': ['/Game/RuralAustralia/Presets/M_Vegetation_01.M_Vegetation_01'],
        'scatter': ['/Game/RuralAustralia/Scatter/M_Scatter_02_LOD0.M_Scatter_02_LOD0'],
        'sky': ['/Game/RuralAustralia/Sky/M_Sky_01.M_Sky_01'],
        'delineator': ['/Game/RuralAustralia/StaticMeshes/Props/Delineator_01/M_Delineator_01.M_Delineator_01'],
        'fence': ['/Game/RuralAustralia/StaticMeshes/Props/Fence_01/M_Fence_Wires_01.M_Fence_Wires_01'],
        'kangaroosign': ['/Game/RuralAustralia/StaticMeshes/Props/KangarooSign_01/M_KangarooSign_01.M_KangarooSign_01'],
        'reflector': ['/Game/RuralAustralia/StaticMeshes/Props/Reflector_01/M_Reflector_01.M_Reflector_01'],
        'roadline': ['/Game/RuralAustralia/StaticMeshes/Props/Road_01/M_RoadLine_Decal_01.M_RoadLine_Decal_01'],
        'snake': ['/Game/RuralAustralia/StaticMeshes/Props/Snake_01/M_Snake_01.M_Snake_01'],
        'scifi': ['/Game/SpaceshipInterior/Materials/M_Scifi_Decal_01.M_Scifi_Decal_01'],
        'assetplatform': ['/Game/StarterContent/Materials/M_AssetPlatform.M_AssetPlatform'],
        'basic': ['/Game/StarterContent/Materials/M_Basic_Floor.M_Basic_Floor'],
        'brick': ['/Game/StarterContent/Materials/M_Brick_Clay_Beveled.M_Brick_Clay_Beveled'],
        'ceramic': ['/Game/StarterContent/Materials/M_Ceramic_Tile_Checker.M_Ceramic_Tile_Checker'],
        'cobblestone': ['/Game/StarterContent/Materials/M_CobbleStone_Pebble.M_CobbleStone_Pebble'],
        'colorgrid': ['/Game/StarterContent/Materials/M_ColorGrid_LowSpec.M_ColorGrid_LowSpec'],
        'metal': ['/Game/StarterContent/Materials/M_Metal_Brushed_Nickel.M_Metal_Brushed_Nickel'],
        'rock': ['/Game/StarterContent/Materials/M_Rock_Basalt.M_Rock_Basalt'],
        'tech': ['/Game/StarterContent/Materials/M_Tech_Checker_Dot.M_Tech_Checker_Dot'],
        'wood': ['/Game/StarterContent/Materials/M_Wood_Floor_Walnut_Polished.M_Wood_Floor_Walnut_Polished'],
        'burst': ['/Game/StarterContent/Particles/Materials/M_Burst.M_Burst'],
        'explosion': ['/Game/StarterContent/Particles/Materials/M_explosion_subUV.M_explosion_subUV'],
        'fire': ['/Game/StarterContent/Particles/Materials/M_Fire_SubUV.M_Fire_SubUV'],
        'heat': ['/Game/StarterContent/Particles/Materials/M_Heat_Distortion.M_Heat_Distortion'],
        'radial': ['/Game/StarterContent/Particles/Materials/M_Radial_Gradient.M_Radial_Gradient'],
        'bush': ['/Game/StarterContent/Props/Materials/M_Bush.M_Bush'],
        'chair': ['/Game/StarterContent/Props/Materials/M_Chair.M_Chair'],
        'frame': ['/Game/StarterContent/Props/Materials/M_Frame.M_Frame'],
        'materialsphere': ['/Game/StarterContent/Props/Materials/M_MaterialSphere.M_MaterialSphere'],
        'shelf': ['/Game/StarterContent/Props/Materials/M_Shelf.M_Shelf'],
        'statue': ['/Game/StarterContent/Props/Materials/M_Statue.M_Statue'],
        'statueglass': ['/Game/StarterContent/Props/Materials/M_StatueGlass.M_StatueGlass'],
        'tableround': ['/Game/StarterContent/Props/Materials/M_TableRound.M_TableRound'],
        'apple01': ['/Game/Windmills/Materials/M_Apple01.M_Apple01'],
        'barn': ['/Game/Windmills/Materials/M_Barn_HeavyBeam01.M_Barn_HeavyBeam01'],
        'basket': ['/Game/Windmills/Materials/M_Basket.M_Basket'],
        'boards4m': ['/Game/Windmills/Materials/M_Boards4m.M_Boards4m'],
        'bread': ['/Game/Windmills/Materials/M_Bread.M_Bread'],
        'doorbig': ['/Game/Windmills/Materials/M_DoorBig.M_DoorBig'],
        'doorbolt': ['/Game/Windmills/Materials/M_DoorBolt.M_DoorBolt'],
        'doorsmall': ['/Game/Windmills/Materials/M_DoorSmall.M_DoorSmall'],
        'fence01': ['/Game/Windmills/Materials/M_Fence01.M_Fence01'],
        'haybale': ['/Game/Windmills/Materials/M_HayBale.M_HayBale'],
        'haystack': ['/Game/Windmills/Materials/M_HayStack.M_HayStack'],
        'latern': ['/Game/Windmills/Materials/M_Latern.M_Latern'],
        'masterlandscape': ['/Game/Windmills/Materials/M_MasterLandscape_Tessellation.M_MasterLandscape_Tessellation'],
        'pitchfork': ['/Game/Windmills/Materials/M_Pitchfork.M_Pitchfork'],
        'potato': ['/Game/Windmills/Materials/M_Potato.M_Potato'],
        'potatoleaves': ['/Game/Windmills/Materials/M_PotatoLeaves.M_PotatoLeaves'],
        'potatostick': ['/Game/Windmills/Materials/M_PotatoStick.M_PotatoStick'],
        'puddles': ['/Game/Windmills/Materials/M_Puddles_VP.M_Puddles_VP'],
        'roofplates': ['/Game/Windmills/Materials/M_RoofPlates.M_RoofPlates'],
        'rooftiles': ['/Game/Windmills/Materials/M_RoofTiles.M_RoofTiles'],
        'rye': ['/Game/Windmills/Materials/M_Rye.M_Rye'],
        'strawtransparent': ['/Game/Windmills/Materials/M_StrawTransparent.M_StrawTransparent'],
        'tablecloth': ['/Game/Windmills/Materials/M_TableCloth.M_TableCloth'],
        'waterplane': ['/Game/Windmills/Materials/M_WaterPlane_Hills.M_WaterPlane_Hills'],
        'windmillbackstairs': ['/Game/Windmills/Materials/M_WindmillBackStairs.M_WindmillBackStairs'],
        'windmillbaseboards': ['/Game/Windmills/Materials/M_WindmillBaseBoards.M_WindmillBaseBoards'],
        'windmillfan': ['/Game/Windmills/Materials/M_WindmillFan.M_WindmillFan'],
        'windmillroofandbeams': ['/Game/Windmills/Materials/M_WindmillRoofAndBeams.M_WindmillRoofAndBeams'],
        'woodtileable01': ['/Game/Windmills/Materials/M_WoodTileable01.M_WoodTileable01'],
        'simpleunlittranslucent': ['/Game/oked/Windows/Engine/Content/EngineDebugMaterials/M_SimpleUnlitTranslucent.M_SimpleUnlitTranslucent'],
        'volumerenderspheretracepp': ['/Game/oked/Windows/Engine/Content/EngineDebugMaterials/M_VolumeRenderSphereTracePP.M_VolumeRenderSphereTracePP'],
        'invalidlightmapsettings': ['/Game/oked/Windows/Engine/Content/EngineMaterials/M_InvalidLightmapSettings.M_InvalidLightmapSettings'],
        'simpleskydome': ['/Game/oked/Windows/Engine/Content/EngineSky/M_SimpleSkyDome.M_SimpleSkyDome'],
        'procgrid': ['/Game/oked/Windows/Engine/Content/OpenWorldTemplate/LandscapeMaterial/M_ProcGrid.M_ProcGrid'],
        'manip': ['/Game/oked/Windows/Engine/Plugins/Animation/ControlRig/Content/M_Manip.M_Manip'],
    }
    return dct


meshes_SM = meshes_dict_SM()
meshes_M = meshes_dict_M()
meshes_MI = meshes_dict_MI()

terrain_paths = {'desert': "Blueprint'/Game/desert_terrain.desert_terrain'", "snow": "Blueprint'/Game/snow_terrain.snow_terrain'", "forest": "Blueprint'/Game/grassy_terrain.grassy_terrain'"}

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


def get_floor(objects, terrain=None):
    """
        Get floor material.
        Args:
            objects: A list of object names in story.
            terrain (optional): A terrain name string.
        Returns:
            asset_path -> str(): Engine path to floor material
            asset_name -> str(): Name of floor material
    """
    if terrain:
        if terrain.lower() in terrain_paths:
            return terrain_paths[terrain.lower()], terrain.lower()
        if terrain.lower() in meshes_MI:
            return meshes_MI[terrain.lower()], terrain.lower()
        elif terrain.lower() in meshes_M:
            return meshes_M[terrain.lower()], terrain.lower()
    for obj in objects:
        if obj.lower() in terrain_paths:
            return terrain_paths[obj.lower()], obj.lower()
        if obj.lower() in meshes_M:
            return meshes_M[obj.lower()], obj.lower()
        elif obj.lower() in meshes_MI:
            return meshes_MI[obj.lower()], obj.lower()
        else:
            return None, None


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
        mesh_component.set_relative_scale3d([6, 6, 1])

    return new_cube


def main():

    # TODO: Debugging printfs until next row of #s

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
    # unreal.LevelEditorSubsystem().editor_request_end_play()
    # unreal.LevelEditorSubsystem().editor_play_simulate()
    # remove all actors except skybox and necessities
    for i in unreal.EditorLevelLibrary.get_all_level_actors():
        if i.get_fname() == 'Floor' or str(i.get_fname())[:6] == 'Static':
            unreal.EditorLevelLibrary.destroy_actor(i)
        else:
            print(i.get_fname(), 'not removed, not floor or static mesh')

    openai.api_key = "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"
    # print("Enter starting prompt for story, or leave empty for autogeneration.")
    # user_input = input(">>")
    user_input = ""
    if user_input == "":
        prompt = """Generate a short linear story for an interactive story video game, with no backstory or time skips. The story must be short, so that it can be made to experience in less than 2 minutes. After the story, list the characters, objects, terrain type, and buildings/places. The output should follow the pattern of the JSON object with keys {"story":"", "nouns":[""], "objects":[""], "terrain":"", "buildings":[""]}. There should be no other output after this text than the JSON object."""
    else:
        prompt = """Generate a short linear story for an interactive story video game, with no backstory or time skips. The story must be short, so that it can be made to experience in less than 2 minutes. After the story, list the characters, objects, terrain type, and buildings/places. The output should follow the pattern of the JSON object with keys {"story":"", "nouns":[""], "objects":[""], "terrain":"", "buildings":[""]}. There should be no other output after this text than the JSON object. The story must have  """ + user_input

    response = openai.Completion.create(
        model="text-davinci-003",
        prompt=prompt,
        temperature=1,
        max_tokens=1000,
        top_p=1,
        frequency_penalty=0.5,
        presence_penalty=0
    )

    print(response.choices[0].text)
    openai_dict = json.loads('{' + response.choices[0].text.split('{', 1)[1])
    # objects = get_objects_single("wood texture with seagull and snake and ak47a and lampa and tyre and streetlamp and window and cart and stand")
    print(openai_dict['story'])

    objects = get_objects_single(openai_dict['story'])

    try:
        floor_path, floor_name = get_floor(objects, openai_dict['terrain'])
    except:
        floor_path, floor_name = get_floor(objects)

    # locations = [0, 0, 0]
    # if floor_path:
    #     print('Floor found:', floor_name, floor_path)
    #     if floor_path[0] == 'B':
    #         time.sleep(1)
    #         unreal.EditorLevelLibrary.spawn_actor_from_class(
    #             unreal.EditorAssetLibrary.load_blueprint_class(floor_path),
    #             location=unreal.Vector(*locations),
    #         )
    #         time.sleep(1)
    #         unreal.EditorLevelLibrary.editor_play_simulate()
    #         unreal.WidgetLayoutLibrary.remove_all_widgets(world)
            # unreal.EditorAssetLibrary.load_asset("EditorUtilityWidgetBlueprint'/Game/E_UI/PauseMenu/InGame.InGame'")

    # unreal.WorldSubsystem().get_editor_property('GameMode_override')

    assets = [object for object in objects if object in list(
        meshes_SM.keys()) and object != floor_name]

    for obj in objects:
        if obj not in assets and obj != floor_name:
            print(
                f"Mesh/Material find error: Object {obj} has no asset or floor materials.")

    # if floor_path and floor_path[0] != 'B':
    #     if floor_path in list(meshes_M.keys()):
    #         print(f"Spawning {floor_path} as flr")
    #         spawn_actor(unreal.Vector(
    #             *locations), '/Engine/MapTemplates/SM_Template_Map_Floor.SM_Template_Map_Floor', meshes_M[floor_path][0])
    #     elif floor_path in list(meshes_MI.keys()):
    #         print(f"Spawning {floor_path} as flr")
    #         spawn_actor(unreal.Vector(
    #             *locations), '/Engine/MapTemplates/SM_Template_Map_Floor.SM_Template_Map_Floor', meshes_MI[floor_path][0])

    for iter in range(len(assets)):
        object = assets[iter]

        locations = [(iter % 4)*300, (iter/4)*300, 10]
        print(f"Spawning {object}")
        spawn_actor(unreal.Vector(*locations),
                    meshes_SM[object][random.randint(0, len(meshes_SM[object])-1)])


if __name__ == '__main__':
    main()
