# Facial Recognition

A simple real-time facial recognition project built with Python, OpenCV, and DeepFace.

The program opens your webcam and compares your face with `reference.jpg`.

## Files

```text
Facial-Recognition/
├── main.py
├── reference.jpg
├── requirements.txt
└── README.md
```

## Installation

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
python -m pip install -r requirements.txt
```

## Run the Program

You can go to line 51 and 53, and change my name to your name or whatever you want the onscreen message to say

```powershell
python main.py
```

The first run may download a large DeepFace model. This is normal.

Click the camera window and press `Q` or `Esc` to close the program.

## Requirements

Your `requirements.txt` should contain:

```text
deepface==0.0.100
opencv-python==4.11.0.86
tensorflow==2.21.0
tf_keras==2.21.0
```