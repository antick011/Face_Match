from deepface import DeepFace
import os

# Define image paths
KNOWN_IMAGE_PATH = os.path.join("images", "captured.jpg")
CAPTURED_IMAGE_PATH = os.path.join("images", "saved.jpg")

def main():
    print("[INFO] Comparing images using DeepFace...")

    try:
        result = DeepFace.verify(img1_path=KNOWN_IMAGE_PATH,
                                 img2_path=CAPTURED_IMAGE_PATH,
                                 model_name='VGG-Face',  
                                 enforce_detection=True)

        if result["verified"]:
            print("[SUCCESS] Faces match!")
        else:
            print("[FAIL] Faces do not match.")
        print(f"[DETAILS] Distance: {result['distance']}, Threshold: {result['threshold']}")

    except Exception as e:
        print(f"[ERROR] {e}")

if __name__ == "__main__":
    main()
