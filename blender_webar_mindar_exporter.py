bl_info = {
    "name": "Generador MindAR + A-Frame (XAMPP Auto-Launch)",
    "author": "Carlos Reina",
    "version": (2, 1, 0),
    "blender": (3, 0, 0),
    "location": "View3D > Sidebar > Pestaña WebAR",
    "description": "Exporta objetos seleccionados a GLB, genera un proyecto MindAR + A-Frame y lo abre en localhost",
    "category": "3D View",
}

import bpy
import os
import shutil
import webbrowser

# --- Propiedades para almacenar las rutas ---
class WEBAR_PG_Settings(bpy.types.PropertyGroup):
    export_path: bpy.props.StringProperty(
        name="Directorio Destino",
        description="Carpeta en htdocs (ej. C:\\xampp\\htdocs\\WebAR_React)",
        default="C:\\xampp\\htdocs\\WebAR_React",
        subtype='DIR_PATH'
    )
    mind_file: bpy.props.StringProperty(
        name="Marcador .mind",
        description="Selecciona tu archivo de tracking",
        default="",
        subtype='FILE_PATH'
    )

# --- Lógica principal ---
class WEBAR_OT_export_mindar(bpy.types.Operator):
    """Exporta, ensambla y abre el navegador en localhost"""
    bl_idname = "webar.export_mindar"
    bl_label = "Generar y Abrir Proyecto"

    def execute(self, context):
        settings = context.scene.webar_settings
        
        export_dir = bpy.path.abspath(settings.export_path)
        mind_path = bpy.path.abspath(settings.mind_file)

        # 1. Preparar directorio
        if not os.path.exists(export_dir):
            try:
                os.makedirs(export_dir)
            except Exception as e:
                self.report({'ERROR'}, f"No se pudo crear el directorio: {e}")
                return {'CANCELLED'}

        # 2. Gestionar el archivo .mind
        target_mind_name = "targets.mind"
        if mind_path and os.path.isfile(mind_path):
            shutil.copy(mind_path, os.path.join(export_dir, target_mind_name))
        else:
            self.report({'WARNING'}, "No se seleccionó un archivo .mind. Añádelo manualmente.")

        # 3. Exportar el modelo GLB
        glb_path = os.path.join(export_dir, "modelo.glb")
        bpy.ops.export_scene.gltf(
            filepath=glb_path,
            use_selection=True,
            export_format='GLB'
        )

        # 4. Generar la estructura A-Frame + MindAR
        html_path = os.path.join(export_dir, "index.html")
        html_content = f"""<!DOCTYPE html>
<html>
  <head>
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>MindAR - A-Frame</title>
    <script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/mind-ar@1.2.5/dist/mindar-image-aframe.prod.js"></script>
    <style>
      body {{ margin: 0; overflow: hidden; }}
    </style>
  </head>
  <body>
    <a-scene mindar-image="imageTargetSrc: ./{target_mind_name};" color-space="sRGB" renderer="colorManagement: true, physicallyCorrectLights" vr-mode-ui="enabled: false" device-orientation-permission-ui="enabled: false">
      
      <a-assets>
        <a-asset-item id="modelo3D" src="./modelo.glb"></a-asset-item>
      </a-assets>

      <a-camera position="0 0 0" look-controls="enabled: false"></a-camera>

      <a-entity mindar-image-target="targetIndex: 0">
        <a-gltf-model rotation="0 0 0" position="0 0 0" scale="0.1 0.1 0.1" src="#modelo3D"></a-gltf-model>
      </a-entity>
      
    </a-scene>
  </body>
</html>"""

        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        # 5. Abrir automáticamente en el navegador web interpretando htdocs
        dir_lower = export_dir.lower()
        if "htdocs" in dir_lower:
            # Encontrar dónde termina la palabra 'htdocs' y cortar la ruta desde ahí
            index_htdocs = dir_lower.find("htdocs")
            ruta_relativa = export_dir[index_htdocs + 6:] 
            
            # Formatear las barras invertidas de Windows a barras de URL
            ruta_relativa = ruta_relativa.replace("\\", "/")
            
            # Armar la URL final asegurando la barra inicial
            if not ruta_relativa.startswith("/"):
                ruta_relativa = "/" + ruta_relativa
                
            url_final = f"http://localhost{ruta_relativa}/index.html"
            
            # Lanzar el navegador
            webbrowser.open(url_final)
            self.report({'INFO'}, f"Proyecto abierto en: {url_final}")
        else:
            self.report({'WARNING'}, "Guarda dentro de la carpeta htdocs para usar el autolaunch con localhost.")

        return {'FINISHED'}

# --- Interfaz de Usuario ---
class WEBAR_PT_mindar_panel(bpy.types.Panel):
    bl_label = "Exportador MindAR"
    bl_idname = "WEBAR_PT_mindar_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'WebAR'

    def draw(self, context):
        layout = self.layout
        settings = context.scene.webar_settings

        layout.label(text="1. Carpeta (Dentro de htdocs):")
        layout.prop(settings, "export_path", text="")
        
        layout.label(text="2. Archivo Tracker (.mind):")
        layout.prop(settings, "mind_file", text="")
        
        layout.separator()
        layout.label(text="3. Generar y abrir:")
        layout.operator(WEBAR_OT_export_mindar.bl_idname, icon='WORLD')


classes = (
    WEBAR_PG_Settings,
    WEBAR_OT_export_mindar,
    WEBAR_PT_mindar_panel,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.webar_settings = bpy.props.PointerProperty(type=WEBAR_PG_Settings)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    del bpy.types.Scene.webar_settings

if __name__ == "__main__":
    register()