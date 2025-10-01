# 🎨 ImageCut - Professional Image Editor

A **full-featured image editor** built with Python, Tkinter, and CustomTkinter, offering professional-grade image manipulation tools in a sleek, modern interface.

*🚀 **Built entirely on mobile** - proving that great software can be created anywhere!*

## ✨ Features

### 🖼️ Image Manipulation
- **Rotation & Zoom** - Precise image transformation controls
- **Flip Options** - Mirror horizontally, vertically, or both
- **Crop & Resize** - Smart cropping with aspect ratio preservation

### 🎨 Color Adjustments
- **Brightness & Contrast** - Fine-tuned color enhancement
- **Vibrance/Saturation** - Boost or mute colors
- **Grayscale & Invert** - Classic color effects
- **Real-time Previews** - Instant visual feedback

### 🔮 Filters & Effects
- **Blur & Sharpness** - Gaussian blur and unsharp masking
- **Professional Filters** - Emboss, Find Edges, Contour, Edge Enhance
- **Multiple Effects** - Combine filters for unique looks

### 💾 Export & Save
- **Multiple Formats** - Save as JPG, PNG, BMP
- **Quality Control** - Adjust compression and quality settings
- **Custom Naming** - Organized file management

## 🛠 Tech Stack

- **Python 3** - Core programming language
- **Tkinter** - Native GUI framework
- **CustomTkinter** - Modern UI components
- **PIL (Pillow)** - Advanced image processing
- **ttkBootstrap** - Professional styling and themes

## 🚀 Installation

### Prerequisites
- Python 3.7+
- pip package manager

### Quick Setup

1. **Clone the repository**
```bash
git clone https://github.com/Navjot-Singh7/imagecut-editor.git
cd imagecut-editor
```

1. Install dependencies

```bash
pip install -r requirements.txt
```

1. Run the application

```bash
python main.py
```

🎯 Usage Guide

Basic Editing

1. Click "+ New Project" to import an image
2. Use the Position tab for rotation and flipping
3. Adjust colors in the Color tab
4. Apply filters in the Effects tab
5. Export your final image in the Export tab

Advanced Features

· Real-time sliders for precise adjustments
· Tabbed interface for organized workflow
· Non-destructive editing - Original image preserved
· Responsive canvas - Maintains aspect ratio on resize

🔧 Customization

Adding New Filters

Extend the Effect class to add custom filters:

```python
def apply_custom_filter(self, image):
    # Add your custom image processing logic
    return image.filter(ImageFilter.YOUR_FILTER)
```

Theme Modification

Change the app theme in main.py:

```python
self.theme_cls.theme_style = "darkly"  # darkly, superhero, etc.
```

🌟 Technical Highlights

· Modular Architecture - Clean separation of UI and logic
· Efficient Image Processing - PIL-powered transformations
· Responsive Design - Adapts to different screen sizes
· Professional UI - ttkBootstrap theming
· Memory Efficient - Smart image handling and caching

💫 The Mobile Development Story

This entire application was coded on a mobile device using Pydroid 3, demonstrating extraordinary dedication and problem-solving skills. Building a complex image editor with:

· No laptop/desktop - Pure mobile development
· Full code editing - Including complex UI layouts
· Debugging challenges - Solved entirely on mobile
· Asset management - All images and resources handled via phone

🤝 Contributing

We welcome contributions! Feel free to:

· Add new image filters and effects
· Improve UI/UX design
· Optimize performance
· Enhance documentation

🎨 About the Developer

Navjot Singh - Passionate Python developer who proves that constraints breed creativity. Built this sophisticated image editor entirely on mobile, showcasing that determination and skill matter more than resources.

---

⭐ If you're inspired by what can be built on mobile, please give this project a star!

---

Proof that great software knows no platform boundaries - Built with 💻📱 (literally!)

```