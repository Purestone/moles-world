# To Childhood, to Nostalgia
# Inspired by https://en.wikipedia.org/wiki/Mole_Manor

# import
from __future__ import annotations
from random import randint
from time import sleep
import sys

# global variables
profile = {}
DECK_SIZE = 5
ELEMENT = {
    -1: 'Fire ',
    0: 'Water',
    1: 'Wood '
}
MAX_MONEY = 4294967295
MAX_HEX = hex(MAX_MONEY).upper()
KNIGHTHOOD = ('squire','bachelor','banneret')
ASCII = {
    # ASCII Generator: https://patorjk.com/software/taag/#p=display&f=RubiFont&t=
    "mole": """          
▗▖  ▗▖ ▗▄▖ ▗▖   ▗▄▄▄▖ ▄▖ ▗▄▄▖    ▗▖ ▗▖ ▗▄▖ ▗▄▄▖ ▗▖   ▗▄▄▄ 
▐▛▚▞▜▌▐▌ ▐▌▐▌   ▐▌     ▌▐▌       ▐▌ ▐▌▐▌ ▐▌▐▌ ▐▌▐▌   ▐▌  █
▐▌  ▐▌▐▌ ▐▌▐▌   ▐▛▀▀▘    ▝▀▚▖    ▐▌ ▐▌▐▌ ▐▌▐▛▀▚▖▐▌   ▐▌  █
▐▌  ▐▌▝▚▄▞▘▐▙▄▄▖▐▙▄▄▖   ▗▄▄▞▘    ▐▙█▟▌▝▚▄▞▘▐▌ ▐▌▐▙▄▄▖▐▙▄▄▀ 
    """,
    "knightcard":"""
▗▖ ▗▖▗▖  ▗▖▗▄▄▄▖ ▗▄▄▖▗▖ ▗▖▗▄▄▄▖     ▗▄▄▖ ▗▄▖ ▗▄▄▖ ▗▄▄▄ 
▐▌▗▞▘▐▛▚▖▐▌  █  ▐▌   ▐▌ ▐▌  █      ▐▌   ▐▌ ▐▌▐▌ ▐▌▐▌  █
▐▛▚▖ ▐▌ ▝▜▌  █  ▐▌▝▜▌▐▛▀▜▌  █      ▐▌   ▐▛▀▜▌▐▛▀▚▖▐▌  █
▐▌ ▐▌▐▌  ▐▌▗▄█▄▖▝▚▄▞▘▐▌ ▐▌  █      ▝▚▄▄▖▐▌ ▐▌▐▌ ▐▌▐▙▄▄▀
    """,
    # [Birds on a fence]https://www.asciiart.eu/buildings-and-places/fences
    "home":"""
    _       _                   _
   ('<     ('<                 >')
   (^)     (^)                 (^)
   |m/|   |\\m|   |\\/|   |\\/|   |m/|   |\\/|
   |  | _ |  | _ |  | _ |  | _ |  | _ |  |
   |  |(@)|  |<.>|  |{o}|  |<.>|  |(@)|  |
 __|__|_|_|__|_|_|__|_|_|__|_|_|__|_|_|__|__
|___::_____::_____::_____::_____::_____::___|
   |  | | |  | | |  | | |  | | |  | | |  | 
   |  |\\|/|  |\\|/|  |\\|/|  |\\|/|  |\\|/|  |
WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW
    """,
    # [by T.L.G]https://www.asciiart.eu/buildings-and-places/castles
    "castle":"""
        |>>>                        |>>>
        |                           |
    _  _|_  _                   _  _|_  _
   | |_| |_| |                 | |_| |_| |
   \\  .      /                 \\ .    .  /
    \\    ,  /                   \\    .  /
     | .   |_   _   _   _   _   _| ,   |
     |    .| |_| |_| |_| |_| |_| |  .  |
     | ,   | .    .     .      . |    .|
     |   . |  .     . .   .  ,   |.    |
   __| .   |.   ,  _______   .   |   , |---~
     |     |  .   /+++++++\\    . | .   |         
     |.    | .    |+++++++| .    |   . |          
  __ |   . |   ,  |+++++++|.  . _|__   |          
~    '--~~__ .    |++++ __|----~    ~`---,         
            ~---__|,--~'                  ~~----__
""",
    # [Small Village by Steven Maddison]https://www.asciiart.eu/buildings-and-places/cities
    "business":"""
  ~         ~~          __
       _T      .,,.    ~--~ ^^
 ^^   // \\                    ~
      ][O]    ^^      ,-~ ~
   /''-I_I         _II____
__/_  /   \\ ______/ ''   /'\\_,__
  | II--'''' \\,--:--..,_/,.-{ },
; '/__\\,.--';|   |[] .-.| O{ _ }
:' |  | []  -|   ''--:.;[,.'\\,/
'  |[]|,.--'' '',   ''-,.    |
  ..    ..-''    ;       ''. '  
""",
    # [Small chapel by Hayley Jane Wakenshaw]https://www.asciiart.eu/buildings-and-places/church
    "church":"""
            +
           /_\\
 ,%%%______|O|
 %%%/_________\\
 `%%| /\\[][][]|%
___||_||______|%&,__
""",
    # [US Army Corps of Engineers]https://www.asciiart.eu/buildings-and-places/castles
    "outpost":"""
   _   _   _                 _   _   _   
  | |_| |_| |   _   _   _   | |_| |_| |  
   \\   _   /   | |_| |_| |   \\   _   /  
    | | | |     \\       /     | | | |    
    | |_| |______|     |______| |_| |    
    |              ___              |    
    |  _    _    (     )    _    _  |    
    | | |  |_|  (       )  |_|  | | |    
    | |_|       |       |       |_| |    
   /            |_______|            \\   
  |___________________________________| 
"""
}

