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
bubble_growth_rate = 0.995  # spawn interval multiplier (faster over time)
game_over = False
score = 0
screen_fill = 0.8 # 80% screen fill to end game

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror image
    # frame = cv2.resize(frame, (1280, 720))  # Resize to fill the game window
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
        # bx, by = random.randint(50, w - 50), random.randint(50, h - 50)
        bx, by = random.randint(60, w - 60), random.randint(60, int(h * 0.8))
        br = random.randint(40, 60)  # bigger bubbles
        color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
        # bubbles.append([bx, by, br])
        bubbles.append([bx, by, br, color])
        last_spawn_time = time.time()
        spawn_interval *= bubble_growth_rate  # increase speed gradually

    # Draw and check bubbles
    total_area = 0
    for bubble in bubbles[:]:
        bx, by, br, colour = bubble
        # # Draw bubble outline (transparent hollow effect)
        # cv2.circle(frame, (bx, by), br, color, 3)

        # # Add 3D shiny effect (highlight)
        # highlight_center = (bx - int(br * 0.3), by - int(br * 0.3))
        # cv2.circle(frame, highlight_center, int(br * 0.2), (255, 255, 255), -1)

           # Simulate 3D effect with gradient shading
        for i in range(br, 0, -2):  # Draw concentric circles
            alpha = i / br  # Calculate transparency factor
            shade_color = (
                int(color[0] * alpha),
                int(color[1] * alpha),
                int(color[2] * alpha),
            )
            cv2.circle(frame, (bx, by), i, shade_color, -1)

        # Add a shiny highlight to enhance the 3D effect
        highlight_center = (bx - int(br * 0.3), by - int(br * 0.3))
        cv2.circle(frame, highlight_center, int(br * 0.2), (255, 255, 255), -1)


        total_area += math.pi * br * br

        # Collision check
        if finger_x and finger_y:
            dist = math.hypot(finger_x - bx, finger_y - by)
            if dist < br:  # finger inside bubble
                bubbles.remove(bubble)  # pop
                score += 1
                if sound_on:
                    pop_sound.play()

    # Check game over (80% screen filled)
    if total_area > screen_fill * (w * h):
        game_over = True
        # cv2.putText(frame, "GAME OVER!", (100, 200), cv2.FONT_HERSHEY_SIMPLEX,3, (0, 0, 255), 5)
        cv2.putText(frame, "GAME OVER!", (200, 200), cv2.FONT_HERSHEY_SIMPLEX,
                    3, (0, 0, 255), 5)
        cv2.putText(frame, f"Final Score: {score}", (250, 300), cv2.FONT_HERSHEY_SIMPLEX,
                    2, (255, 255, 0), 4)
        cv2.putText(frame, "Press 'R' to Restart", (250, 400), cv2.FONT_HERSHEY_SIMPLEX,
                    1.5, (0, 255, 0), 4)

    # Draw finger pointer
    if finger_x and finger_y:
        cv2.circle(frame, (finger_x, finger_y), 12, (0, 255, 0), -1)
    
    # Show score
    if not game_over:
        cv2.putText(frame, f"Score: {score}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX,
                    1.2, (0, 255, 255), 3)

    cv2.imshow("Bubble Pop Game", frame)

    # if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
    # Key controls
    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC to exit
        break
    elif key == ord('m'):  # toggle mute
        sound_on = not sound_on
    elif game_over and key == ord('r'):  # restart
        bubbles = []
        spawn_interval = 2.0
        score = 0
        game_over = False

cap.release()
cv2.destroyAllWindows()
