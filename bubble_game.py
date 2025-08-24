import cv2
import mediapipe as mp
import random
import time
import math
import pygame

# Initialize sound
pygame.mixer.init()
pop_sound = pygame.mixer.Sound("pop.wav")  # place a pop.wav in same folder
game_over_sound = pygame.mixer.Sound("game-over.wav")  # place a game_over.wav in same folder
sound_on = True

# Mediapipe hand tracking
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1, 
    min_detection_confidence=0.8,  # Increase detection confidence
    min_tracking_confidence=0.8   # Increase tracking confidence
)

# Webcam
cap = cv2.VideoCapture(0)
# cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
# cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Bubble list (x, y, radius, color)
bubbles = []

# Game variables
spawn_interval = 2.0   # seconds between new bubbles
last_spawn_time = time.time()
bubble_growth_rate = 0.95  # spawn interval multiplier (faster over time)
game_over = False
score = 0
screen_fill = 0.8 # 80% screen fill to end game
game_over_sound_played = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # Mirror image
    h, w, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    # Track finger
    finger_x, finger_y = None, None
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            lm = handLms.landmark[8]  # Index finger tip
            finger_x, finger_y = int(lm.x * w), int(lm.y * h)
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

    # Game logic only if not game over
    if not game_over:
        # Spawn new bubble
        if time.time() - last_spawn_time > spawn_interval:
            bx = random.randint(60, w - 60)
            by = random.randint(60, int(h * 0.7))  # Avoid bottom 30%
            br = random.randint(40, 60)
            color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
            bubbles.append([bx, by, br, color])
            last_spawn_time = time.time()
            spawn_interval *= bubble_growth_rate

        # Draw and check bubbles
        total_area = 0
        for bubble in bubbles[:]:
            bx, by, br, color = bubble
            for i in range(br, 0, -2):  # Gradient shading for 3D effect
                alpha = i / br
                shade_color = (
                    int(color[0] * alpha),
                    int(color[1] * alpha),
                    int(color[2] * alpha),
                )
                cv2.circle(frame, (bx, by), i, shade_color, -1)

            # Add shiny highlight
            highlight_center = (bx - int(br * 0.3), by - int(br * 0.3))
            cv2.circle(frame, highlight_center, int(br * 0.2), (255, 255, 255), -1)

            total_area += math.pi * br * br

            # Collision check
            if finger_x and finger_y:
                dist = math.hypot(finger_x - bx, finger_y - by)
                if dist < br:
                    bubbles.remove(bubble)
                    score += 1
                    if sound_on:
                        pop_sound.play()

        # Check game over
        if total_area > screen_fill * (w * h):
            game_over = True

    # Game over screen
    if game_over:
        center_x = w // 2
        center_y = h // 2

        if not game_over_sound_played and sound_on:
            game_over_sound.play()
            game_over_sound_played = True  # Set the flag to True after playing the sound

        # Display "GAME OVER!" message
        cv2.putText(frame, "GAME OVER!", (center_x - 200, center_y - 50), cv2.FONT_HERSHEY_SIMPLEX,
                    2.5, (0, 0, 255), 5)        

        # Display final score
        cv2.putText(frame, f"Final Score: {score}", (center_x - 250, center_y + 50), cv2.FONT_HERSHEY_SIMPLEX,
                    1.8, (255, 255, 0), 4)

        # Display "Press 'r' to Restart" message
        cv2.putText(frame, "Press 'r' to Restart", (center_x - 200, center_y + 150), cv2.FONT_HERSHEY_SIMPLEX,
                    1.5, (0, 255, 0), 3)

    # Draw finger pointer
    if finger_x and finger_y:
        cv2.circle(frame, (finger_x, finger_y), 12, (0, 255, 0), -1)

    # Show score
    if not game_over:
        cv2.putText(frame, f"Score: {score}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX,
                    1.5, (0, 0, 0), 3)

    # Display the frame
    cv2.imshow("Bubble Pop Game", frame)

    # Key controls
    key = cv2.waitKey(1) & 0xFF
    if key == ord('m'):  # Toggle mute
        sound_on = not sound_on
    elif key == ord('r') and game_over:  # Restart game
        bubbles = []
        spawn_interval = 2.0
        score = 0
        game_over = False
    elif key == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()