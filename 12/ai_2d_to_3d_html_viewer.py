"""
檔名: ai_2d_to_3d_html_viewer.py
功能說明:
    模擬 AI 指令生成 2D 草圖 → 3D 零件，匯出 STL / STEP，
    並生成互動式 HTML 檢視檔 (part_3d.html)，可在瀏覽器旋轉、縮放、平移。
劇情比喻:
    李哥下達「左右加M6螺孔」指令，AI 解析 → 生成 3D 零件 → 在瀏覽器中展示給李哥檢視。
"""

import cadquery as cq
import trimesh
import pyvista as pv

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
# Step 4: 生成 HTML 互動檢視
# -----------------------------
def export_html_view(stl_file='part_3d.stl', html_file='part_3d.html'):
    # 讀取 STL
    mesh = trimesh.load_mesh(stl_file)
    pv_mesh = pv.wrap(mesh)

    # 使用 PyVista HTML Renderer
    pv_mesh.plot(
        notebook=False,
        interactive=True,
        jupyter=False,
        window_size=[800,600],
        screenshot=html_file
    )
    print(f"互動式 HTML 檢視檔已生成: {html_file}")

# -----------------------------
# Main 執行流程
# -----------------------------
if __name__ == "__main__":
    command = "幫我在左右兩側加M6螺孔"
    specs = parse_ai_command(command)
    part = generate_3d_part(specs)
    export_part(part, 'ai_generated_part')
    export_html_view('ai_generated_part.stl', 'part_3d.html')
