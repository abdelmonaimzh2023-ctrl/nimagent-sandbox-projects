import sys
sys.path.append("skills/3d-modeling-studio")
from glb_builder import (
    GlbScene, make_rounded_box, make_cylinder, make_tube,
    make_sphere, make_box, make_extrude, make_lathe,
    make_checker_texture, make_gradient_texture, make_noise_texture,
    make_brushed_metal_texture, make_wood_grain_texture,
)

scene = GlbScene()

# ---------- Textures ----------
rubber_tex = make_noise_texture(size=256, scale=24, color1=(30,30,35), color2=(10,10,12), seed=7)   # outsole
foam_tex   = make_gradient_texture(size=256, color_top=(240,240,240), color_bottom=(180,180,180), vertical=True)  # midsole
leather_tex= make_brushed_metal_texture(size=256, base=(140,160,190), streak_strength=30, seed=3)   # upper
mesh_tex   = make_checker_texture(size=256, cell=16, color1=(60,60,70), color2=(100,100,110))     # mesh panels
lace_tex   = make_gradient_texture(size=256, color_top=(30,30,30), color_bottom=(90,90,90), vertical=True)

# ---------- Outsole (nعلية خارجية) ----------
v, f, u = make_rounded_box(w=0.28, h=0.035, d=0.115, radius=0.012, segments=6)
scene.add_mesh("Outsole", v, f, u, color=(0.12,0.12,0.12,1.0), metallic=0.15, roughness=0.85, texture_image=rubber_tex, translation=(0, -0.045, 0))

# ---------- Midsole (نعل وسط) ----------
v, f, u = make_rounded_box(w=0.26, h=0.028, d=0.105, radius=0.008, segments=6)
scene.add_mesh("Midsole", v, f, u, color=(0.96,0.96,0.96,1.0), metallic=0.05, roughness=0.60, texture_image=foam_tex, translation=(0, -0.017, 0))

# ---------- Upper main (الجزء العلوي الرئيسي) ----------
v, f, u = make_rounded_box(w=0.22, h=0.09, d=0.085, radius=0.018, segments=8)
scene.add_mesh("Upper_Main", v, f, u, color=(0.15,0.20,0.30,1.0), metallic=0.10, roughness=0.70, texture_image=leather_tex, translation=(0, 0.025, 0))

# ---------- Toe box (صندوق الأصابع) ----------
v, f, u = make_rounded_box(w=0.18, h=0.045, d=0.055, radius=0.012, segments=6)
scene.add_mesh("Toe_Box", v, f, u, color=(0.12,0.16,0.24,1.0), metallic=0.08, roughness=0.75, translation=(0.075, 0.012, 0))

# ---------- Heel counter (دعم الكعب) ----------
v, f, u = make_rounded_box(w=0.10, h=0.055, d=0.045, radius=0.010, segments=6)
scene.add_mesh("Heel_Counter", v, f, u, color=(0.08,0.10,0.16,1.0), metallic=0.12, roughness=0.65, translation=(-0.095, 0.028, 0))

# ---------- Tongue (لسان الحذاء) ----------
v, f, u = make_rounded_box(w=0.055, h=0.075, d=0.035, radius=0.008, segments=6)
scene.add_mesh("Tongue", v, f, u, color=(0.10,0.14,0.22,1.0), metallic=0.05, roughness=0.80, translation=(0, 0.055, 0.025))

# ---------- Collar (ياقة الكاحل) ----------
v, f, u = make_tube([(0,0.065,0.020),(0,0.095,0.030)], radius=0.012, segments=12, cap=True)
scene.add_mesh("Collar", v, f, u, color=(0.06,0.09,0.14,1.0), metallic=0.08, roughness=0.70, translation=(0,0,0))

# ---------- Eyelets Left ----------
for i in range(4):
    y = 0.035 + i*0.014
    v, f, u = make_cylinder(0.005, 0.005, 0.004, segments=10)
    scene.add_mesh(f"Eyelet_L_{i}", v, f, u, color=(0.85,0.78,0.62,1.0), metallic=0.85, roughness=0.20, translation=(-0.065, y, 0.045))

# ---------- Eyelets Right ----------
for i in range(4):
    y = 0.035 + i*0.014
    v, f, u = make_cylinder(0.005, 0.005, 0.004, segments=10)
    scene.add_mesh(f"Eyelet_R_{i}", v, f, u, color=(0.85,0.78,0.62,1.0), metallic=0.85, roughness=0.20, translation=(0.065, y, 0.045))

# ---------- Laces (أربطة) ----------
lace_path = [(-0.055, 0.035, 0.050), (-0.02, 0.055, 0.060), (0.02, 0.055, 0.060), (0.055, 0.035, 0.050)]
v, f, u = make_tube(lace_path, radius=0.0035, segments=8, cap=True, radii=[0.0035,0.0045,0.0045,0.0035])
scene.add_mesh("Lace_Top", v, f, u, color=(0.05,0.05,0.05,1.0), metallic=0.02, roughness=0.90, texture_image=lace_tex)

lace_path2 = [(-0.05, 0.049, 0.048), (-0.015, 0.062, 0.058), (0.015, 0.062, 0.058), (0.05, 0.049, 0.048)]
v, f, u = make_tube(lace_path2, radius=0.0035, segments=8, cap=True, radii=[0.0035,0.0045,0.0045,0.0035])
scene.add_mesh("Lace_Mid", v, f, u, color=(0.05,0.05,0.05,1.0), metallic=0.02, roughness=0.90, texture_image=lace_tex)

lace_path3 = [(-0.045, 0.063, 0.046), (0, 0.072, 0.056), (0.045, 0.063, 0.046)]
v, f, u = make_tube(lace_path3, radius=0.0030, segments=6, cap=True, radii=[0.0030,0.0040,0.0030])
scene.add_mesh("Lace_Bottom", v, f, u, color=(0.05,0.05,0.05,1.0), metallic=0.02, roughness=0.90, texture_image=lace_tex)

# ---------- Logo / Branding detail (شعار على الجانب) ----------
scene.add_mesh("Logo_Side", v, f, u, color=(1.0,0.84,0.0,1.0), metallic=0.70, roughness=0.25, translation=(0.04, 0.028, 0.046), rotation_deg=(0,0,15))
scene.add_mesh("Logo_Side", v, f, u, color=(1.0,0.84,0.0,1.0), metallic=0.70, roughness=0.25, translation=(0.04, 0.028, 0.046), rotation_deg=(0,0,15))

# ---------- Insole (نعل داخلي) ----------
v, f, u = make_rounded_box(w=0.24, h=0.006, d=0.095, radius=0.006, segments=6)
scene.add_mesh("Insole", v, f, u, color=(0.85,0.80,0.75,1.0), metallic=0.02, roughness=0.85, translation=(0, 0.002, 0))

# ---------- Stitching details (غرز) ----------
for i in range(6):
    x = -0.075 + i*0.03
    v, f, u = make_cylinder(0.0012, 0.0012, 0.002, segments=6)
    scene.add_mesh(f"Stitch_{i}", v, f, u, color=(0.9,0.9,0.9,1.0), metallic=0.1, roughness=0.8, translation=(x, 0.018, 0.052))

# ---------- Ground & Preview ----------
scene.ground_all()
scene.render_preview_grid("projects/shoe_preview.png", resolution=768)

# ---------- Export ----------
stats = scene.export_glb("projects/shoe_high_detail.glb")
print("=== SHOE MODEL STATS ===")
print(stats)
print("Meshes:", list(scene.meshes.keys()) if hasattr(scene,'meshes') else "N/A")