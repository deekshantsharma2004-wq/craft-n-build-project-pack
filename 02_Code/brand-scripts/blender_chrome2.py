"""Blender Cycles CPU: chrome 3D N. Low-res render, upscaled later.
Usage: blender -b --python blender_chrome2.py -- <mode> <outdir> <frames>"""
import bpy, math, os, sys

argv = sys.argv[sys.argv.index("--") + 1:]
MODE, OUTDIR, NFRAMES = argv[0], argv[1], int(argv[2])
os.makedirs(OUTDIR, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 12
scene.cycles.use_denoising = True
scene.cycles.denoiser = "OPENIMAGEDENOISE"
scene.cycles.device = "CPU"
scene.cycles.max_bounces = 4
scene.cycles.transparent_max_bounces = 4
scene.render.threads_mode = "AUTO"

if MODE == "sting":
    scene.render.resolution_x, scene.render.resolution_y = 360, 640
else:
    scene.render.resolution_x, scene.render.resolution_y = 360, 450

world = bpy.data.worlds.new("W"); scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.008, 0.008, 0.014, 1)
bg.inputs[1].default_value = 1.0

font_path = os.path.expanduser("~/.local/share/fonts/satoshi/Satoshi-Black.ttf")
font = bpy.data.fonts.load(font_path)
curve = bpy.data.curves.new("N", type="FONT")
curve.body = "N"; curve.font = font; curve.size = 2.2
curve.extrude = 0.5; curve.bevel_depth = 0.04; curve.bevel_resolution = 3
curve.align_x = "CENTER"; curve.align_y = "CENTER"
obj = bpy.data.objects.new("ChromeN", curve)
scene.collection.objects.link(obj)
obj.location = (0, 0, 1.3)

mat = bpy.data.materials.new("Chrome"); mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.95, 0.94, 1.0, 1)
bsdf.inputs["Metallic"].default_value = 1.0
bsdf.inputs["Roughness"].default_value = 0.07
obj.data.materials.append(mat)

def add_plane(name, loc, rot, scale, color, rough=0.5, metallic=0.0):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot)
    p = bpy.context.active_object; p.name = name; p.scale = scale
    m = bpy.data.materials.new(name + "M"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metallic
    p.data.materials.append(m)
    return p

add_plane("Back", (0, 2.4, 1.4), (math.radians(90), 0, 0), (9, 9, 1), (0.006, 0.006, 0.012))
add_plane("Floor", (0, 0, 0), (0, 0, 0), (9, 9, 1), (0.01, 0.01, 0.018), rough=0.25, metallic=0.3)

def light_card(name, loc, rot, scale, color, strength):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot)
    p = bpy.context.active_object; p.name = name; p.scale = scale
    m = bpy.data.materials.new(name + "M"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (*color, 1); em.inputs[1].default_value = strength
    nt.links.new(em.outputs[0], out.inputs[0])
    p.data.materials.append(m)
    p.visible_camera = False
    return p

light_card("CardKey", (-2.8, -1.4, 3.6), (math.radians(55), 0, math.radians(-30)), (1.8, 3.0, 1), (1, 1, 1), 6.0)
light_card("CardViolet", (3.2, -0.8, 2.4), (math.radians(70), 0, math.radians(35)), (1.4, 3.4, 1), (0.45, 0.25, 1.0), 4.0)
light_card("CardLime", (-3.4, 0.6, 0.5), (math.radians(80), 0, math.radians(-55)), (0.3, 2.6, 1), (0.7, 1.0, 0.0), 2.5)
light_card("CardTop", (0, -0.5, 5.2), (0, 0, 0), (3.0, 1.2, 1), (1, 1, 1), 3.0)
# front card behind camera so the N's front face reflects bright studio
light_card("CardFront", (0, -5.4, 2.0), (math.radians(90), 0, 0), (4.2, 3.2, 1), (0.9, 0.9, 1.0), 2.6)

cam_data = bpy.data.cameras.new("Cam"); cam_data.lens = 58
cam = bpy.data.objects.new("Cam", cam_data); scene.collection.objects.link(cam)
cam.location = (0, -6.6, 1.5)
cam.rotation_euler = (math.radians(90), 0, 0)
scene.camera = cam

scene.frame_start = 1; scene.frame_end = NFRAMES
obj.rotation_euler = (0, 0, math.radians(-9)); obj.location.z = 1.18
obj.keyframe_insert("rotation_euler", frame=1); obj.keyframe_insert("location", frame=1)
obj.rotation_euler = (0, 0, math.radians(9)); obj.location.z = 1.4
obj.keyframe_insert("rotation_euler", frame=NFRAMES); obj.keyframe_insert("location", frame=NFRAMES)
for fc in obj.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = "BEZIER"
        kp.handle_left_type = "AUTO_CLAMPED"; kp.handle_right_type = "AUTO_CLAMPED"

scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(OUTDIR, "f")
bpy.ops.render.render(animation=True)
print("BLENDER DONE", MODE)
