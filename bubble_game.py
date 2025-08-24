import cv2
import mediapipe as mp
import random
import time
import math
import pygame

# Initialize sound
pygame.mixer.init()
pop_sound = pygame.mixer.Sound("pop.wav")  # place a pop.wav in same folder
sound_on = True

# Mediapipe hand tracking
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# Webcam
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Bubble list (x, y, radius, color)
bubbles = []

# Game variables
spawn_interval = 2.0   # seconds between new bubbles
last_spawn_time = time.time()
bubble_growth_rate = 0.95  # spawn interval multiplier (faster over time)
game_over = False
score = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror image
    h, w, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    # Track finger
    finger_x, finger_y = None, None
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            # Index finger tip = landmark 8
            lm = handLms.landmark[8]
            finger_x, finger_y = int(lm.x * w), int(lm.y * h)
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

    # Spawn new bubble
    if time.time() - last_spawn_time > spawn_interval and not game_over:
        bx, by = random.randint(50, w - 50), random.randint(50, h - 50)
        br = random.randint(40, 60)  # bigger bubbles
        bubbles.append([bx, by, br])
        last_spawn_time = time.time()
        spawn_interval *= bubble_growth_rate  # increase speed gradually

    # Draw and check bubbles
    total_area = 0
    for bubble in bubbles[:]:
        bx, by, br = bubble
        cv2.circle(frame, (bx, by), br, (255, 0, 255), -1)
        total_area += math.pi * br * br

        if finger_x and finger_y:
            dist = math.hypot(finger_x - bx, finger_y - by)
            if dist < br:  # finger inside bubble
                bubbles.remove(bubble)  # pop
                pop_sound.play()

    # Check game over (60% screen filled)
    if total_area > 0.6 * (w * h):
        game_over = True
        cv2.putText(frame, "GAME OVER!", (100, 200), cv2.FONT_HERSHEY_SIMPLEX,
                    3, (0, 0, 255), 5)

    # Draw finger pointer
    if finger_x and finger_y:
        cv2.circle(frame, (finger_x, finger_y), 10, (0, 255, 0), -1)

    cv2.imshow("Bubble Pop Game", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
