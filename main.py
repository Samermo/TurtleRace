
# import necessary liberaries & Classes
from turtle import Turtle, Screen
from random import randint

# create main instances
screen = Screen()

# adjust screen setup
screen.setup(width=500,height=400)

# create main variables
is_race_on = False     # to launch while loop or stop
user_bet = screen.textinput(title="Make your bet", prompt="which turtle will the race? Enter a color: ")    # let user choosing his favourite racer.
colors = ["red", 'orange','green' ,'yellow', 'blue', 'purple']  # colors of racers
y_positions = [-70, -40, -10, 20, 50, 80]   # position of starting race
all_turtles = []  # list contains all racers

# racers initialization
for turtle_index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x= -230, y=y_positions[turtle_index])
    all_turtles.append(new_turtle)

# Launch while loop
if user_bet:
    is_race_on = True

while is_race_on:
    
    # make one racer being winner.
    for turtle in all_turtles:
        if turtle.xcor() > 230:  # check its position
            is_race_on = False
            winning_color = turtle.pencolor() # turtle's fill color
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lose! The {winning_color} turtle is the winner!")

        rand_distance = randint(0, 10)
        turtle.forward(rand_distance)



screen.exitonclick()