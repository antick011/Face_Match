# 🎯 Face Recognition System using OpenCV, dlib, and DeepFace

This is a Python-based Face Recognition System that uses:
- OpenCV for image capture
- dlib and face_recognition for face encoding
- DeepFace for high-accuracy face verification

---

## 📦 Features

- Capture image from webcam and save it  
- Match face using DeepFace (VGG-Face model)  
- Real-time feedback on match status  
- Environment-configurable image path  
- Clean and minimal CLI interface  

---

## 🛠️ Dependencies

All dependencies are listed in `requirements.txt`. Major libraries used:

- `opencv-python`
- `face-recognition`
- `dlib` *(wheel file included locally)*
- `deepface`
- `Flask` (optional web usage)
- `python-dotenv`
- `pandas`, `numpy`, `pillow`, `six`, `tzdata`

---

## 🔧 System Requirements

Before installing dependencies, make sure these system-level requirements are fulfilled:

### ✅ 1. Python 3.10
Ensure you have **Python 3.10 (64-bit)** installed.

```bash
python --version
```

If not, download from: [https://www.python.org/downloads/release/python-3100/](https://www.python.org/downloads/release/python-3100/)

---

### ✅ 2. Visual C++ Build Tools

Required for compiling C/C++ based Python modules like `dlib`.

**🔗 Download**: [https://visualstudio.microsoft.com/visual-cpp-build-tools/](https://visualstudio.microsoft.com/visual-cpp-build-tools/)

#### 📥 During installation:
- Choose **"Desktop development with C++"**
- Ensure the following components are selected:
  - MSVC v143 (latest)
  - Windows 10 or 11 SDK
  - C++ CMake tools for Windows

After installation, **restart your system**.

---

### ✅ 3. CMake

CMake is required to build some deep dependencies like `dlib`.

**🔗 Download**: [https://cmake.org/download/](https://cmake.org/download/)

✅ Add `cmake` to your system `PATH` during installation.

---

## 📁 Project Structure

```
IP_Project/
├── .env
├── capture_image.py
├── match_faces.py
├── requirements.txt
├── dlib/
│   └── dlib-19.22.99-cp310-cp310-win_amd64.whl
└── images/
    ├── captured.jpg
    └── saved.jpg
```

---

## 📦 Installation Guide

1️⃣ Clone the repository or download the project folder.

2️⃣ Navigate into the folder:

```bash
cd E:\antick\Projects\IP_Project
```

3️⃣ Create a virtual environment:

```bash
python -m venv .venv
```

4️⃣ Activate the virtual environment:

**For PowerShell**:
```bash
.venv\Scripts\Activate.ps1
```

If you get execution policy errors:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

5️⃣ Install the dependencies:

```bash
pip install -r requirements.txt
```

✅ This will automatically install `dlib` from the local wheel:
```
dlib/dlib-19.22.99-cp310-cp310-win_amd64.whl
```

---

## 🧪 Usage

### 📸 Capture Image

```bash
python capture_image.py
```

Instructions:
- Press `c` to capture an image
- Press `q` to quit

Captured image will be saved in `images/captured.jpg`.

---

### 🧍 Face Matching

Ensure `saved.jpg` is already placed in `images/` as the base image to compare against.

Then run:

```bash
python match_faces.py
```

It will output whether the captured image matches the saved one or not.

---

## 🌐 Environment Configuration (`.env`)

You can override the default image folder by creating a `.env` file:

```
IMAGE_DIR=images
```

---

## 📝 Notes

- This project uses DeepFace’s **VGG-Face** model by default. You can change the model to `Facenet`, `ArcFace`, `Dlib`, etc., inside `match_faces.py`.
- All images must be of clear faces in a well-lit environment for best results.
- If webcam fails to initialize in OpenCV, try `cv2.CAP_DSHOW` mode.

---

## 🙋 Support

If `cv2`, `dlib`, or `face_recognition` show missing module errors after install:

1. Ensure you’re using the **virtual environment**.
2. Try re-installing the packages manually:

```bash
pip install opencv-python face-recognition
pip install ./dlib/dlib-19.22.99-cp310-cp310-win_amd64.whl
```

---

## ✅ Final Tip

Use Python 3.10 and the correct `.whl` file for your OS and Python version.  
If you switch Python versions, download the matching `.whl` from:

📎 [https://www.lfd.uci.edu/~gohlke/pythonlibs/#dlib](https://www.lfd.uci.edu/~gohlke/pythonlibs/#dlib)

---
