import bpy
import math

def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()

def create_roti_model():
    # 1. Base (AMR Part)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.15))
    base = bpy.context.active_object
    base.name = "ROTi_Base"
    base.scale = (0.5, 0.7, 0.3)
    
    # 2. Elevation Column
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.0))
    column = bpy.context.active_object
    column.name = "ROTi_Column"
    column.scale = (0.1, 0.15, 1.4)
    
    # 3. Conveyor Platform
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.3, 0.8))
    conveyor = bpy.context.active_object
    conveyor.name = "ROTi_Conveyor"
    conveyor.scale = (0.45, 0.45, 0.1)
    
    # 4. Top Head (Sensors/Display)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.75))
    head = bpy.context.active_object
    head.name = "ROTi_Head"
    head.scale = (0.2, 0.2, 0.1)

    # Apply Materials (Basic Setup)
    mat_white = bpy.data.materials.new(name="ROTi_White")
    mat_white.use_nodes = True
    mat_white.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.9, 0.9, 0.9, 1)
    
    mat_dark = bpy.data.materials.new(name="ROTi_Dark")
    mat_dark.use_nodes = True
    mat_dark.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.05, 0.05, 0.05, 1)

    mat_blue_led = bpy.data.materials.new(name="ROTi_BlueLED")
    mat_blue_led.use_nodes = True
    mat_blue_led.node_tree.nodes["Principled BSDF"].inputs[27].default_value = (0, 0.5, 1, 1) # Emission
    
    base.data.materials.append(mat_dark)
    column.data.materials.append(mat_white)
    conveyor.data.materials.append(mat_dark)
    head.data.materials.append(mat_white)

def setup_lighting():
    # Rim Light for that "High-end" look
    bpy.ops.light.primitive_light_add(type='AREA', location=(2, -2, 3))
    light = bpy.context.active_object
    light.data.energy = 500
    light.scale = (2, 2, 1)

create_roti_model()
setup_lighting()
print("ROTi 3D Model generated successfully.")

