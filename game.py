import random
import time

from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?

    name = input('name')
    role = input ('role')
    
    print_dramatic_text('Manage a cafe !')
    print('Your name is ' + name + ' and your role is ' + role + '.')
    

    input('Press Enter to roll a d6. You will pick your item to make!')
    roll = random.randint(1, 6)
    draw_d6(roll)

    print('Okay, time to make a latte!' )
    money = 0

    response = input ('first, you need to know how to make a latte. what are you adding first to the coffee?')
    if response.lower() == 'milk':
        money += 1
        print_dramatic_text('correct!') 
    else:
        print_dramatic_text('sorry ... that is not correct.')

    response = input ('next, you need to serve a costumer. They got a coffee and a croissant which was two dollars plus three. What was their total?')
    if response.lower() == 'five':
        money += 5
        print_dramatic_text('correct!')
    else: 
        print_dramatic_text ('sorry, that is not correct.')

    response = input ('Uh oh, there is an angry customer claiming you gave them the wrong order. Will you apologize and refund them or tell them to go away?')
    if response.lower() == 'apologize and refund them':
        money += 3
        print_dramatic_text ('Good! They calmed down and accepted the apology.')
    else: 
        print_dramatic_text('Yikes, they threw the drink in your face and you got soaked!')

    input ('Time to bake some cinnamon rolls. Press enter to bake. Your roll depends on if you burn them or not!')
    roll = random.randint(1, 6)
    draw_d6(roll)
    if roll == (1,3):
        print_dramatic_text('Great! Baked to perfection.')
    else:
        print_dramatic_text('Uh oh, you burned them...')

    print_dramatic_text('That was a great day! Your customers are satisfied and there were minimal complaints.')
   
    print_dramatic_text('Thanks for playing!')
    

    