# savepoint and profile
"""
profile = {'money':0, 'profile['knighthood']':0, 'pet':0, 'name': 'name'}
money balance int
profile['knighthood'] = (0:'',1:'squire',2:'bachelor',3:'banneret')
pet: 0 = no pet, 1 = have pet
load profile code = str(profile['knighthood']) +str(pet) + hex(money).upper() + '@' + name
Valid code '3'
"""

def save_code(profile: dict) -> str:
    money = profile['money']
    knighthood = profile['knighthood']
    pet = profile['pet']
    name = profile['name']
    return str(knighthood) +str(pet) + hex(money).upper() + '@' + name

# verify user input load code
# if invalid code: return True
def valid_code(code: str) -> bool:
    if len(code) < 7:
        return False
    # internal function using local variable code
    def valid_money_name() ->bool:
        if code[2:4] != '0X':
            return False
        i = 4 # the index after ('knighthood' + pet + '0X')
        # check money is hex and record index
        while i < len(code): # if money str part longer than MAX_HEX
            if code[i] == '@':
                break
            if not(code[i].isnumeric() or 'A' <= code[i] <= 'F'):
                return False
            i += 1
        # after loop, i is the index of first @ char or couldn't find @
        # didn't reach @
        if i == len(code):
            return False
        # Money more than MAX
        if i - 2 > len(MAX_HEX):
            return False
        # @ reached, index at @, if not last char, name have length, then True
        return i + 1 != len(code)
    # def end
    if not code[0].isnumeric():
        return False
    elif not code[1].isnumeric():
        return False
    elif int(code[0]) not in range(0,5):
        return False
    elif int(code[1]) not in range(0,2):
        return False
    else:
        return valid_money_name()

def load_profile(profile: dict, code: str) -> None:
# This function MODIFY the EXTERNAL var profile dict
    profile['knighthood'] = int(code[0])
    profile['pet'] = int(code[1])
    # find separator between money and name
    i = 4 # the index after (knighthood + pet + '0X')
    while i < len(code):
        if code[i] == '@':
            break
        i += 1
    # before separator money in hex field
    profile['money'] = int(code[2:i],16)
    # after separator name field
    profile['name'] = code[i+1:]

# INPUT input_code only for load_profile
def input_code() -> str:
    while True:
        code = input("\nYour load code: ")
        if code.strip().upper() == "EXIT":
            game_exit()
        elif code == "show me the money":
            return '00' + MAX_HEX + '@Starcraft'
        elif not valid_code(code):
            print("Invalid code!")
        else:
            return code

