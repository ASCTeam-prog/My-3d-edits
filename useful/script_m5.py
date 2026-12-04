import bpy

def setup_bmw_us_lights_30f_cycle():
    # Устанавливаем 60 FPS в настройках сцены
    bpy.context.scene.render.fps = 60
    bpy.context.scene.render.fps_base = 1.0

    # --- 1. ПЕРЕДНИЕ РЕСНИЧКИ (Object_37 / TEX.013): 10.0 вкл / 0.0 выкл (цикл 30 кадров) ---
    front_obj = bpy.data.objects.get("Object_37")
    front_mat = None

    if front_obj and front_obj.type == 'MESH' and len(front_obj.data.materials) > 0:
        front_mat = next((m for m in front_obj.data.materials if m is not None), None)
    if front_mat is None:
        front_mat = bpy.data.materials.get("TEX.013")

    if front_mat and front_mat.use_nodes:
        for node in front_mat.node_tree.nodes:
            target_inp = None
            if node.type == 'BSDF_PRINCIPLED' and 'Emission Strength' in node.inputs:
                target_inp = node.inputs['Emission Strength']
            elif node.type == 'EMISSION' and 'Strength' in node.inputs:
                target_inp = node.inputs['Strength']

            if target_inp:
                target_inp.driver_remove('default_value')
                drv = target_inp.driver_add('default_value').driver
                # 15 кадров горит (10.0), 15 кадров выключено (0.0)
                drv.expression = "10.0 if (int(frame) % 30) < 15 else 0.0"
        print(f"Передние реснички BMW ('{front_mat.name}'): 10.0 / 0.0 (2 раза в секунду).")

    # --- 2. ЗАДНИЕ ФОНАРИ US-SPEC (Object_16 / TEX.010): 3.0 поворотник / 1.0 габарит (цикл 30 кадров) ---
    rear_obj = bpy.data.objects.get("Object_16")
    rear_mat = None

    if rear_obj and rear_obj.type == 'MESH' and len(rear_obj.data.materials) > 0:
        rear_mat = next((m for m in rear_obj.data.materials if m is not None), None)
    if rear_mat is None:
        rear_mat = bpy.data.materials.get("TEX.010")

    if rear_mat and rear_mat.use_nodes:
        for node in rear_mat.node_tree.nodes:
            target_inp = None
            if node.type == 'BSDF_PRINCIPLED' and 'Emission Strength' in node.inputs:
                target_inp = node.inputs['Emission Strength']
            elif node.type == 'EMISSION' and 'Strength' in node.inputs:
                target_inp = node.inputs['Strength']

            if target_inp:
                target_inp.driver_remove('default_value')
                drv = target_inp.driver_add('default_value').driver
                # Синхронно: 15 кадров ярко (3.0), 15 кадров режим габаритов (1.0)
                drv.expression = "3.0 if (int(frame) % 30) < 15 else 1.0"
        print(f"Задние фонари US-spec ('{rear_mat.name}'): 3.0 / 1.0 (2 раза в секунду).")

setup_bmw_us_lights_30f_cycle()
