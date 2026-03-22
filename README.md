# 🎨 MKCR _ Make Cartoon Rendering
An interactive viewer program that **applies an animation-style cartoon rendering filter to images** using OpenCV and NumPy, allowing for a side-by-side comparison between the original image and the processed result.

## 💡 Motivation

The primary reason for developing this tool was to establish an **intuitive and lag-free environment for evaluating image processing filters**. 

By pre-computing the heavy rendering tasks and utilizing a side-by-side stack view, it allows for objective comparisons of different parameter tunings (e.g., line thickness, saturation) under identical visual conditions without any rendering delay during evaluation.

---

## ❗Features  
- ### Auto Image Loading
    * Automatically recognizes and loads all image files (`.png`, `.jpg`, `.jpeg`, `.bmp`) within the specified `img` directory without the need to hardcode filenames.
- ### Cartoon Rendering
    * Combines sharp pen stroke extraction using `adaptiveThreshold` with smooth color flattening achieved by repeatedly applying `bilateralFilter`.
    * Enhances color vibrancy by amplifying the Saturation channel in the HSV color space by 2x.
- ### Side-by-Side Comparison (Before & After)
    * Utilizes `numpy.hstack` to horizontally concatenate the original image (left) and the cartoon-rendered result (right) for intuitive performance comparison.
- ### Lag-Free Smooth Viewer
    * Completely separates the rendering computation from the viewing logic.
    * Pre-computes and stores all results in a list at startup, ensuring zero lag or stuttering when smoothly switching between images.
---

## 🤔Example
## 1. Good
![image](img/goodex.png)
**Why it's good:** This image represents a highly successful cartoon rendering. It exhibits **clean, minimal boundary lines** without unnecessary noise, and the `bilateralFilter` effectively flattened the textures into **broad, solid color regions**. This creates a perfect cell-shaded illustration look.
## 2. Bad
![image](img/badex.png)
**Why it's bad:** In contrast, this image suffers from excessive edge noise and fragmented lines. The internal textures are not sufficiently flattened, leaving too many small, messy details. As a result, it looks more like a blurry photograph rather than a clean, animated illustration.

---

## 📱 Usage
1. Clone this repository or download the source code.
2. Create an `img` folder in the same directory as `main.py` and place your test images inside.
3. Run the python script in your terminal or command prompt:
    ```Bash
    python main.py
    ```
4. The rendering progress will be displayed in the terminal. Once completed, the viewer window will pop up.
---

## 🎮 Controls

|Key|Action|
| :---: | :--- |
|**[ / {**|Moves to the previous image.|
|**] / }**|Moves to the next image.|
|**ESC**|Safely closes the program and releases resources.|
---

## 📁 Directory Structure
Processed images are rendered from the `img` directory at startup.

```text
📦 project_folder
 ┣ 📜 main.py
 ┣ 📜 README.md
 ┗ 📂 img
    ┣ test_img_1.png
    ┗ test_img_2.png
```

## 📚 Tech Stack & APIs Used
    ** this chapter used AI **
* **[OpenCV](https://opencv.org/) (`cv2`)**: Used for image loading (`imread`), color space conversions (`cvtColor`), filtering operations (`medianBlur`, `bilateralFilter`, `adaptiveThreshold`), bitwise operations for combining edges, and rendering the interactive viewer window (`imshow`, `waitKey`).
* **[NumPy](https://numpy.org/) (`numpy`)**: Powers the core array/matrix calculations. Utilized for manipulating HSV channels (amplifying saturation with `float32`, clipping max values), and horizontally stacking the before and after images together (`hstack`).
* **Python Built-in Libraries (`os`)**: Manages dynamic directory reading (`os.listdir`, `os.path.exists`, `os.path.join`) to automatically load image files without hardcoding paths.
---
## 🚧 Limitations of the Algorithm

While this pipeline successfully combines the core techniques of traditional computer vision to achieve a cell-shaded effect, it relies purely on pixel-level mathematical operations rather than deep learning (AI). This fundamental difference introduces several inherent limitations:

### 1. Resolution Dependency (Hardcoded Parameters)
    ** this chapter used AI **
* **Issue:** The parameters used in the code (e.g., `medianBlur` kernel size of 5, `adaptiveThreshold` block size of 9) are fixed. A filter size that works perfectly for a 500x500 image will be relatively too small for a 4K resolution image, resulting in an output that looks like a noisy photograph rather than a cartoon.
* **Limitation:** The algorithm lacks auto-scaling; parameters must be manually fine-tuned depending on the input image's size and characteristics to achieve optimal results.

### 2. Vulnerability to Complex Textures and Lighting
* **Issue:** `adaptiveThreshold` extracts lines based purely on local contrast. Consequently, it often mistakenly identifies harsh shadows, foliage, brick walls, or intricate clothing patterns (like plaid) as outline sketches.
* **Limitation:** When the background or texture is complex, the extracted lines become fragmented and messy. It struggles to create the "broad, solid color regions" desired for a clean cartoon look, which is the primary cause of poor outputs.

### 3. Lack of Semantic Understanding
* **Issue:** The algorithm does not understand the *context* or *meaning* of the objects in the image (e.g., it cannot distinguish a human face from a textured wall). 
* **Limitation:** True animation selectively preserves crucial features (like eyes and facial expressions) while intentionally omitting minor details (like skin blemishes or minor clothing wrinkles). This pure computer vision approach cannot make these semantic choices, sometimes blurring away important facial features while unnecessarily highlighting unwanted background textures.

---
### Performance Bottleneck (High Computational Cost)
* **Issue:** `cv2.bilateralFilter` is one of the most computationally expensive filters in OpenCV because it calculates both spatial distance and color variance simultaneously to preserve edges.
* **Limitation:** While looping this heavy filter 5 times is perfectly fine for static image rendering, applying this exact pipeline to high-resolution, real-time video streams (e.g., 30 FPS webcam footage) will cause severe frame drops and heavy CPU load.

---
**💡 Conclusion:** Because of these limitations, deep learning models (like GANs) are often preferred for advanced Image-to-Image translation today. However, this pure CV approach remains highly valuable as it requires **no training data, consumes less memory, and allows for intuitive, explicit parameter control.**

---

## To-Do (Future Improvements)
- [ ] Integrate real-time webcam/CCTV stream support for the cartoon filter.
- [ ] Add trackbars to the viewer for dynamic, real-time tuning of filter parameters (e.g., blur size, saturation multiplier).
- [ ] Implement a save feature to capture and export the stacked comparison images.
- [ ] Make other Algorithm and compare with them