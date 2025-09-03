import cv2
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get image directory from .env or default to "images"
IMAGE_DIR = os.getenv("IMAGE_DIR", "images")

# Ensure the directory exists
os.makedirs(IMAGE_DIR, exist_ok=True)

def capture_image(filename="captured.jpg"):
    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # Better compatibility for Windows
    if not cam.isOpened():
        print("❌ Cannot access camera.")
        return

    print("📸 Press 'c' to capture image or 'q' to quit.")
    while True:
        ret, frame = cam.read()
        if not ret:
            print("❌ Failed to grab frame.")
            break

        cv2.imshow("Camera - Press 'c' to Capture | 'q' to Quit", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('c'):
            filepath = os.path.join(IMAGE_DIR, filename)
            cv2.imwrite(filepath, frame)
            print(f"✅ Image saved to: {filepath}")
            break
        elif key == ord('q'):
            print("❌ Quit without capturing.")
            break

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    capture_image()