# INPUT input_name only for create_profile
def input_name() -> str:
    while True:
        name = input("\nYour nickname: ")
        if not name:
            print("Please enter your nickname!")
        else:
            return name

def create_profile(profile: dict,name: str) -> None:
    profile['knighthood'] = 0
    profile['pet'] = 0
    profile['money'] = 0
    profile['name'] = name

# OUPUT
def print_invalid_act():
    print("Invalid action!")
    sleep(0.5)

def print_invalid_number():
    print("Invalid number!")
    sleep(.5)

def print_money(profile: dict) -> None:
    print(f"{profile['money']:,d}")

def print_pet_status(profile: dict) -> None:
    pet = profile

def game_start():
    print(ASCII["mole"])
    print("Mole's World, where joy abounds, \nA happy childhood all around.")
    print("\nType command to interaction, EXIT to save & exit.")

# save and exit
def game_exit():
    print(ASCII["mole"])
    if profile:
        print("\n\033[1mYour savepoint code:\n" + save_code(profile) + '\033[0m')
    sys.exit()

# knightcard
class Card:
    def __init__(self, max_point = 20):
        self.element = randint(-1, 1)
        self.point = randint(1, max_point)

    def __repr__(self):
        return f"{ELEMENT[self.element]}  {self.point:2d}"

    # if self has greater point
    def greater(self: Card, p2: Card) -> int:
        if self.point == p2.point:
            # same point returns -1 (tie)
            return -1
        # else returns bool, True for self win
        return self.point > p2.point

    # if self win this round
    def win(self: Card, p2: Card) -> bool:
        # when tie in element, compare points
        if self.element == p2.element:
            return self.greater(p2)
        # when not fire vs. wood, just compare index
        elif self.element * p2.element != -1:
            return self.element > p2.element
        # when fire vs. wood, fire win
        else:
            return self.element == -1

class Deck:
    def __init__(self):
        self.cards = [Card() for i in range(DECK_SIZE)]

    def __repr__(self):
        str_repr = ''
        for i in range(DECK_SIZE):
            if i:  # before first line, no empty line
                str_repr += '\n'
            str_repr += f"{i + 1}: {self.cards[i].__repr__()}"
        return str_repr

    # play card out, return the card detail
    def play(self, number: int) -> Card:
        player_card = self.cards.pop(number - 1)
        return player_card

    def draw(self):
        new_card = Card()
        self.cards.append(new_card)
        return new_card

# with INPUT
def promotion():
    # profile['knighthood']
    # P = 0.7 promotion
    if (randint(1, 10) in range(1,8)
        # not the greatest knighthod
            and profile['knighthood'] < 3):
        profile['knighthood'] += 1
        print(f"Knighthood promoted!\nYou are a {KNIGHTHOOD[profile['knighthood']]} now.")

# one single card match
def tournament():
    # internal print separator
    def __separator():
        print('-' * 21)
    """
    rules: 3 lives total,
    compare card element and point, loser's health decrease 1,
    health to 0: game loss, 
    win_round to 3: game won
    """
    health = 3
    win_round = 0
    print("\nGood luck, %s!" % (KNIGHTHOOD[profile['knighthood']]))
    player_deck = Deck()
    while True:
        __separator()
        print(player_deck)
        # choose card to play until valid input
        while True:
            __separator()
            sleep(1)
            number_input = input(
                "Choose one card to play\033[1m[1-5]\033[0m: ")
            if number_input.upper() == "QUIT":
                print("\n\033[1mYou successfully escape!\033[0m")
                return
            if number_input.upper() == "EXIT":
                game_exit()
            if not number_input.isnumeric():
                print_invalid_number
                continue
            if int(number_input) not in range(1, 6):
                print_invalid_number
                continue
            # when valid play card
            player_card = player_deck.play(int(number_input))
            break
            # end of while
        # analyse the plays this round
        print()
        print(f"Your play is: {player_card}")
        # randomly instantiate a card as cpu's play
        cpu_card = Card(10)
        sleep(1)
        print(f"Rival goes:   {cpu_card}")
        # judge the result: True win, False lose, -1 tie
        result = player_card.win(cpu_card)
        sleep(1.2)
        if result == True:
            print("\nRound won!")
            win_round += 1
        elif result == False:
            print("\nRound loss!")
            health -= 1
        # else: tie
        else:
            print("\nRound tie!")
        __separator()
        # round end
        sleep(1)
        # check if game ends
        if win_round == 3:
            sleep(1)
            print("\033[1mYou win!\033[0m")
            del player_deck
            promotion()
            break
        elif health == 0:
            sleep(1)
            print("\033[1mYou lose!\033[0m")
            del player_deck
            break
        else:  # health > 0, game goes on
            sleep(.5)
            print("HP remaining:" + '♥' * health)
            # player_card as a temporary card container, ok to reuse
            player_card = player_deck.draw()
            # new round logically start here
            sleep(1.2)
            print(f"\nNew draw: {player_card}")
            sleep(.5)
    
