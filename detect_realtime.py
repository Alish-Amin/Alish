import cv2
import os

print("=" * 50)
print("=== №3 Тапсырма: Веб-камера арқылы нақты уақытта беттерді анықтау ===")
print("=" * 50)

# Алдымен локальды файлды іздеу
cascade_path = "haarcascade_frontalface_default.xml"

# Егер локальды файл жоқ болса, OpenCV ішкі файлын қолдану
if not os.path.exists(cascade_path):
    print("Локальды cascade файлы табылмады, OpenCV ішкі файлы қолданылады...")
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'

# Cascade классификаторын жүктеу
face_cascade = cv2.CascadeClassifier(cascade_path)

# Жүктелгенін тексеру
if face_cascade.empty():
    print("ҚАТЕ: Cascade файлы жүктелмеді!")
    print("Тексеріңіз:")
    print("  - Файл жолы дұрыс па?")
    print("  - Файл зақымдалмаған ба?")
    print(f"  - Ізделген жол: {cascade_path}")
    exit()

print(f"✅ Cascade файлы сәтті жүктелді: {cascade_path}")



# Веб-камераны ашу (0 - негізгі камера)
cap = cv2.VideoCapture(0)

# Веб-камераның ашылғанын тексеру
if not cap.isOpened():
    print("ҚАТЕ: Веб-камера ашылмады!")
    print("Тексеріңіз:")
    print("  1. Веб-камера қосылған ба?")
    print("  2. Драйверлер орнатылған ба?")
    print("  3. Басқа бағдарлама (Zoom, Skype) веб-камераны пайдаланып тұр ма?")
    exit()

print("✅ Веб-камера сәтті қосылды")

# Веб-камера параметрлерін алу
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

print(f"📷 Веб-камера ажыратымдылығы: {frame_width}x{frame_height}")
print(f"⚡ FPS: {fps}")
print()
print("🎯 Камераға қараңыз! Бетіңіз жасыл төртбұрышпен белгіленуі керек.")
print("🟢 'q' пернесін бассаңыз - бағдарламадан шығады")
print("📸 's' пернесін бассаңыз - суретке түсіреді")
print("-" * 50)


frame_count = 0
face_count_total = 0

while True:
    # Кадрды оқу
    ret, frame = cap.read()

    # Кадрдың оқылғанын тексеру
    if not ret:
        print("ҚАТЕ: Кадр алынбады!")
        break

    frame_count += 1

    # Кадрды сұр түске келтіру (бет тану үшін қажет)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Беттерді анықтау
    # scaleFactor - әр қадамда суретті 10% кішірейту
    # minNeighbors - әр нысанның минималды көршілер саны (5 - дәлдік үшін жақсы)
    # minSize - ізделетін нысанның минималды өлшемі
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50))

    # Табылған беттердің саны
    current_faces = len(faces)
    face_count_total += current_faces

    # Әрбір табылған бетті тіктөртбұрышпен қоршау
    for (x, y, w, h) in faces:
        # Жасыл тіктөртбұрыш (BGR форматында: 0,255,0 - жасыл)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)

        # Беттің үстіне "FACE" деген жазу қосу
        cv2.putText(frame, "FACE", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        # Беттің ортасына нүкте қою
        center_x = x + w // 2
        center_y = y + h // 2
        cv2.circle(frame, (center_x, center_y), 3, (0, 255, 0), -1)

    # Экранға ақпараттық мәтінді шығару
    # Қазіргі бет саны
    cv2.putText(frame, f"Faces: {current_faces}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

    # Барлық табылған беттер
    cv2.putText(frame, f"Total faces: {face_count_total}", (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

    # Кадр нөмірі
    cv2.putText(frame, f"Frame: {frame_count}", (10, 90),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

    # Басқару пернелері (терезенің төменгі жағында)
    h, w = frame.shape[:2]
    cv2.putText(frame, "Press 'q' to quit | Press 's' for screenshot",
                (10, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

    # Нәтижені көрсету
    cv2.imshow('Real-Time Face Detection - Smart Home System', frame)

    # Пернелерді өңдеу
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        print("\n🔴 Бағдарлама тоқтатылды!")
        break
    elif key == ord('s'):
        # Суретке түсіру
        screenshot_name = f"screenshot_frame_{frame_count}.jpg"
        cv2.imwrite(screenshot_name, frame)
        print(f"📸 Сурет сақталды: {screenshot_name}")



print("-" * 50)
print("=== ҚОРЫТЫНДЫ ===")
print(f"📊 Өңделген кадрлар саны: {frame_count}")
print(f"👤 Барлығы табылған беттер: {face_count_total}")
if frame_count > 0:
    print(f"📈 Орташа бір кадрдағы бет саны: {face_count_total / frame_count:.2f}")
print("=" * 50)

# Ресурстарды босату
cap.release()
cv2.destroyAllWindows()

print("✅ Бағдарлама аяқталды!")