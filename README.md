# Blender WebAR MindAR Exporter

**English** | [Español](README_ES.md)

A Blender add-on that exports selected 3D objects to GLB, copies a MindAR image-tracking file, generates an A-Frame WebAR project, and opens it through XAMPP localhost.

Developed by **Carlos Reina**, creator of **Realidad Aumentada Empezando Desde Cero**.

> Current release: **v2.1.0**

## What the add-on does

The add-on adds a `WebAR` panel to Blender's 3D View sidebar. From this panel, users can:

1. Select a destination directory inside XAMPP's `htdocs`.
2. Select a previously compiled MindAR `.mind` file.
3. Export the selected Blender objects to `modelo.glb`.
4. Copy the tracking file as `targets.mind`.
5. Generate an `index.html` configured with A-Frame and MindAR.
6. Convert the selected `htdocs` path into a localhost URL.
7. Open the generated project in the default browser.

## Features

- Blender sidebar panel under the `WebAR` tab.
- Destination directory selector.
- MindAR `.mind` file selector.
- Selected-object export to GLB.
- Automatic `index.html` generation.
- A-Frame 1.5.0 integration.
- MindAR 1.2.5 image-tracking integration.
- Automatic target-file copy and rename.
- Automatic XAMPP localhost URL generation.
- Automatic browser launch.
- Blender warnings and error messages.
- No external Python package dependencies.

## Requirements

- Blender 3.0 or later.
- Windows for the current XAMPP-oriented workflow.
- XAMPP with Apache running.
- A project directory inside `htdocs`.
- A previously compiled MindAR `.mind` file.
- At least one selected Blender object.
- A browser with WebGL support.
- Camera permission for the WebAR experience.

## Installation

### Install the `.py` file

1. Download `blender_webar_mindar_exporter.py` from the latest release.
2. Open Blender.
3. Go to `Edit > Preferences > Add-ons`.
4. Choose `Install` or `Install from Disk`, depending on the Blender version.
5. Select the downloaded `.py` file.
6. Enable **Blender WebAR Exporter for MindAR**.
7. Return to the 3D View.
8. Press `N`.
9. Open the `WebAR` tab.

### Install the release ZIP

1. Download `blender-webar-mindar-exporter-v2.1.0.zip` from the `release` folder or the latest GitHub Release.
2. Open Blender preferences.
3. Go to `Add-ons`.
4. Choose `Install from Disk`.
5. Select the ZIP file.
6. Enable the add-on.

## Usage

### 1. Prepare the Blender scene

Review the model's scale, rotation, origin, materials, textures, polygon count and animations. Select every object that should be included in the exported GLB.

### 2. Start Apache

Open XAMPP and start Apache. The add-on does not start or verify Apache.

### 3. Choose the destination

Select a directory inside `htdocs`, for example:

```text
C:\xampp\htdocs\MyWebARProject
```

### 4. Choose the MindAR target file

Select a previously compiled `.mind` file. The add-on copies it into the destination and renames it:

```text
targets.mind
```

The add-on does not compile MindAR target files.

### 5. Generate the project

Click:

```text
Generar y Abrir Proyecto
```

The generated directory will contain:

```text
MyWebARProject/
├── index.html
├── modelo.glb
└── targets.mind
```

## Generated WebAR configuration

The generated page loads:

```html
<script src="https://aframe.io/releases/1.5.0/aframe.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/mind-ar@1.2.5/dist/mindar-image-aframe.prod.js"></script>
```

It places the exported model on the first image target:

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

## Localhost behavior

A path such as:

```text
C:\xampp\htdocs\MyWebARProject
```

is converted into:

```text
http://localhost/MyWebARProject/index.html
```

Automatic URL generation depends on the word `htdocs` being present in the selected path.

## Mobile testing

`localhost` refers to the device on which the URL is opened. Therefore, the computer's localhost URL cannot be opened directly from a phone.

For mobile camera testing, use HTTPS hosting, a secure tunnel, or another secure server configuration accessible from the phone.

## Current limitations

- Primarily designed for Windows and XAMPP.
- Searches specifically for an `htdocs` directory.
- Does not start or validate Apache.
- Does not compile `.mind` files.
- Does not currently stop the export when no object is selected.
- Uses a fixed model scale of `0.1 0.1 0.1`.
- Uses `targetIndex: 0`.
- Does not include explicit animation controls.
- Does not publish the project to the internet.
- Does not automatically optimize GLB files.
- Does not generate HTTPS certificates.

## Roadmap

Possible future improvements:

- Selected-object validation.
- Configurable model scale, position and rotation.
- Multiple target support.
- Multiple model support.
- Animation controls.
- Target-index selector.
- QR-code generation.
- Project ZIP generation.
- GLB size reporting and optimization.
- Configurable A-Frame and MindAR versions.
- Local-server availability checks.
- macOS and Linux support.
- Alternative server support.
- Three.js project generation.
- Secure mobile-preview workflow.

The roadmap does not guarantee release dates.

## Troubleshooting

### The browser cannot load the project

Confirm that Apache is running, the destination is inside `htdocs`, the port is available, and `index.html` exists.

### The model does not appear

Confirm that objects were selected, `modelo.glb` exists, the model scale is appropriate, and the browser console does not show GLB errors.

### The target is not detected

Confirm that `targets.mind` exists, the file was compiled correctly, `targetIndex: 0` is correct, camera permission was granted and the target image has sufficient visual detail.

### The phone camera does not open

Confirm that the page is served through HTTPS and that the browser has camera permission. Do not use the computer's localhost URL directly on the phone.

## Compatibility

| Component | Current configuration |
|---|---|
| Blender | Minimum declared version: 3.0 |
| A-Frame | 1.5.0 |
| MindAR | 1.2.5 |
| Model format | GLB |
| Tracking | Image tracking |
| Local server | XAMPP / Apache |
| Primary OS | Windows |

Add exact tested Blender, browser and XAMPP versions before declaring them officially supported.

## Documentation images

Place repository images in `docs/images/` using these names:

- `social-preview.png`
- `plugin-panel.png`
- `generated-files.png`
- `webar-demo.png`
- `workflow-diagram.png`

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Support

Read [SUPPORT.md](SUPPORT.md) before requesting help.

Project website:

- https://blog.realidad-aumentada.com.co/
- https://realidad-aumentada.com.co/

Add the final article, video, Patreon and repository URLs before publication.

## Security

Read [SECURITY.md](SECURITY.md) for private security reports.

## Citation

Citation metadata is available in [CITATION.cff](CITATION.cff).

Suggested citation:

```text
Carlos Reina. Blender WebAR MindAR Exporter. Version 2.1.0. 2026.
```

## Author

**Carlos Reina**

Creator of **Realidad Aumentada Empezando Desde Cero**.

## Acknowledgments

This project uses or generates code for Blender, A-Frame, MindAR, glTF/GLB and XAMPP. These are independent projects and retain their own licenses and trademarks.

This repository is not an official Blender, A-Frame, MindAR or XAMPP product.

## License

Licensed under the GNU General Public License v3.0. See [LICENSE](LICENSE).

Third-party libraries loaded by generated projects remain subject to their own licenses.

## Disclaimer

This software is provided without warranties. Review generated files before publication and never include private models, target images, credentials or local paths in a public repository.
