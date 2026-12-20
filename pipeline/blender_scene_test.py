"""Free test: Blender driven from Python builds a short animated lighthouse scene (HQ-032).

Run headless:  blender -b -P pipeline/blender_scene_test.py -- OUT_DIR [FRAMES] [WIDTH] [HEIGHT]
Writes OUT_DIR/frame_0001.png ...; stitch with
  ffmpeg -framerate 24 -i OUT_DIR/frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4
Nothing here uploads or publishes anything.
"""
import math
import sys

import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = argv[0] if argv else "/tmp/blender_test"
frames = int(argv[1]) if len(argv) > 1 else 72
W = int(argv[2]) if len(argv) > 2 else 540
H = int(argv[3]) if len(argv) > 3 else 960

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.frame_start, scene.frame_end, scene.render.fps = 1, frames, 24
scene.render.resolution_x, scene.render.resolution_y = W, H
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = out + "/frame_"
for eng in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "CYCLES"):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        continue
if scene.render.engine == "CYCLES":
    scene.cycles.samples = 24

# night sky
world = bpy.data.worlds.new("w")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.01, 0.02, 0.06, 1)
bg.inputs[1].default_value = 0.6


def mat(name, color, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    if emit:
        b.inputs["Emission Color"].default_value = color
        b.inputs["Emission Strength"].default_value = emit
    return m


# sea: subdivided plane with animated wave displacement (noise texture, offset per frame)
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
sea = bpy.context.object
sea.data.materials.append(mat("sea", (0.02, 0.06, 0.12, 1)))
sub = sea.modifiers.new("sub", "SUBSURF")
sub.subdivision_type = "SIMPLE"
sub.levels = sub.render_levels = 6
tex = bpy.data.textures.new("waves", "CLOUDS")
tex.noise_scale = 2.2
disp = sea.modifiers.new("disp", "DISPLACE")
disp.texture = tex
disp.strength = 0.5
disp.texture_coords = "OBJECT"
off = bpy.data.objects.new("wave_offset", None)
scene.collection.objects.link(off)
disp.texture_coords_object = off
off.location = (0, 0, 0)
off.keyframe_insert("location", frame=1)
off.location = (4, 4, 0)
off.keyframe_insert("location", frame=frames)

# rocky island + tower + lamp
bpy.ops.mesh.primitive_cone_add(radius1=4, radius2=1.6, depth=2.2, location=(0, 0, 0.4))
bpy.context.object.data.materials.append(mat("rock", (0.08, 0.07, 0.07, 1)))
bpy.ops.mesh.primitive_cylinder_add(radius=0.7, depth=5, location=(0, 0, 3.9))
bpy.context.object.data.materials.append(mat("tower", (0.85, 0.85, 0.8, 1)))
bpy.ops.mesh.primitive_cylinder_add(radius=0.55, depth=0.7, location=(0, 0, 6.75))
bpy.context.object.data.materials.append(mat("lamp", (1, 0.85, 0.5, 1), emit=30))

# rotating lighthouse beam (spot light on a pivot)
pivot = bpy.data.objects.new("pivot", None)
pivot.location = (0, 0, 6.75)
scene.collection.objects.link(pivot)
bpy.ops.object.light_add(type="SPOT", location=(0, 0, 6.75))
spot = bpy.context.object
spot.data.energy, spot.data.spot_size, spot.data.spot_blend = 20000, math.radians(14), 0.3
spot.parent = pivot
spot.location = (0, 0, 0)
spot.rotation_euler = (math.radians(88), 0, 0)
pivot.rotation_euler = (0, 0, 0)
pivot.keyframe_insert("rotation_euler", frame=1)
pivot.rotation_euler = (0, 0, math.radians(360))
pivot.keyframe_insert("rotation_euler", frame=frames)
for fc in pivot.animation_data.action.fcurves if hasattr(pivot.animation_data.action, "fcurves") else []:
    for kp in fc.keyframe_points:
        kp.interpolation = "LINEAR"

# moon fill light
bpy.ops.object.light_add(type="SUN", location=(10, -10, 20))
bpy.context.object.data.energy = 0.6
bpy.context.object.rotation_euler = (math.radians(50), 0, math.radians(30))

# camera: slow push-in and gentle orbit
bpy.ops.object.camera_add(location=(0, -16, 5))
cam = bpy.context.object
scene.camera = cam
aim = bpy.data.objects.new("aim", None)
aim.location = (0, 0, 4)
scene.collection.objects.link(aim)
tc = cam.constraints.new("TRACK_TO")
tc.target, tc.track_axis, tc.up_axis = aim, "TRACK_NEGATIVE_Z", "UP_Y"
cam.keyframe_insert("location", frame=1)
cam.location = (5, -11, 4.2)
cam.keyframe_insert("location", frame=frames)

bpy.ops.render.render(animation=True)
print("RENDERED", frames, "frames to", out)
