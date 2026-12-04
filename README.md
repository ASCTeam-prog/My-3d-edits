<div align="center">

# 🏎️ Cinematic 3D Car Edits in Minecraft World — Source Pack

[![Blender](https://img.shields.io/badge/Blender-5.1%2B-E87D0D?style=for-the-badge&logo=blender&logoColor=white)](https://www.blender.org/)
[![Python](https://img.shields.io/badge/Blender_Python-Scripting-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://docs.blender.org/api/current/)
[![Minecraft](https://img.shields.io/badge/Environment-Minecraft_World-62B47A?style=for-the-badge&logo=minecraft&logoColor=white)](https://www.minecraft.net/)
[![Releases](https://img.shields.io/badge/Download-GitHub_Releases-2EA44F?style=for-the-badge&logo=github&logoColor=white)](../../releases)

**A complete open-source archive of high-poly automotive 3D scenes set inside atmospheric Minecraft environments — featuring pre-configured lighting, optimized render settings, built-in color grading, final renders, and custom Python scripts for dynamic headlight & Audi sequential hazard animations.**

[🇷🇺 Читать на русском (README_RU.md)](./README_RU.md) • [📦 Download Full Pack (Releases)](../../releases) • [🎬 Watch Previews](#-visual-showcase)

</div>

---

## ✨ What's Inside This Repository?

This pack contains ready-to-render `.blend` project files, high-detail car models, custom shaders, and automation scripts used to create viral automotive 3D edits:

* **🚘 High-Poly Cars in Stylized Worlds:** Detailed automotive models seamlessly integrated into atmospheric Minecraft landscapes with realistic automotive clearcoat & metallic shaders (`Principled BSDF`).
* **⚡ Optimized Render Presets:** Carefully tuned sampling, denoising, ray-bounces, and performance settings so you get crisp, noise-free frames without waiting hours per render.
* **🎨 Built-in Color Grading & Compositing:** Pre-configured Blender Color Management (`AgX` / `Filmic`, exposure, contrast curves) and Compositor nodes — your frames look cinematic straight out of the render engine without heavy post-processing.
* **💡 Custom Headlight & Audi Sequential Blinker Scripts:** Included Blender Python (`bpy`) scripts for hazard lights and turn signals — featuring **Audi's signature sequential (dynamic sweeping) lighting**, where individual LED segments ignite one after another.
* **🎞️ Final Rendered Edits:** Ready-to-watch rendered video edits included in the release archives as visual references and study material.

---

## 🖼️ Visual Showcase

> *Replace the placeholders below with screenshots of your renders or drag-and-drop `.mp4` / `.gif` previews directly into GitHub's editor!*

| Daytime / Sunset Scene | Night & Sequential Audi Lights |
| :---: | :---: |
| ![Preview 1](./assets/preview_day.png) | ![Preview 2](./assets/preview_night.png) |
| *Optimized lighting & car paint shaders* | *Dynamic sequential LED turn signals & hazards* |

---

## 📦 Release Archives Structure

Because the complete archive with textures, 3D models, and high-resolution renders weighs several gigabytes, all heavy assets are hosted in the **[GitHub Releases](../../releases)** tab:

| Archive Name | Contents | Format |
| :--- | :--- | :--- |
| **`01_Blend_Source_Scenes.zip`** | Ready-to-render `.blend` scenes with cars, Minecraft environments, cameras, lighting, and color grading | `.blend` |
| **`02_Car_Models_and_Shaders.zip`** | Standalone high-poly car models (including Audi with segmented headlights) & automotive paint materials | `.blend` / `.fbx` / Textures |
| **`03_Light_Animation_Scripts.zip`** | Python (`bpy`) scripts for standard hazard blinking and Audi sequential LED segment animation | `.py` |
| **`04_Final_Rendered_Edits.zip`** | Finished, high-quality rendered videos from TikTok edits for reference and inspiration | `.mp4` |

---

## 🚀 Quick Start Guide

### 1. Download & Extract
1. Go to the **[Releases](../../releases)** section on the right side of this repository.
2. Download the archive parts you need and extract them into a single project folder.
3. Open any `.blend` file in **Blender 4.2 / 5.1+**.

### 2. Using the Headlight & Sequential Blinker Scripts
Some scenes already have keyframed lights baked in, while others include standalone Python scripts for procedural blinking:
1. Switch to the **Scripting** workspace in Blender.
2. Open the attached `.py` script (e.g., `audi_sequential_lights.py`).
3. Make sure your headlight/taillight LED objects match the collection or naming prefix specified at the top of the script (e.g., `LED_Seg_01`, `LED_Seg_02`, ...).
4. Click **Run Script** (`Alt + P`) — the script automatically generates keyframes for smooth sequential ignition and hazard cycles, working seamlessly during final animation rendering.

### 3. Render Tips
* **Engine:** Cycles (GPU Compute recommended — CUDA / OptiX / HIP).
* **Color Management:** Already calibrated in each `.blend` file — avoid resetting `View Transform` or `Look` unless you plan to grade raw EXR frames manually.
* **Textures:** If any texture appears pink, go to `File -> External Data -> Find Missing Files` and select the extracted folder.

---

## 🛠️ Tech Stack & Tools

* **3D & Rendering:** Blender (`Cycles`, `Principled BSDF`, `Blender Compositor`)
* **Automation:** Blender Python API (`bpy`)
* **Environment Assets:** Minecraft World Geometry + Custom Shaders

---

## 🤝 Credits & Usage

Feel free to study the node setups, reuse the render presets, inspect the lighting rigs, and adapt the Python blinker scripts for your own 3D edits! If this pack helped you learn Blender or saved you hours of setup, **drop a ⭐ Star on the repository**!

<div align="center">
  <sub>Created by <a href="https://github.com/ASCTeam-prog">ASCTeam-prog</a> • More tools & 3D projects in profile</sub>
</div>
