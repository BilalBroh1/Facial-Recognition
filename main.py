import threading
import cv2
import traceback

from deepface import DeepFace

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

counter = 0

face_match = False
checking_face = False

reference_img = cv2.imread("reference.jpg")

def check_face(frame):
    global face_match, checking_face

    try:
        frame = frame.copy()

        result = DeepFace.verify(img1_path=frame, img2_path=reference_img.copy(), detector_backend="opencv", enforce_detection=False)

        face_match = result["verified"]

        print("Verified:", result["verified"], "Distance:", result["distance"], "Threshold:", result["threshold"])

    except Exception:
        traceback.print_exc()
        face_match = False

    finally:
        checking_face = False

while True:

    ret, frame = cap.read()

    if ret:
        if counter % 15 == 0 and not checking_face:
            checking_face = True

            threading.Thread(target=check_face, args=(frame.copy(),), daemon=True).start()

        counter += 1

        if face_match:
            cv2.putText(frame, "Bilal!", (20, 450), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
        else:
            cv2.putText(frame, "Waiting for Bilal", (20, 450), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)

        cv2.imshow("video", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q") or key == 27:
        break

cap.release()
cv2.destroyAllWindows()