def knightcard():
    # ASCII Generator: https://patorjk.com/software/taag/#p=display&f=RubiFont&t=
    print(ASCII["knightcard"])
    print(f"\n Welcome back, {KNIGHTHOOD[profile['knighthood']]}!")
    while True:
        command = input("\n\033[1m[NEW|RULE|QUIT]\033[0m ").strip().upper()
        if command == "NEW":
            tournament()
        elif command == "EXIT":
            game_exit()
        elif command == "QUIT":
            return
        elif command == "RULE":
            print("""
If one player's card has an elemental advantage:
(\033[1mWater > Fire  Fire > Wood  Wood > Water\033[0m),
that player wins the round.
If both cards have the \033[1msame element\033[0m,
the card with the \033[1mhigher numerical value wins\033[0m.""")
        else:
            print_invalid_act()
            continue
        sleep(1)

# scenes
class Scene:
    all = list()
    def __init__(self, name: str, ascii_art: str = None, interactions: dict = {}, directions: dict = dict()):
        self.name = name
        # available interaction commands to function name
        # key: str (upper), value: function
        # "MOVE" not included
        self.interactions = interactions
        # available move actions to another scene
        # key: ['EAST','SOUTH','WEST','NORTH'] value: another object of Scene class
        self.directions = directions
        self.ascii_art = ascii_art
        Scene.all.append(self)
    
    def __eq__(self, name: str):
        if self.name == name:
            return True
        return False

    def print_direction(self):
        print()
        for direction in self.directions:
            print(f"{direction}: {self.directions[direction]}")

    def __str__(self):
        return self.name

    def set_directions(self, directions: dict):
        self.directions = directions

    def set_interactions(self, interactions: dict):
        self.interactions = interactions

    def enter(self):
        sleep(1)
        # ascii_art already have empty line at tail
        if self.ascii_art:
            print(self.ascii_art)
        else:
            print()
        # Ternary operation
        prep = "back " if self == 'Home' else 'to '
        print("Welcome " + prep + self.name + "!")
        self.prompt()

    def prompt(self):
        # prompt
        prompt_message = "\n\033[1m["
        for key in self.interactions:
            prompt_message += key + '|'
        # "MOVE" always call self.move_prompt, and not in interaction keys.
        prompt_message = prompt_message + "MOVE" + "]\033[0m "
        # command
        while True:
            command = input(prompt_message).strip().upper()
            if command in self.interactions:
                # call the function
                # after funciton end, return to scene
                self.interactions[command]()
                self.enter()
                break
            elif command == "MOVE":
                self.move_prompt()
                break
            elif command == "EXIT":
                game_exit()
            else:
                print_invalid_act()

    def move_prompt(self):
        self.print_direction()
        # prompt
        prompt_message = "\n\033[1m["
        start = True
        for direction in self.directions:
            if start:
                start = False
                prompt_message += direction
                continue
            prompt_message += '|' + direction
        prompt_message = prompt_message +"|HOME]\033[0m "
        # command
        while True:
            command = input(prompt_message).strip().upper()
            if command in self.directions:
                # move to new scene
                self.directions[command].enter()
                break
            elif command == "HOME":
                home.enter()
            elif command == "EXIT":
                game_exit()

    def donate(self):
        """('Church')"""
            # donate money greater than 0
        money_input = input("\nHow much do you want to donate to church? ").strip()
        if not (money_input.isnumeric()) or not(int(money_input) > 0):
            print_invalid_number()
            return
        money_input = int(money_input)
        print("\nProcessing", end = '')
        for i in range(6):
            sys.stdout.write('.')
            sys.stdout.flush()
            sleep(.5)
        print()
        if money_input < profile['money']:
            profile['money'] -= money_input
            print('\nThanks for your love!')
            print(f"Your new balance is ${profile['money']}!")
            sleep(1)
            return
        print('\nYou don\'t have enough money!')

    def work(self) -> bool:
        """('Business square', 'Playground', 'Castle')"""
        if profile and profile['money'] <= MAX_MONEY - 100:
            match input('\nWork for 5 seconds to get $100? \033[1m[y/n] \033[0m').strip().upper():
                case 'Y':
                    print("\nWorking", end = '')
                    for i in range(6):
                        sys.stdout.write('.')
                        sys.stdout.flush()
                        sleep(.3)
                    profile['money'] += 100
                    print(f"\nYour new balance is ${profile['money']}!")

    def buy_pet(self):
        if self.name == 'Business square':
            match input('\nBuy a pet for $250? \033[1m[y/n] \033[0m').strip().upper():
                case 'Y':
                    if profile['pet']:
                        print("\nYou can only have 1 pet!")
                    print("\nTrading", end = '')
                    for i in range(6):
                        sys.stdout.write('.')
                        sys.stdout.flush()
                        sleep(.3)
                    if not profile['pet'] and profile['money'] > 250:
                        profile['money'] -= 250
                        profile['pet'] = 1
                        print(f"\nPurchased! Your new balance is ${profile['money']}!")
                    else:
                        print('\nYou don\'t have enough money!')

    def random_jump():
        Scene.all[randint(0, len(Scene.all) - 2)].enter()

    def pet(self):
        if self != 'Home':
            return
        if not profile['pet']:
            print("\nYou have no pet! Buy one from Business square!")
            return
        print("\nBibo~Bibo!")
        match input("\nDo you want to feed your pet a bag of carrot? ($100/bag) \033[1m[y/n] \033[0m").strip().upper():
            case 'Y':
                print("\nTrading", end = '')
                for i in range(6):
                    sys.stdout.write('.')
                    sys.stdout.flush()
                    sleep(.3)
                if profile['money'] > 100:
                    profile['money'] -= 100
                    print(f"\nPurchased! Your new balance is ${profile['money']}!")
                else:
                    print('\nYou don\'t have enough money!')

