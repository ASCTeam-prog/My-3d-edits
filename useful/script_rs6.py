import bpy
import re

def update_lights_snappy_and_hold():
    bpy.context.scene.render.fps = 60
    bpy.context.scene.render.fps_base = 1.0

    # --- 1. ПЕРЕДНИЕ ДХО: максимально резкое вкл/выкл без плавности (цикл 30 кадров) ---
    front_drl_mat = bpy.data.materials.get("Front_DRL_Blink")
    if front_drl_mat and front_drl_mat.use_nodes:
        for node in front_drl_mat.node_tree.nodes:
            target_inp = None
            if node.type == 'BSDF_PRINCIPLED' and 'Emission Strength' in node.inputs:
                target_inp = node.inputs['Emission Strength']
            elif node.type == 'EMISSION' and 'Strength' in node.inputs:
                target_inp = node.inputs['Strength']
            
            if target_inp:
                target_inp.driver_remove('default_value')
                drv = target_inp.driver_add('default_value').driver
                # int(frame) гарантирует жесткое ступенчатое переключение без субкадровой плавности
                drv.expression = "15.0 if (int(frame) % 30) < 15 else 0.0"
        print("Передние ДХО: настроено жесткое стробоскопическое вкл/выкл.")

    # --- 2. ЗАДНИЕ ПОВОРОТНИКИ: быстрое разбегание за 6 кадров + удержание до 15-го кадра ---
    pattern = re.compile(r"^поворот_шаг_(\d+)$")
    step_materials = []
    max_index = 12

    for mat in bpy.data.materials:
        match = pattern.match(mat.name)
        if match:
            idx = int(match.group(1))
            step_materials.append((mat, idx))
            if idx > max_index:
                max_index = idx

    total_steps = max_index + 1

    for mat, idx in step_materials:
        # Все 13 секций пробегают с 0 по 6 кадр, затем с 6 по 14 кадр полоса горит целиком
        start_frame = int((idx / total_steps) * 6)
        if mat.use_nodes:
            for node in mat.node_tree.nodes:
                target_input = None
                if node.type == 'BSDF_PRINCIPLED' and 'Emission Strength' in node.inputs:
                    target_input = node.inputs['Emission Strength']
                elif node.type == 'EMISSION' and 'Strength' in node.inputs:
                    target_input = node.inputs['Strength']

                if target_input:
                    target_input.driver_remove('default_value')
                    drv = target_input.driver_add('default_value').driver
                    drv.expression = f"15.0 if ({start_frame} <= (int(frame) % 30) < 15) else 0.0"

    print(f"Задние поворотники: волна за 6 кадров + удержание до 15-го кадра ({len(step_materials)} секций).")

update_lights_snappy_and_hold()
