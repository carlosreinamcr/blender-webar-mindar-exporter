# Blender WebAR MindAR Exporter

[English](README.md) | **Español**

Complemento de Blender que exporta objetos 3D seleccionados a GLB, copia un archivo de seguimiento de MindAR, genera un proyecto WebAR con A-Frame y lo abre mediante XAMPP y localhost.

Desarrollado por **Carlos Reina**, creador de **Realidad Aumentada Empezando Desde Cero**.

> Versión actual: **v2.1.0**

## ¿Qué hace el complemento?

El complemento añade un panel `WebAR` a la barra lateral de la vista 3D de Blender. Desde este panel se puede:

1. Seleccionar una carpeta de destino dentro de `htdocs`.
2. Seleccionar un archivo `.mind` previamente compilado.
3. Exportar los objetos seleccionados a `modelo.glb`.
4. Copiar el archivo de seguimiento como `targets.mind`.
5. Generar un `index.html` configurado con A-Frame y MindAR.
6. Convertir la ruta de `htdocs` en una dirección de localhost.
7. Abrir el proyecto generado en el navegador predeterminado.

## Características

- Panel lateral dentro de la pestaña `WebAR`.
- Selector del directorio de destino.
- Selector del archivo `.mind`.
- Exportación de objetos seleccionados en formato GLB.
- Generación automática de `index.html`.
- Integración con A-Frame 1.5.0.
- Integración con MindAR 1.2.5 para seguimiento de imágenes.
- Copia y cambio de nombre automático del archivo de seguimiento.
- Generación automática de la URL de XAMPP.
- Apertura automática del navegador.
- Mensajes de advertencia y error dentro de Blender.
- Sin dependencias externas de Python.

## Requisitos

- Blender 3.0 o una versión posterior.
- Windows para el flujo actual basado en XAMPP.
- XAMPP con Apache iniciado.
- Una carpeta dentro de `htdocs`.
- Un archivo `.mind` compilado previamente.
- Al menos un objeto seleccionado en Blender.
- Un navegador compatible con WebGL.
- Permiso para utilizar la cámara.

## Instalación

### Instalar el archivo `.py`

1. Descarga `blender_webar_mindar_exporter.py`.
2. Abre Blender.
3. Entra en `Edit > Preferences > Add-ons`.
4. Selecciona `Install` o `Install from Disk`, según la versión.
5. Selecciona el archivo `.py`.
6. Activa **Blender WebAR Exporter for MindAR**.
7. Regresa a la vista 3D.
8. Presiona `N`.
9. Abre la pestaña `WebAR`.

### Instalar el ZIP de la versión

1. Descarga `blender-webar-mindar-exporter-v2.1.0.zip` desde `release` o desde GitHub Releases.
2. Abre las preferencias de Blender.
3. Entra en `Add-ons`.
4. Selecciona `Install from Disk`.
5. Selecciona el ZIP.
6. Activa el complemento.

## Cómo utilizarlo

### 1. Prepara la escena

Revisa la escala, rotación, origen, materiales, texturas, polígonos y animaciones del modelo. Selecciona todos los objetos que deben formar parte del archivo GLB.

### 2. Inicia Apache

Abre XAMPP e inicia Apache. El complemento no inicia ni comprueba Apache.

### 3. Selecciona el destino

Elige una carpeta dentro de `htdocs`, por ejemplo:

```text
C:\xampp\htdocs\MiProyectoWebAR
```

### 4. Selecciona el archivo de MindAR

Selecciona un archivo `.mind` compilado previamente. El complemento lo copiará y lo renombrará como:

```text
targets.mind
```

El complemento no compila archivos de seguimiento.

### 5. Genera el proyecto

Presiona:

```text
Generar y Abrir Proyecto
```

La carpeta generada contendrá:

```text
MiProyectoWebAR/
├── index.html
├── modelo.glb
└── targets.mind
```

## Configuración WebAR generada

La página carga:

```html
<script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/mind-ar@1.2.5/dist/mindar-image-aframe.prod.js"></script>
```

El modelo se coloca sobre el primer objetivo:

```html
<a-entity mindar-image-target="targetIndex: 0">
  <a-gltf-model
    rotation="0 0 0"
    position="0 0 0"
    scale="0.1 0.1 0.1"
    src="#modelo3D">
  </a-gltf-model>
</a-entity>
```

## Funcionamiento de localhost

Una ruta como:

```text
C:\xampp\htdocs\MiProyectoWebAR
```

se convierte en:

```text
http://localhost/MiProyectoWebAR/index.html
```

