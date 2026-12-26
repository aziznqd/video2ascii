# 🎬 Video2ASCII

> 🚀 Turn ordinary videos into real-time ASCII animations directly in your terminal!

**Video2ASCII** is a Python project that converts video files into ASCII animations by processing individual video frames, analyzing pixel brightness, and mapping brightness values to text characters.

Instead of displaying a traditional video, the program recreates every frame using a gradient of 9 characters (` .:-=+*#%`), creating an animated ASCII representation of the original video directly in the terminal.

## ⚙️ How It Works

The conversion process consists of 7 steps:

1. 📂 **Video Loading** — OpenCV (`cv2`) loads the video file and provides access to its individual frames.

2. 🎞️ **Frame Extraction** — The program reads the video frame by frame, extracting each image sequentially.

3. 📏 **Frame Resizing** — Each frame is resized to 1/8 of its original width and height to make it fit better inside the terminal.

4. 🎨 **Color Conversion** — OpenCV converts frames from BGR to RGB format to ensure consistent color-channel interpretation.

5. 💡 **Brightness Calculation** — Each pixel's brightness is calculated using a weighted grayscale formula:

   \[
   B = 0.299R + 0.587G + 0.114B
   \]

   This accounts for the human eye's different sensitivity to red, green, and blue.

6. 🔤 **Character Mapping** — Every brightness value is mapped to one of the 9 characters in the ASCII gradient. Darker pixels receive denser characters, while brighter pixels receive lighter ones.

7. 🖥️ **Terminal Animation** — The previous frame is cleared, and the newly generated ASCII frame is printed. A time delay based on the video's original FPS helps maintain playback speed.

## 📚 Libraries Used

| Library | Purpose |
|---|---|
| **OpenCV (cv2)** 🎥 | Loading video files, extracting frames, resizing images, and converting color spaces. |
| **NumPy** 🔢 | Processing pixel arrays and calculating weighted brightness values. |
| **OS** 💻 | Clearing the terminal between frames to create the animation effect. |
| **Time** ⏱️ | Controlling frame playback timing using the video's FPS. |

## 🛠️ Technologies & Concepts

- 🐍 Python
- 🎥 Video Processing
- 🖼️ Image Processing
- 🔢 NumPy Arrays
- 💡 Pixel Brightness Analysis
- 🎨 Grayscale Conversion
- 🔤 ASCII Character Mapping
- 🎞️ Frame-by-Frame Processing
- ⏱️ FPS & Playback Timing
- 🖥️ Terminal Animation

## 🎛️ Configuration

The project has several configurable parameters:

- `symbols = " .:-=+*#%"` — Defines the 9-character brightness gradient.
- `square_size = 1` — Determines the pixel region used for brightness calculations. A value of 1 means each pixel is processed individually.
- `width / 8` and `height / 8` — Reduce the original video resolution to make the ASCII output more manageable in the terminal.
- `delay = 1 / fps` — Calculates the time between frames to maintain the original video's playback speed.

## 🎯 Project Goal

I developed this project to explore video processing and understand how continuous visual content can be represented using text characters.

Unlike Image2ASCII, which processes a single image, Video2ASCII handles an entire video by extracting, processing, and displaying frames sequentially.

I implemented the conversion logic myself, combining OpenCV and NumPy to handle frame extraction, pixel manipulation, brightness calculations, character mapping, and playback timing.

**The idea was to take something as complex as a moving video and recreate it using nothing but pixels, mathematics, and text characters.** 🔥

---

⭐ If you find this project interesting, feel free to explore the code!
