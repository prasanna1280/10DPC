import random
import tkinter as tk


CELL_SIZE = 25
GRID_WIDTH = 24
GRID_HEIGHT = 20
BOARD_WIDTH = CELL_SIZE * GRID_WIDTH
BOARD_HEIGHT = CELL_SIZE * GRID_HEIGHT
MOVE_DELAY = 120


class SnakeGame:
	def __init__(self, window):
		self.window = window
		self.window.title("Snake")
		self.window.resizable(False, False)

		self.score_label = tk.Label(window, text="Score: 0", font=("Arial", 16))
		self.score_label.pack(pady=(8, 0))
		self.status_label = tk.Label(
			window,
			text="Arrow keys / WASD to move | P to pause | R to restart",
			font=("Arial", 10),
		)
		self.status_label.pack()

		self.canvas = tk.Canvas(
			window,
			width=BOARD_WIDTH,
			height=BOARD_HEIGHT,
			background="#12181e",
			highlightthickness=0,
		)
		self.canvas.pack(padx=8, pady=8)

		self.window.bind("<KeyPress>", self.handle_key)
		self.restart_button = tk.Button(window, text="Restart", command=self.reset)
		self.restart_button.pack(pady=(0, 8))
		self.reset()

	def reset(self):
		center = (GRID_WIDTH // 2, GRID_HEIGHT // 2)
		self.snake = [center, (center[0] - 1, center[1]), (center[0] - 2, center[1])]
		self.direction = (1, 0)
		self.next_direction = self.direction
		self.food = self.new_food()
		self.score = 0
		self.game_over = False
		self.paused = False
		self.score_label.config(text="Score: 0")
		self.status_label.config(text="Arrow keys / WASD to move | P to pause | R to restart")
		self.draw()
		self.window.after(MOVE_DELAY, self.move)

	def new_food(self):
		empty_cells = [
			(x, y)
			for x in range(GRID_WIDTH)
			for y in range(GRID_HEIGHT)
			if (x, y) not in self.snake
		]
		return random.choice(empty_cells) if empty_cells else None

	def handle_key(self, event):
		key_directions = {
			"Up": (0, -1),
			"w": (0, -1),
			"Down": (0, 1),
			"s": (0, 1),
			"Left": (-1, 0),
			"a": (-1, 0),
			"Right": (1, 0),
			"d": (1, 0),
		}
		key = event.keysym.lower()

		if key == "p" and not self.game_over:
			self.paused = not self.paused
			self.status_label.config(
				text="Paused - press P to continue"
				if self.paused
				else "Arrow keys / WASD to move | P to pause | R to restart"
			)
			return

		if self.game_over:
			if key == "r":
				self.reset()
			elif key in ("q", "escape"):
				self.window.destroy()
			return

		new_direction = key_directions.get(event.keysym)
		if new_direction is None:
			new_direction = key_directions.get(key)
		if new_direction is not None:
			opposite = (-self.direction[0], -self.direction[1])
			if new_direction != opposite:
				self.next_direction = new_direction

	def move(self):
		if self.game_over or self.paused:
			if self.paused:
				self.window.after(MOVE_DELAY, self.move)
			return

		self.direction = self.next_direction
		head_x, head_y = self.snake[0]
		new_head = (head_x + self.direction[0], head_y + self.direction[1])
		eating = new_head == self.food
		body_to_check = self.snake if eating else self.snake[:-1]

		hit_wall = not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT)
		if hit_wall or new_head in body_to_check:
			self.game_over = True
			self.draw()
			return

		self.snake.insert(0, new_head)
		if eating:
			self.score += 1
			self.score_label.config(text=f"Score: {self.score}")
			self.food = self.new_food()
		else:
			self.snake.pop()

		self.draw()
		self.window.after(MOVE_DELAY, self.move)

	def draw(self):
		self.canvas.delete("all")

		for x in range(0, BOARD_WIDTH, CELL_SIZE):
			self.canvas.create_line(x, 0, x, BOARD_HEIGHT, fill="#1d2730")
		for y in range(0, BOARD_HEIGHT, CELL_SIZE):
			self.canvas.create_line(0, y, BOARD_WIDTH, y, fill="#1d2730")

		if self.food is not None:
			food_x, food_y = self.food
			self.draw_cell(food_x, food_y, "#f05a5a", oval=True)

		for index, (x, y) in enumerate(self.snake):
			color = "#58d68d" if index == 0 else "#2ea067"
			self.draw_cell(x, y, color)

		if self.game_over:
			self.canvas.create_rectangle(
				45,
				BOARD_HEIGHT // 2 - 35,
				BOARD_WIDTH - 45,
				BOARD_HEIGHT // 2 + 35,
				fill="#12181e",
				outline="#58d68d",
			)
			self.canvas.create_text(
				BOARD_WIDTH // 2,
				BOARD_HEIGHT // 2 - 10,
				text="Game over",
				fill="white",
				font=("Arial", 20, "bold"),
			)
			self.canvas.create_text(
				BOARD_WIDTH // 2,
				BOARD_HEIGHT // 2 + 18,
				text="Press R to restart or Q to quit",
				fill="white",
				font=("Arial", 12),
			)

	def draw_cell(self, x, y, color, oval=False):
		padding = 2
		left = x * CELL_SIZE + padding
		top = y * CELL_SIZE + padding
		right = (x + 1) * CELL_SIZE - padding
		bottom = (y + 1) * CELL_SIZE - padding
		draw_shape = self.canvas.create_oval if oval else self.canvas.create_rectangle
		draw_shape(left, top, right, bottom, fill=color, outline=color)


def main():
	window = tk.Tk()
	SnakeGame(window)
	window.mainloop()


if __name__ == "__main__":
	main()
