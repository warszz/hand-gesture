import cv2
import mediapipe as mp
import pygame


pygame.mixer.init()

def play_audio(file):
    pygame.mixer.music.load(file)
    pygame.mixer.music.play()


gestures = {
    "thumbs_up": ("hello all", "bagus.wav"),
    "open_palm": ("my name is hasniya tsalisani ashofi", "nama.wav"),
    "fist": ("i'm from Karawang", "karawang.wav"),
    "victory": ("i am an informatic engineering student ", "mahasiswa.wav"),
    "point": ("see u", "salam.wav")
}


mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

gesture_active = None

def finger_status(hand_landmarks):
    lm = hand_landmarks.landmark
    status = {}
    status["thumb"] = 1 if lm[4].x < lm[3].x else 0
    status["index"] = 1 if lm[8].y < lm[6].y else 0
    status["middle"] = 1 if lm[12].y < lm[10].y else 0
    status["ring"] = 1 if lm[16].y < lm[14].y else 0
    status["pinky"] = 1 if lm[20].y < lm[18].y else 0
    return status

def detect_gesture(hand_landmarks):
    fingers = finger_status(hand_landmarks)
    if fingers["thumb"] == 1 and all(fingers[f] == 0 for f in ["index", "middle", "ring", "pinky"]):
        return "thumbs_up"
    if all(v == 1 for v in fingers.values()):
        return "open_palm"
    if all(v == 0 for v in fingers.values()):
        return "fist"
    if fingers["index"] == 1 and fingers["middle"] == 1 and fingers["ring"] == 0 and fingers["pinky"] == 0:
        return "victory"
    if fingers["index"] == 1 and all(fingers[f] == 0 for f in ["middle", "ring", "pinky", "thumb"]):
        return "point"
    return None

with mp_hands.Hands(min_detection_confidence=0.7,
                    min_tracking_confidence=0.7) as hands:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        detected = None
        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                detected = detect_gesture(hand_landmarks)

        if detected and detected != gesture_active:
            if detected in gestures:
                text, file = gestures[detected]
                cv2.putText(frame, text, (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                play_audio(file)  # langsung play, no delay
                gesture_active = detected

        if not detected:
            gesture_active = None

        cv2.imshow("Hand Gesture Fast Voice", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()
