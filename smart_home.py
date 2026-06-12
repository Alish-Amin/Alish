import cv2
import os


def register_owner_face(owner_image_path="phography.jpg.webp   "):
    # Файлдың бар екенін тексеру
    if not os.path.exists(owner_image_path):
        print(f"Үй иесінің суреті {owner_image_path} табылмады!")
        print(f"Ағымдағы папка: {os.getcwd()}")
        return None

    # Суретті оқу
    img = cv2.imread(owner_image_path)
    if img is None:
        print(f"Суретті оқу мүмкін емес: {owner_image_path}")
        return None

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Локальды cascade файлын қолдану (жүктеп салған)
    cascade_path = "haarcascade_frontalface_default.xml"

    if not os.path.exists(cascade_path):
        print(f"ҚАТЕ: {cascade_path} файлы табылмады!")
        print("Файлды мына сілтемеден жүктеп, ағымдағы папкаға салыңыз:")
        print(
            "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml")
        return None

    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        print("Қате: Cascade файлы жүктелмеді!")
        return None

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50))

    if len(faces) == 0:
        print("Үй иесінің суретінен ешбір бет табылмады!")
        return None

    owner_face = faces[0]
    print(f"Үй иесінің беті тіркелді: {owner_face}")
    return owner_face


def unlock_door():
    print("🔓 ЕСІК АШЫЛДЫ! Қош келдіңіз, үй иесі!")


def detect_face_in_photo(image_path="photo.jpg.webp", owner_face=None):
    if not os.path.exists(image_path):
        print(f"Сурет {image_path} табылмады!")
        return

    img = cv2.imread(image_path)
    if img is None:
        print(f"Суретті оқу мүмкін емес: {image_path}")
        return

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    cascade_path = "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        print("Қате: Cascade файлы жүктелмеді!")
        return

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50))

    print(f"Барлығы {len(faces)} бет табылды")
    door_opened = False

    for (x, y, w, h) in faces:
        color = (255, 0, 0)
        label = "Guest"

        if owner_face is not None:
            (ox, oy, ow, oh) = owner_face
            if abs(x - ox) < 100 and abs(y - oy) < 100:
                color = (0, 255, 0)
                label = "OWNER"
                if not door_opened:
                    unlock_door()
                    door_opened = True

        cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)
        cv2.putText(img, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    cv2.imshow("Smart Home - Face Detection", img)
    print("Суретті жабу үшін кез келген пернені басыңыз...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    print("=== Смарт-үй жүйесі: Бет арқылы есікті ашу ===")
    print(f"OpenCV нұсқасы: {cv2.__version__}")

    print(f"Ағымдағы папка: {os.getcwd()}")
    print(f"Папкадағы файлдар:", os.listdir())

    # Үй иесін тіркеу
    owner = register_owner_face("phography.jpg.webp  ")

    # Есік алдындағы адамды тексеру (ФАЙЛ АТЫН ДҰРЫС ЖАЗЫҢЫЗ)
    if owner is not None:
        detect_face_in_photo("photo.jpg.webp ", owner)  # ← мына жолды тексеріңіз