def load_map():
    global church, castle, home, business, outpost
    church = Scene('Church', ASCII['church'])
    castle = Scene('Castle', ASCII['castle'])
    business = Scene('Business square', ASCII['business'])
    outpost = Scene('Outpost', ASCII['outpost'])
    home = Scene('Home', ASCII['home'])
    # directions
    castle.set_directions({'NORTH': outpost, 'EAST': business, 'WEST': church})
    church.set_directions({'NORTH': outpost, 'EAST': castle})
    home.set_directions({'SOUTH': business,'WEST': outpost})
    business.set_directions({'NORTH': home, 'WEST': castle})
    outpost.set_directions({'WEST': church, 'EAST': home, 'SOUTH': castle})
    # interactions
    castle.set_interactions({'WORK': castle.work})
    church.set_interactions({"DONATE": church.donate})
    home.set_interactions({'PET': home.pet, 'CANNON': Scene.random_jump})
    business.set_interactions({'WORK': business.work, 'BUY': business.buy_pet})
    outpost.set_interactions({'CARD': knightcard})

def main():
    game_start()
    while True:
        command = input("\n\033[1m[NEW|LOAD]\033[0m ").strip().upper()
        match command:
            case "NEW":
                create_profile(profile, input_name())
                print("\nWelcome to Mole's World, {}!".format(profile['name']))
                break
            case "LOAD":
                load_profile(profile,input_code())
                print("\nWelcome back, {}!".format(profile['name']))
                break
            case "EXIT":
                game_exit()
            case _:
                print_invalid_act()
    load_map()
    home.enter()
            
if __name__ == '__main__':
    main()
