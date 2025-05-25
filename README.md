# 🎮 MOLE'S WORLD - GAME OVERVIEW

> __To Childhood, to Nostalgia__  
> Inspired by [摩尔庄园](http://mole.61.com)

A multi-scene command-line RPG where players explore, interact, and progress through a whimsical world.

## Prerequisites

The game is written in __Python3__.  

- [x]   Download it from [python.org](https://www.python.org/downloads/).  
- [x] Make sure Python3 is added to your system's PATH.

## Running the Game

1. __Clone the Repository:__

    ```bash
    git clone https://github.sydney.edu.au/puli0326/moles-world
    ```

2. __Navigate to the Game Directory:__

    ```bash
    cd moles-world
    ```

    (Replace `moles-world` with the actual name of the directory if it's different).

3. __Run the Game:__

    ```bash
    python3 mole.py
    ```

## About the Game

### 🏞️ SCENE INTERACTIONS

#### Church

- __DONATE__: Contribute money to the church.

#### Castle

- __WORK__: Perform a short task to earn $100.

#### Business Square

- __BUY__: Purchase a pet.
- __WORK__: Perform a short task to earn $100.

#### Home

- __CANNON__: Instantly travel to a random scene (excluding Home).
- __PET__: Feed your pet (requires expensive food).

#### Outpost

- __CARD__: Play the Knight Card mini-game.

### 🃏 KNIGHT CARD GAME

- Knight card training at Outpost
- The training cards are marked with three types of elemental powers and point values.
- These three elements counteract each other:
  - 💧 Water overcomes 🔥 Fire
  - 🔥 Fire overcomes 🌳 Wood
  - 🌳 Wood overcomes 💧 Water
- Battle Resolution:
  - Different elements: Winner determined by elemental advantage 🥇
  - Same elements: Higher point value wins 🏆
  - Same points: Round ends in tie 🤝

### 💼 CAREER & ECONOMY

- Earn money through part-time jobs.
- Advance in knighthood by winning card tournaments.

### 🐾 PET SYSTEM

- Buy a pet at Business Square.
- Feed your pet at Home.

### 💾 SAVE/LOAD SYSTEM

- Use save codes to preserve and resume progress.

### 💸 CHEAT CODE

- At the LOAD prompt, enter:

    ```
    show me the money
    ```

    → Loads profile with max money.
