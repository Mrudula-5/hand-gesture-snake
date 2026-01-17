import cv2
import random
import pygame

pygame.mixer.init()
eat_sound = pygame.mixer.Sound("eat.wav")
game_over_sound = pygame.mixer.Sound("game_over.wav")

class SnakeGame:
    def __init__(self, width=640, height=480): 
        self.w = width
        self.h = height
        self.block = 20
        self.reset()

    def reset(self):
        cx, cy = self.w // 2, self.h // 2
        self.snake = [(cx, cy), (cx - 20, cy), (cx - 40, cy)]
        self.direction = "RIGHT"
        self.food = self._new_food()
        self.score = 0
        self.game_over = False

    def _new_food(self):
        return (
            random.randrange(60, self.w - 60, self.block),
            random.randrange(60, self.h - 60, self.block)
        )

    def update_direction(self, new_dir):
        opposite = {"UP": "DOWN", "DOWN": "UP", "LEFT": "RIGHT", "RIGHT": "LEFT"}
        if new_dir != opposite.get(self.direction):
            self.direction = new_dir

    def move(self):
        if self.game_over:
            return

        x, y = self.snake[0]

        if self.direction == "UP":
            y -= self.block
        elif self.direction == "DOWN":
            y += self.block
        elif self.direction == "LEFT":
            x -= self.block
        elif self.direction == "RIGHT":
            x += self.block

        new_head = (x, y)
        
        if x < 0 or x >= self.w or y < 0 or y >= self.h:
            self.game_over = True
            game_over_sound.play()
            return

        if new_head in self.snake:
            self.game_over = True
            game_over_sound.play()
            return

        self.snake.insert(0, new_head)

        # Eat food 
        if new_head == self.food:
            self.score += 1
            eat_sound.play()
            self.food = self._new_food()
        else:
            self.snake.pop()

    def draw(self, frame):
        # Snake
        for part in self.snake:
            cv2.rectangle(frame, part, (part[0] + self.block, part[1] + self.block), (0, 255, 0), -1)

        # Food
        cv2.rectangle(frame, self.food, (self.food[0] + self.block, self.food[1] + self.block), (0, 0, 255), -1)

        # Score
        cv2.putText(frame, f"Score: {self.score}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2)

        if self.game_over:
            cv2.putText(frame, "GAME OVER", (350, 350), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 4)
           