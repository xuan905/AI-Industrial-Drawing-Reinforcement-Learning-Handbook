"""
檔名: ai_assembly_3d_html.py
功能說明:
    模擬 AI 指令生成多個 2D → 3D 零件，排布組裝成場景，
    匯出 STL / STEP 並生成互動式 HTML 檢視檔 (assembly_3d.html)。
劇情比喻:
    李哥下達多個設計指令，AI 解析 → 生成多個零件 → 在瀏覽器中組裝展示給李哥檢視。
"""

import cadquery as cq
import trimesh
import pyvista as pv
import numpy as np

# -----------------------------
# Step 1: 模擬 AI 指令解析
# -----------------------------
def parse_ai_commands():
    """返回多個零件的規格列表"""
    parts_specs = [
        {'length':100,'width':50,'thickness':10,'holes':[{'x':-20,'y':0,'diameter':6},{'x':20,'y':0,'diameter':6}]},
        {'length':80,'width':40,'thickness':8,'holes':[{'x':0,'y':0,'diameter':5}]},
        {'length':60,'width':30,'thickness':6,'holes':[{'x':-10,'y':5,'diameter':4},{'x':10,'y':-5,'diameter':4}]}
    ]
    return parts_specs

# -----------------------------
# Step 2: 生成 3D 零件
# -----------------------------
def generate_3d_part(specs):
    wp = cq.Workplane("XY").rect(specs['length'], specs['width']).extrude(specs['thickness'])
    for hole in specs['holes']:
        wp.faces(">Z").workplane().center(hole['x'], hole['y']).hole(hole['diameter'])
    return wp

# -----------------------------
# Step 3: 匯出 STL / STEP
# -----------------------------
def export_part(part, filename_base):
    cq.exporters.export(part, f"{filename_base}.stl")
    cq.exporters.export(part, f"{filename_base}.step")
    print(f"STL / STEP 已生成: {filename_base}.stl / {filename_base}.step")

# -----------------------------
# Step 4: 生成 HTML 組裝場景
# -----------------------------
def export_assembly_html(stl_files, html_file='assembly_3d.html', spacing=120):
    plotter = pv.Plotter(off_screen=True, window_size=[1000,700])
    for i, f in enumerate(stl_files):
        mesh = trimesh.load_mesh(f)
        pv_mesh = pv.wrap(mesh)
        # 排列零件
        pv_mesh.translate([i*spacing,0,0])
        plotter.add_mesh(pv_mesh, show_edges=True, color=np.random.rand(3,))
    # 儲存 HTML 檔
    plotter.screenshot(html_file)
    print(f"互動式 HTML 檢視檔已生成: {html_file}")

# -----------------------------
# Main 執行流程
# -----------------------------
if __name__ == "__main__":
    specs_list = parse_ai_commands()
    stl_files = []
    
    # 生成所有零件
    for idx, specs in enumerate(specs_list, start=1):
        part = generate_3d_part(specs)
        filename_base = f"part_{idx}"
        export_part(part, filename_base)
        stl_files.append(f"{filename_base}.stl")
    
    # 生成 HTML 組裝場景
    export_assembly_html(stl_files, html_file='assembly_3d.html', spacing=120)
