# 🎬 Video2ASCII

Convert video files into animated ASCII art directly in your terminal using Python.

Video2ASCII extracts individual video frames, analyzes pixel brightness, and converts each frame into ASCII characters. By displaying the converted frames sequentially, it recreates the original video as a terminal animation.

## ✨ Features

- 🎥 Load and process video files.
- 🎞️ Extract frames sequentially.
- 📏 Resize frames for terminal display.
- 💡 Calculate weighted pixel brightness.
- 🔤 Convert pixels into ASCII characters.
- ⏱️ Maintain playback speed using the original video FPS.
- 🖥️ Display animated ASCII frames in the terminal.

## 🛠️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/USERNAME/Video2ASCII.git
cd Video2ASCII
```

**2. Install dependencies**

```bash
pip install opencv-python numpy
```

**3. Add your video**

Place your video inside the project directory and name it `video.mp4`, or change the filename in the source code.

**4. Run the project**

```bash
python main.py
```

## ⚙️ Main Code Aspects

| Component | Description |
|---|---|
| `cv2.VideoCapture()` | Opens the video and provides access to its frames. |
| `cap.read()` | Extracts video frames one by one. |
| `cv2.resize()` | Resizes frames to fit the terminal. |
| `cv2.cvtColor()` | Converts frames from BGR to RGB format. |
| Brightness Formula | Calculates weighted brightness using RGB values. |
| `symbols` | Defines the ASCII character gradient. |
| `os.system("clear")` | Clears the terminal before displaying the next frame. |
| `CAP_PROP_FPS` | Retrieves the video's original frame rate. |
| `time.sleep()` | Controls the delay between frames. |

## 💡 Brightness Calculation

Each pixel's brightness is calculated using a weighted RGB formula:

\[
B = 0.299R + 0.587G + 0.114B
\]

This accounts for human visual sensitivity to different color channels.

## 🎛️ Customization

You can modify these parameters to control the output:

```python
symbols = " .:-=+*#%"
square_size = 1

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) / 8)
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) / 8)
```

- **`symbols`:** Changes the character gradient.
- **`square_size`:** Controls the number of pixels processed together.
- **Frame dimensions:** Control the ASCII video's resolution and terminal space usage.
- **FPS delay:** Determines the playback timing.

## 📚 Libraries

- **OpenCV** — Video loading, frame extraction, resizing, and color conversion.
- **NumPy** — Pixel processing and brightness calculations.
- **OS** — Terminal management.
- **Time** — Frame playback timing.

---

⭐ Feel free to explore, experiment, and improve the project!
