import time
import pgzrun


WIDTH = 800
HEIGHT= 800

moving_box = Rect(0,0,800,80)

timer = Rect(0,0,150,250)

question_box = Rect(0,0,450,100)

skip_box = Rect(0,0,150,60)

answer1 = Rect(0,0,200,120)
answer2 = Rect(0,0,200,120)
answer3 = Rect(0,0,200,120)
answer4 = Rect(0,0,200,120)


question_index=0
question_count=0
questions= []
time_left=0
is_gameover= False


moving_box.move_ip(0,0)

question_box.move_ip(0,90)

timer.move_ip(460,90)

skip_box.move_ip(460,350)

answer1.move_ip(20,200)
answer2.move_ip(230,200)
answer3.move_ip(20,330)
answer4.move_ip(230,330)

answer_boxes = [answer1, answer2, answer3, answer4]

def draw():

    screen.clear()
    screen.blit("bg_univ",(0,0))

    screen.draw.filled_rect(moving_box, "blue")
    screen.draw.filled_rect(question_box, "light blue")
    screen.draw.filled_rect(skip_box, "green")
    screen.draw.filled_rect(timer, "light green")
    marquemessage = "Welcome to QuizMaster..."
    marquemessage = marquemessage + f"Q: {question_index} of {question_count}"
    screen.draw.textbox(marquemessage,moving_box,color="white")
    for i in answer_boxes:
        # print("hi")
        screen.draw.filled_rect(i, "white")
    screen.draw.textbox(questioning[0].strip(), question_box,
                    color="white")
    screen.draw.textbox("skip", skip_box, color="white")
    
    index = 1
    for i in answer_boxes:
        screen.draw.textbox(questioning[index].strip(), i, color="black")
        index=index+1

def on_mouse_down(pos):
    index = 1
    for i in answer_boxes:
        if i.collidepoint(pos):
            if index == int(questioning[5]):
                correct_ans()
            else:
                gameover()
        index = index + 1
    if skip_box.collidepoint(pos):
        skip_question()    

score=0
def correct_ans():
    global score, questioning, time_left, questions
    score = score + 1
    if questions:
        questioning = read_next_question()
        time_left= 10
    else: gameover()    

def gameover():
    global questioning, time_left, is_gameover, score
    time_left=0
    message= f"Game Over. You got {score} questions correct."
    questioning= [message, "-", "-","-","-",5]
    is_gameover=True
def skip_question():
    global time_left, questioning
    if is_gameover==False and questions:
        questioning = read_next_question()
        time_left= 10
    else:
        gameover()





def move_marque():
    moving_box.x = moving_box.x-2
    if moving_box.right < 0:
        moving_box.left = WIDTH

def update():
    move_marque()

location = r"C:\\Users\\iagom\Downloads\\Python Game Developer\\quizmaster\\questions.txt"
def read_questions():
    global question_count, questions
    q_file=open(location, "r")
    for i in q_file:
        questions.append(i)
        question_count = question_count + 1
    # print(questions)
    q_file.close()

def read_next_question():
    global question_index
    question_index = question_index+1
    return questions.pop(0).split(",")



read_questions()
questioning = read_next_question()

pgzrun.go()










