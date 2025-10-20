"""
檔名: ai_2d_to_3d_pipeline_stl.py
功能說明:
    模擬 AI 指令自動生成 2D 草圖，再轉為 3D CAD 零件，匯出 STL / STEP，並用 PyVista 顯示 STL。
劇情比喻:
    李哥下達指令「幫我在左右兩側加M6螺孔」，AI 解析指令，生成 2D 尺寸 → 拉伸成 3D 零件 → 匯出檔案 → 顯示。
"""

import cadquery as cq
import pyvista as pv
import trimesh

# -----------------------------
# Step 1: 模擬 AI 指令解析
# -----------------------------
def parse_ai_command(command):
    """
    解析 AI 指令，返回零件長寬厚度與孔位資訊
    """
    part_specs = {
        'length': 100,
        'width': 50,
        'thickness': 10,
        'holes': [{'x': -20, 'y':0, 'diameter':6}, {'x':20, 'y':0, 'diameter':6}]
    }
    return part_specs

# -----------------------------
# Step 2: 生成 2D 草圖並拉伸 3D
# -----------------------------
def generate_3d_part(specs):
    wp = cq.Workplane("XY").rect(specs['length'], specs['width']).extrude(specs['thickness'])
    for hole in specs['holes']:
        wp.faces(">Z").workplane().center(hole['x'], hole['y']).hole(hole['diameter'])
    return wp

# -----------------------------
# Step 3: 匯出 STL / STEP
# -----------------------------
def export_part(part, filename_base='part_3d'):
    cq.exporters.export(part, f"{filename_base}.stl")
    cq.exporters.export(part, f"{filename_base}.step")
    print(f"STL / STEP 檔案已生成: {filename_base}.stl / {filename_base}.step")

# -----------------------------
# Step 4: 用 PyVista 顯示 STL
# -----------------------------
def visualize_stl(filename='part_3d.stl'):
    mesh = trimesh.load_mesh(filename)  # 讀 STL
    pv_mesh = pv.wrap(mesh)             # 轉成 PyVista 可用格式
    plotter = pv.Plotter()
    plotter.add_mesh(pv_mesh, color='lightblue', show_edges=True)
    plotter.show()

# -----------------------------
# Main 執行流程
# -----------------------------
if __name__ == '__main__':
    command = "幫我在左右兩側加M6螺孔"
    specs = parse_ai_command(command)
    part = generate_3d_part(specs)
    export_part(part, 'ai_generated_part')
    visualize_stl('ai_generated_part.stl')
