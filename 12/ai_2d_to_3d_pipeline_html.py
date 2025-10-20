"""
檔名: ai_2d_to_3d_pipeline_html.py
功能說明:
    模擬 AI 指令生成 2D 草圖 → 3D 零件，匯出 STL / STEP，
    並提供兩種可視化方式：
      1. PyVista 視窗（可互動旋轉、縮放、平移）
      2. 互動式 HTML 檢視檔（part_3d.html）
劇情比喻:
    李哥下達「左右加M6螺孔」指令，AI 解析 → 生成 3D 零件 → 展示給李哥檢視。
"""

import cadquery as cq
import pyvista as pv
import trimesh
import meshio

# -----------------------------
# Step 1: 模擬 AI 指令解析
# -----------------------------
def parse_ai_command(command):
    """解析 AI 指令，返回零件長寬厚度與孔位資訊"""
    specs = {
        'length': 100,
        'width': 50,
        'thickness': 10,
        'holes': [{'x': -20, 'y':0, 'diameter':6}, {'x':20, 'y':0, 'diameter':6}]
    }
    return specs

# -----------------------------
# Step 2: 生成 3D CAD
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
    print(f"STL / STEP 已生成: {filename_base}.stl / {filename_base}.step")

# -----------------------------
# Step 4: PyVista 3D 視窗
# -----------------------------
def visualize_pyvista(filename='part_3d.stl'):
    try:
        mesh = trimesh.load_mesh(filename)
        pv_mesh = pv.wrap(mesh)
        plotter = pv.Plotter(notebook=False)
        plotter.add_mesh(pv_mesh, color='lightblue', show_edges=True)
        plotter.show(title="AI 生成 3D 零件")
    except Exception as e:
        print("PyVista 視窗無法彈出:", e)

# -----------------------------
# Step 5: 生成互動式 HTML
# -----------------------------
def export_html_view(filename='part_3d.stl', html_file='part_3d.html'):
    mesh = trimesh.load_mesh(filename)
    pv_mesh = pv.wrap(mesh)
    pv_mesh.plot(jupyter=False, notebook=False, interactive=True, screenshot=html_file)
    print(f"互動式 HTML 檢視檔已生成: {html_file}")

# -----------------------------
# Main 執行流程
# -----------------------------
if __name__ == "__main__":
    command = "幫我在左右兩側加M6螺孔"
    specs = parse_ai_command(command)
    part = generate_3d_part(specs)
    export_part(part, 'ai_generated_part')

    # 嘗試彈出 3D 視窗
    visualize_pyvista('ai_generated_part.stl')

    # 生成互動式 HTML 檢視檔（瀏覽器可操作）
    export_html_view('ai_generated_part.stl', 'part_3d.html')
