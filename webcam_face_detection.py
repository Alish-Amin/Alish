import cv2
import os

print("=== Веб-камера арқылы беттерді анықтау ===")
print("Тоқтату үшін 'q' пернесін басыңыз")
print()

# -------------------------------------------------------------------
# 1. Cascade файлын дұрыс жүктеу
# -------------------------------------------------------------------

# Локальды папкадағы файлды тексеру
cascade_file = "haarcascade_frontalface_default.xml"

# Егер локальды файл бар болса, соны қолдану
if os.path.exists(cascade_file):
    print(f"Локальды cascade файлы табылды: {cascade_file}")
    face_cascade = cv2.CascadeClassifier(cascade_file)
else:
    # Локальды файл жоқ болса, интернеттен жүктеп алу керек
    print("Локальды cascade файлы табылмады!")
    print("Файлды жүктеп алу үшін терминалға мынаны жазыңыз:")
    print(
        'curl -o haarcascade_frontalface_default.xml https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml')
    exit()

# Жүктелгенін тексеру
if face_cascade.empty():
    print("ҚАТЕ: Cascade файлы жүктелмеді!")
    print(f"Файл жолы: {cascade_file}")
    exit()

print("✅ Cascade файлы сәтті жүктелді!")

# -------------------------------------------------------------------
# 2. Веб-камераны ашу
# -------------------------------------------------------------------

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ҚАТЕ: Веб-камера ашылмады!")
    print("Тексеріңіз: веб-камера қосылған ба?")
    exit()

print("✅ Веб-камера сәтті қосылды!")
print("🎯 Камераға қараңыз...")
print()

# -------------------------------------------------------------------
# 3. Негізгі цикл
# -------------------------------------------------------------------

frame_count = 0

while True:
    # Кадрды оқу
    ret, frame = cap.read()

    if not ret:
        print("Қате: Кадр алынбады!")
        break

    frame_count += 1

    # Сұр түске келтіру
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Беттерді анықтау
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50))

    # Әр бетті жасыл төртбұрышпен қоршау
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
        cv2.putText(frame, "FACE", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    # Бет санын көрсету
    cv2.putText(frame, f"Faces: {len(faces)}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

    # Басқару пернелерін көрсету
    h, w = frame.shape[:2]
    cv2.putText(frame, "Press 'q' to quit", (10, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    # Нәтижені көрсету
    cv2.imshow('Face Detection - Webcam', frame)

    # 'q' пернесі басылса - шығу
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("\n🔴 Бағдарлама тоқтатылды!")
        break

# -------------------------------------------------------------------
# 4. Ресурстарды босату
# -------------------------------------------------------------------

cap.release()
cv2.destroyAllWindows()

print(f"\n📊 Өңделген кадрлар саны: {frame_count}")
print("✅ Бағдарлама аяқталды!")