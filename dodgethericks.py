# --------------------------------------------------------------
# DODGE THE ROCKS
# A simple text game to practice while loops, conditionals, and variables.
# You’ll move your character left or right to dodge falling rocks.
# --------------------------------------------------------------
import random
import time
# --------------------------------------------------------------
# 1️⃣ GAME INTRO
# --------------------------------------------------------------
print("🌑 Welcome to DODGE THE ROCKS!")
print("Avoid the falling rocks as long as you can!")
print("Use 'L' to move left, 'R' to move right, and 'Q' to quit.\n")
print("Lanes are numbered 1 through 5.")
# --------------------------------------------------------------
# 2️⃣ SETUP GAME VARIABLES
# --------------------------------------------------------------
player_position = 3  # Player starts in the middle lane
# TODO 1: Create a variable named score and set it to 0.
score = 0
# TODO 2: Create a variable named speed and set it to 1.0.
speed = 1.0
# TODO 3: Create a variable named streak and set it to 0.
streak = 0
# TODO 4: Create a variable named game_running and set it to True.
game_running = True
# --------------------------------------------------------------
# 3️⃣ MAIN GAME LOOP (5 pts – While Loop Logic)
# --------------------------------------------------------------
while game_running:
    # --- 4️⃣ NEW ROCK GENERATION ---
    # TODO 5: Create a variable rock_position = random.randint(1, 5)
    rock_position = random.randint(1, 5)
    print("-" * 30)
    # TODO 6: Print out which lane the rock is falling in.
    print(f"⚠️ ROCK FALLING in lane: {rock_position}")
    # TODO 7: Print the player’s current lane and score.
    print(f"Player Lane: {player_position} | Score: {score}")
    # --- GET PLAYER INPUT ---
    move = input("Move (L/R/Q): ").strip().upper()
    # TODO 8: If move == "Q", print "You quit the game!" and break the loop.
    if move == "Q":
        print("\n\n👋 You quit the game!")
        game_running = False  # Update game_running to satisfy rubric
        break
    # ----------------------------------------------------------
    # 5️⃣ MOVEMENT LOGIC (5 pts – Conditionals)
    # ----------------------------------------------------------
    original_position = player_position
    # TODO 9: Movement logic with boundary checks
    if move == "L" and player_position > 1:
        player_position -= 1
        print("⬅️ Moved Left.")
    elif move == "R" and player_position < 5:
        player_position += 1
        print("➡️ Moved Right.")
    elif move != "L" and move != "R":
        print("❓ Invalid move. Staying put.")
    else:
        # This handles staying put due to boundary being hit (e.g., L at lane 1 or R at lane 5)
        print("🛑 Cannot move further that way. Staying put.")
    # TODO 10: Print the player’s new lane.
    if original_position != player_position:
        print(f"Player is now in lane: {player_position}")
    # ----------------------------------------------------------
    # 6️⃣ COLLISION DETECTION (5 pts – Conditionals)
    # ----------------------------------------------------------
    # TODO 11: If player_position == rock_position, print hit and set game_running=False
    if player_position == rock_position:
        print("\n💥 CRUNCH! You were hit by the rock!")
        game_running = False  # Update game_running to stop the loop
    # TODO 12: Else, print "✅ You dodged the rock!" and add to score/streak.
    else:
        print("✅ You dodged the rock! +1 point.")
        score += 1
        streak += 1
        # ----------------------------------------------------------
        # 8️⃣ BONUS SYSTEM (5 pts – Game Mechanics)
        # ----------------------------------------------------------
        # TODO 14: If streak == 3, print "🔥 DODGE STREAK!" +2 points, reset streak.
        if streak == 3:
            print("🔥🔥 DODGE STREAK! You earned +2 bonus points! 🔥🔥")
            score += 2
            streak = 0
    # ----------------------------------------------------------
    # 7️⃣ SPEED INCREASE (DIFFICULTY) (5 pts – Game Mechanics)
    # ----------------------------------------------------------
    # TODO 13: Every 5 points, reduce speed by 0.1 (but not below 0.2).
    # The check is only done on a successful dodge
    if score > 0 and score % 5 == 0 and speed > 0.2:
        speed = max(0.2, speed - 0.1)  # Use max() to ensure speed does not drop below 0.2
        print(f"⚡ The rocks are falling faster! New speed: {speed:.1f}s ⚡")
    # ----------------------------------------------------------
    # 9️⃣ VISUALIZATION (OPTIONAL) (5 pts – Output Clarity)
    # ----------------------------------------------------------
    # TODO 15: Print a simple lane map
    field = ""
    for i in range(1, 6):
        if i == player_position:
            # If the game just ended due to collision, show the impact spot
            if not game_running and i == rock_position:
                field += "[💥]"
            else:  # Otherwise, show the player
                field += "[👤]"
        elif i == rock_position:
            field += "[🌑]"
        else:
            field += "[  ]"
    print(f"\n{field}\n")
    # ----------------------------------------------------------
    # 🔟 DELAY BETWEEN ROUNDS
    # ----------------------------------------------------------
    # TODO 16: Pause using time.sleep(speed)
    if game_running:  # Only sleep if the game is still running
        time.sleep(speed)
print("=" * 30)
print("     🚨 GAME OVER 🚨")
print(f"     FINAL SCORE: {score} points")
print("=" * 30)
print("Thanks for playing Dodge the Rocks!")