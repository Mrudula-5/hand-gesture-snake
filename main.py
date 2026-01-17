import cv2
import mediapipe as mp
import time
from snake_game import SnakeGame

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

WIDTH, HEIGHT = 640, 480  
cap = cv2.VideoCapture(0)
cap.set(3, WIDTH)
cap.set(4, HEIGHT)

game = SnakeGame(WIDTH, HEIGHT)
last_move_time = time.time()

if not cap.isOpened():
    print("Cannot open Camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Can't receive frame")
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (WIDTH, HEIGHT)) 
    
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                frame, hand_landmarks, mp_hands.HAND_CONNECTIONS
            )

            index_tip = hand_landmarks.landmark[8]
            ix, iy = int(index_tip.x * WIDTH), int(index_tip.y * HEIGHT)

            cv2.circle(frame, (ix, iy), 10, (255, 0, 0), -1)   

            hx, hy = game.snake[0]

            if ix < hx - 50:
                game.update_direction("LEFT")
            elif ix > hx + 50:
                game.update_direction("RIGHT")
            elif iy < hy - 50:
                game.update_direction("UP")
            elif iy > hy + 50:
                game.update_direction("DOWN")

    if time.time() - last_move_time > 0.35:
        game.move()
        last_move_time = time.time()

    game.draw(frame)

    cv2.imshow("Live Video Snake Game", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()