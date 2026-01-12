import cv2
import os

SAVE_DIR = "dataset/images/raw"  # tạm lưu ảnh thô
os.makedirs(SAVE_DIR, exist_ok=True)

cap = cv2.VideoCapture(1)  # camera 1 (sửa index nếu cần)

i = 0
while True:
    ret, frame = cap.read()
    if not ret:
        print("Không đọc được camera")
        break

    cv2.putText(frame, "Nhan S de LUU anh, Q de THOAT",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    cv2.imshow("Capture", frame)

    key = cv2.waitKey(1) & 0xFF
    if key in (ord('s'), ord('S')):
        filename = os.path.join(SAVE_DIR, f"img_{i:04d}.jpg")
        cv2.imwrite(filename, frame)
        print("Da luu:", filename)
        i += 1
    elif key in (ord('q'), ord('Q')):
        break

cap.release()
cv2.destroyAllWindows()
