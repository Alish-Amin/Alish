import cv2
import os


def detect_faces_in_video(video_path="sample.mp4"):
    """
    Видеофайлдан беттерді анықтау
    """
    # Cascade файлын жүктеу
    cascade_path = "haarcascade_frontalface_default.xml"

    # Егер локальды файл жоқ болса, OpenCV-нің ішкі файлын қолдану
    if not os.path.exists(cascade_path):
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'

    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        print("Қате: Cascade файлы жүктелмеді!")
        return

    # Видеофайлды ашу
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Қате: {video_path} файлын ашу мүмкін емес!")
        print("Тексеріңіз: файл бар ма? Аты дұрыс па?")
        return

    # Видео параметрлерін алу
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    print(f"=== Видеодағы беттерді анықтау ===")
    print(f"Видео файлы: {video_path}")
    print(f"FPS: {fps}")
    print(f"Жалпы кадрлар саны: {total_frames}")
    print("Тоқтату үшін 'q' пернесін басыңыз\n")

    frame_count = 0
    face_count_total = 0

    while True:
        # Кадрды оқу
        ret, frame = cap.read()

        if not ret:
            print("\nВидео аяқталды!")
            break

        frame_count += 1

        # Кадрды сұр түске келтіру
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Беттерді анықтау
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50))

        # Әр бетті тіктөртбұрышпен қоршау
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 3)
            cv2.putText(frame, "Face", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

        # Кадрдағы бет санын көрсету
        current_faces = len(faces)
        face_count_total += current_faces
        cv2.putText(frame, f"Faces: {current_faces}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Frame: {frame_count}/{total_frames}", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0),
                    2)

        # Нәтижені көрсету
        cv2.imshow("Face Detection - Video", frame)

        # 'q' пернесі басылса - шығу
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\nҚолмен тоқтатылды!")
            break

    # Қорытынды статистика
    print(f"\n=== Қорытынды ===")
    print(f"Өңделген кадрлар саны: {frame_count}")
    print(f"Барлығы табылған беттер: {face_count_total}")
    print(f"Орташа бір кадрдағы бет саны: {face_count_total / frame_count:.2f}")

    # Ресурстарды босату
    cap.release()
    cv2.destroyAllWindows()


def detect_faces_in_webcam():
    """
    Веб-камерадан нақты уақытта беттерді анықтау
    """
    # Cascade файлын жүктеу
    cascade_path = "haarcascade_frontalface_default.xml"
    if not os.path.exists(cascade_path):
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'

    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        print("Қате: Cascade файлы жүктелмеді!")
        return

    # Веб-камераны ашу
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Қате: Веб-камера ашылмады!")
        print("Тексеріңіз: веб-камера қосылған ба? Драйверлер орнатылған ба?")
        return

    print("=== Веб-камера арқылы беттерді анықтау ===")
    print("Тоқтату үшін 'q' пернесін басыңыз\n")

    frame_count = 0

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Қате: Кадр алынбады!")
            break

        frame_count += 1

        # Кадрды сұр түске келтіру
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Беттерді анықтау
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50))

        # Әр бетті тіктөртбұрышпен қоршау
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
            cv2.putText(frame, "Face", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        # Ақпарат көрсету
        cv2.putText(frame, f"Faces: {len(faces)}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
        cv2.putText(frame, "Press 'q' to quit", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

        # Нәтижені көрсету
        cv2.imshow("Face Detection - Webcam", frame)

        # 'q' пернесі басылса - шығу
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\nТоқтатылды!")
            break

    # Статистика
    print(f"\nӨңделген кадрлар саны: {frame_count}")

    # Ресурстарды босату
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    print("=== №2 Тапсырма: Видеодағы және веб-камерадағы беттерді анықтау ===\n")

    print("1 - Видеофайлдан анықтау (sample.mp4)")
    print("2 - Веб-камерадан нақты уақытта анықтау")

    choice = input("\nТаңдауыңыз (1 немесе 2): ").strip()

    if choice == "1":
        # Видеофайлдан анықтау
        video_file = "sample.mp4"
        if not os.path.exists(video_file):
            print(f"\n'{video_file}' файлы табылмады!")
            print("Жұмыс папкаңызға sample.mp4 файлын салыңыз.")
        else:
            detect_faces_in_video(video_file)
    elif choice == "2":
        # Веб-камерадан анықтау
        detect_faces_in_webcam()
    else:
        print("Қате таңдау! 1 немесе 2 енгізіңіз.")