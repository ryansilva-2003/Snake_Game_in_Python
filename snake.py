import random
import tkinter
import shelve

with shelve.open("snake") as db:
    if "record" not in db:
        db["record"] = 0
    record = db["record"]

ROWS = 25
COLS = 25
TILE_SIZE = 25

WINDOW_WIDTH = TILE_SIZE * COLS
WINDOW_HEIGHT = TILE_SIZE * ROWS

class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y


window = tkinter.Tk()
window.title("Snake Game")
window.resizable(False, False)

canvas = tkinter.Canvas(window, bg = "black", width = WINDOW_WIDTH, height = WINDOW_HEIGHT, borderwidth=0, highlightthickness=0)
canvas.pack()
window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

#iniciar o jogo
snake = Tile(5*TILE_SIZE, 5*TILE_SIZE)
food = Tile(10*TILE_SIZE, 10*TILE_SIZE)
snake.body = []
velocityX= 0
velocityY = 0
game_over = False
score = 0


#direção
def mudanca_direcao(e):
    print(e.keysym)

    global velocityX, velocityY, game_over
    if game_over and e.keysym == "r":
        reiniciar_jogo()
        return

    if(game_over):
        return

    if(e.keysym=="w" and velocityY != 1):
        velocityX = 0
        velocityY = -1
    elif(e.keysym=="s" and velocityY != -1):
        velocityX = 0
        velocityY = 1
    elif(e.keysym=="a" and velocityX != 1):
        velocityX = -1
        velocityY = 0
    elif(e.keysym=="d" and velocityX != -1):
        velocityX = 1
        velocityY = 0

def reiniciar_jogo():
    global snake, food, velocityX, velocityY, game_over, score, record
    snake.x = 5 * TILE_SIZE
    snake.y = 5 * TILE_SIZE
    snake.body = []
    food.x = 10 * TILE_SIZE
    food.y = 10 * TILE_SIZE
    velocityX = 0
    velocityY = 0
    score = 0
    game_over = False


#funções
def move():
    global snake, food, snake_body, game_over, score
    if(game_over):
        return

    if(snake.x < 0 or snake.x >= WINDOW_WIDTH or snake.y < 0 or snake.y >= WINDOW_HEIGHT):
        game_over = True
        return

    for tile in snake.body:
        if (snake.x == tile.x and snake.y == tile.y):
            game_over = True
            return

    if(snake.x == food.x and snake.y == food.y):
        snake.body.append(Tile(food.x, food.y))
        food.x = random.randint(0, COLS-1)*TILE_SIZE
        food.y = random.randint(0, ROWS-1)*TILE_SIZE
        score += 1

    #adicionar parte da cobra
    for i in range(len(snake.body)-1, -1, -1):
        tile = snake.body[i]
        if(i == 0):
            tile.x = snake.x
            tile.y = snake.y
        else:
            prev_tile = snake.body[i-1]
            tile.x = prev_tile.x
            tile.y = prev_tile.y

    snake.x += velocityX * TILE_SIZE
    snake.y += velocityY * TILE_SIZE


def draw():
    global snake, food, snake_body, game_over, score, record
    move()
    canvas.delete("all")

#comida
    canvas.create_rectangle(food.x, food.y, food.x + TILE_SIZE, food.y + TILE_SIZE, fill="red")
#cobra
    canvas.create_rectangle(snake.x, snake.y, snake.x + TILE_SIZE, snake.y + TILE_SIZE, fill = "#006400")

    for tile in snake.body:
        canvas.create_rectangle(tile.x, tile.y, tile.x + TILE_SIZE, tile.y + TILE_SIZE, fill = "green")
    canvas.configure(bg="light green")

    if(game_over):
        if score > record:
            record = score
            with shelve.open("snake") as db:
                db["record"] = record

        canvas.create_text(WINDOW_WIDTH/2, WINDOW_HEIGHT/2, font = "Arial", text= f"GAME OVER: {score}", fill = "black")
        canvas.create_text(WINDOW_WIDTH/2, WINDOW_HEIGHT/2 + 40, font = "Arial", text= f"Recorde: {record}", fill = "black")
        canvas.create_text(WINDOW_WIDTH / 2, WINDOW_HEIGHT/2 + 70 , font="Arial", text="Pressione R para reiniciar", fill="black")
    else:
        canvas.create_text(30, 20, font = "Arial", text= f"Score: {score}", fill = "black")
    window.after(120, draw)

draw()

window.bind("<KeyRelease>", mudanca_direcao)
window.mainloop()
