"""Blender: chrome 3D N, studio lighting, slow rotation. Renders PNG frames.
Usage: blender -b --python blender_chrome.py -- <mode> <outdir> <frames>
mode: sting (1080x1920) | post (1080x1350)"""
import bpy, math, os, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
MODE, OUTDIR, NFRAMES = argv[0], argv[1], int(argv[2])
os.makedirs(OUTDIR, exist_ok=True)

# clean scene
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.eevee.taa_render_samples = 32
scene.eevee.use_bloom = True
scene.eevee.bloom_threshold = 0.85
scene.eevee.bloom_intensity = 0.25
scene.eevee.use_ssr = True
scene.eevee.use_ssr_refraction = False

if MODE == "sting":
    scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
else:
    scene.render.resolution_x, scene.render.resolution_y = 1080, 1350
scene.render.film_transparent = False

# world: very dark studio
world = bpy.data.worlds.new("W"); scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.012, 0.012, 0.02, 1)
bg.inputs[1].default_value = 1.0

# --- N letter mesh from Satoshi Black ---
font_path = os.path.expanduser("~/.local/share/fonts/satoshi/Satoshi-Black.ttf")
font = bpy.data.fonts.load(font_path)
curve = bpy.data.curves.new("N", type="FONT")
curve.body = "N"
curve.font = font
curve.size = 2.6
curve.extrude = 0.55
curve.bevel_depth = 0.045
curve.bevel_resolution = 3
curve.align_x = "CENTER"; curve.align_y = "CENTER"
obj = bpy.data.objects.new("ChromeN", curve)
scene.collection.objects.link(obj)
obj.location = (0, 0, 1.35)

# chrome material: metallic, low roughness, faint violet tint
mat = bpy.data.materials.new("Chrome"); mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.92, 0.90, 1.0, 1)
bsdf.inputs["Metallic"].default_value = 1.0
bsdf.inputs["Roughness"].default_value = 0.09
obj.data.materials.append(mat)

# --- backdrop: big dark plane behind + floor ---
def add_plane(name, loc, rot, scale, color, rough=0.55, metallic=0.0):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot)
    p = bpy.context.active_object; p.name = name; p.scale = scale
    m = bpy.data.materials.new(name + "M"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metallic
    p.data.materials.append(m)
    return p

add_plane("Back", (0, 2.2, 1.4), (math.radians(90), 0, 0), (8, 8, 1), (0.02, 0.02, 0.035))
add_plane("Floor", (0, 0, 0), (0, 0, 0), (8, 8, 1), (0.03, 0.03, 0.045), rough=0.32, metallic=0.25)

# --- light cards (visible reflections on chrome) ---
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
    p.hide_render = False
    return p

# big soft white card upper-left, violet card right, thin lime strip low-left
light_card("CardKey", (-2.6, -1.2, 3.4), (math.radians(55), 0, math.radians(-30)), (1.6, 2.6, 1), (1, 1, 1), 5.0)
light_card("CardViolet", (3.0, -0.6, 2.2), (math.radians(70), 0, math.radians(35)), (1.2, 3.0, 1), (0.45, 0.25, 1.0), 3.2)
light_card("CardLime", (-3.2, 0.4, 0.5), (math.radians(80), 0, math.radians(-55)), (0.25, 2.2, 1), (0.7, 1.0, 0.0), 2.0)
# hide cards from camera but keep reflections: use light-path trick via ray visibility
for name in ("CardKey", "CardViolet", "CardLime"):
    o = bpy.data.objects[name]
    o.visible_camera = False

# --- camera ---
cam_data = bpy.data.cameras.new("Cam"); cam_data.lens = 55
cam = bpy.data.objects.new("Cam", cam_data); scene.collection.objects.link(cam)
cam.location = (0, -6.4, 1.55)
cam.rotation_euler = (math.radians(90), 0, 0)
scene.camera = cam

# --- animation: N rotates slowly, slight rise, ease via keyframes ---
scene.frame_start = 1; scene.frame_end = NFRAMES
obj.rotation_euler = (0, 0, math.radians(-16))
obj.location.z = 1.15
obj.keyframe_insert("rotation_euler", frame=1)
obj.keyframe_insert("location", frame=1)
obj.rotation_euler = (0, 0, math.radians(14))
obj.location.z = 1.45
obj.keyframe_insert("rotation_euler", frame=NFRAMES)
obj.keyframe_insert("location", frame=NFRAMES)
# ease in-out on fcurves
for fc in obj.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = "BEZIER"
        kp.handle_left_type = "AUTO_CLAMPED"; kp.handle_right_type = "AUTO_CLAMPED"

scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(OUTDIR, "f")
bpy.ops.render.render(animation=True)
print("BLENDER DONE", MODE)