La generación automática depende de que la palabra `htdocs` aparezca en la ruta.

## Pruebas desde el teléfono

`localhost` pertenece al dispositivo desde el que se abre la URL. Por eso, el localhost de la computadora no puede abrirse directamente desde el teléfono.

Para probar la cámara en un dispositivo móvil utiliza hosting HTTPS, un túnel seguro u otra configuración segura accesible desde el teléfono.

## Limitaciones actuales

- Diseñado principalmente para Windows y XAMPP.
- Busca específicamente una carpeta `htdocs`.
- No inicia ni comprueba Apache.
- No compila archivos `.mind`.
- No detiene todavía la exportación cuando no hay objetos seleccionados.
- Utiliza una escala fija de `0.1 0.1 0.1`.
- Utiliza `targetIndex: 0`.
- No incluye controles explícitos de animación.
- No publica el proyecto en internet.
- No optimiza automáticamente los archivos GLB.
- No genera certificados HTTPS.

## Hoja de ruta

Posibles mejoras futuras:

- Validación de objetos seleccionados.
- Escala, posición y rotación configurables.
- Múltiples objetivos.
- Múltiples modelos.
- Controles de animación.
- Selector de índice del objetivo.
- Generación de códigos QR.
- Creación de un ZIP del proyecto.
- Informe de peso y optimización del GLB.
- Versiones configurables de A-Frame y MindAR.
- Comprobación del servidor local.
- Soporte para macOS y Linux.
- Compatibilidad con otros servidores.
- Generación de proyectos con Three.js.
- Flujo seguro para vista previa móvil.

La hoja de ruta no garantiza fechas de publicación.

## Solución de problemas

### El navegador no carga el proyecto

Comprueba que Apache esté iniciado, el destino esté dentro de `htdocs`, el puerto esté disponible y `index.html` exista.

### El modelo no aparece

Comprueba que existan objetos seleccionados, `modelo.glb` se haya generado, la escala sea correcta y la consola no muestre errores.

### MindAR no reconoce el objetivo

Comprueba que `targets.mind` exista, que el archivo esté compilado correctamente, que `targetIndex: 0` corresponda al objetivo y que la cámara tenga permiso.

### La cámara no abre en el teléfono

Comprueba que la página use HTTPS y tenga permiso para utilizar la cámara. No abras directamente el localhost de la computadora desde el teléfono.

## Compatibilidad

| Componente | Configuración actual |
|---|---|
| Blender | Versión mínima declarada: 3.0 |
| A-Frame | 1.5.0 |
| MindAR | 1.2.5 |
| Formato | GLB |
| Seguimiento | Imágenes |
| Servidor | XAMPP / Apache |
| Sistema principal | Windows |

Agrega las versiones exactas que hayas probado antes de declararlas oficialmente compatibles.

## Imágenes de documentación

Coloca las imágenes en `docs/images/` con estos nombres:

- `social-preview.png`
- `plugin-panel.png`
- `generated-files.png`
- `webar-demo.png`
- `workflow-diagram.png`

## Contribuciones

Las contribuciones son bienvenidas. Lee [CONTRIBUTING.md](CONTRIBUTING.md) antes de abrir un pull request.

## Soporte

Lee [SUPPORT.md](SUPPORT.md) antes de solicitar ayuda.

Sitios del proyecto:

- https://blog.realidad-aumentada.com.co/
- https://realidad-aumentada.com.co/

Agrega las URLs definitivas del artículo, video, Patreon y repositorio antes de publicar.

## Seguridad

Consulta [SECURITY.md](SECURITY.md) para reportes privados de seguridad.

## Cómo citar

Los datos están disponibles en [CITATION.cff](CITATION.cff).

Citación sugerida:

```text
Carlos Reina. Blender WebAR MindAR Exporter. Versión 2.1.0. 2026.
```

## Autor

**Carlos Reina**

Creador de **Realidad Aumentada Empezando Desde Cero**.

## Reconocimientos

Este proyecto utiliza o genera código para Blender, A-Frame, MindAR, glTF/GLB y XAMPP. Son proyectos independientes y conservan sus propias licencias y marcas.

Este repositorio no es un producto oficial de Blender, A-Frame, MindAR ni XAMPP.

## Licencia

Distribuido bajo la GNU General Public License v3.0. Consulta [LICENSE](LICENSE).

Las librerías externas que cargan los proyectos generados conservan sus respectivas licencias.

## Aviso

El software se proporciona sin garantías. Revisa los archivos generados y no publiques modelos privados, imágenes objetivo, credenciales ni rutas locales.
