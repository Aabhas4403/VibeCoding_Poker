#!/usr/bin/env python3
"""
🃏 POKER GAME MACHINE 🃏
A fun poker variant selector that picks a different game for each round.
Includes classic games, wild card games, and crazy house rules!
"""

import random
import time
import sys

# ──────────────────────────────────────────────────────────────
# GAME DATABASE
# ──────────────────────────────────────────────────────────────

CLASSIC_GAMES = [
    {
        "name": "Texas Hold'em",
        "category": "Classic",
        "players": "2-10",
        "description": "2 hole cards + 5 community cards. Best 5-card hand wins.",
        "rules": [
            "Each player gets 2 face-down cards",
            "5 community cards dealt: Flop (3), Turn (1), River (1)",
            "Betting rounds after each deal",
            "Best 5-card combination wins",
        ],
    },
    {
        "name": "5-Card Draw",
        "category": "Classic",
        "players": "2-6",
        "description": "Draw poker — get 5 cards, discard and redraw to improve.",
        "rules": [
            "Each player gets 5 face-down cards",
            "One round of betting",
            "Players may discard up to 3 cards and draw new ones",
            "Final round of betting, then showdown",
        ],
    },
    {
        "name": "7-Card Stud",
        "category": "Classic",
        "players": "2-8",
        "description": "No community cards. 7 cards dealt over multiple rounds.",
        "rules": [
            "2 face-down + 1 face-up card to start",
            "4 more cards dealt one at a time (3 up, 1 down)",
            "Betting after each card",
            "Best 5-card hand from your 7 cards wins",
        ],
    },
    {
        "name": "Omaha Hi",
        "category": "Classic",
        "players": "2-10",
        "description": "Like Hold'em but with 4 hole cards. MUST use exactly 2.",
        "rules": [
            "Each player gets 4 hole cards",
            "5 community cards (Flop, Turn, River)",
            "MUST use exactly 2 hole cards + 3 community cards",
            "Best 5-card hand wins",
        ],
    },
    {
        "name": "Omaha Hi-Lo",
        "category": "Classic",
        "players": "2-10",
        "description": "Omaha with a split pot — best high AND best low hand share.",
        "rules": [
            "Same as Omaha but pot is split",
            "Best HIGH hand gets half the pot",
            "Best LOW hand (8 or lower qualifier) gets the other half",
            "If no low qualifies, high hand takes all",
        ],
    },
]

WILD_CARD_GAMES = [
    {
        "name": "Jokers Wild Draw",
        "category": "Wild Card",
        "players": "2-6",
        "description": "5-Card Draw with both Jokers in the deck as WILD cards!",
        "rules": [
            "Both Jokers are added to the deck (54 cards)",
            "Jokers can represent ANY card",
            "5-Card Draw rules otherwise apply",
            "Five of a Kind is possible and beats a Royal Flush!",
        ],
        "wild": "🃏 Both Jokers",
    },
    {
        "name": "Deuces Wild",
        "category": "Wild Card",
        "players": "2-8",
        "description": "All 2s are wild! Any game variant — 2s become anything you need.",
        "rules": [
            "All four 2s are WILD cards",
            "Play as 7-Card Stud or 5-Card Draw",
            "2s can be any card to complete your best hand",
            "Five of a Kind beats everything!",
        ],
        "wild": "🂢 All four 2s",
    },
    {
        "name": "One-Eyed Jacks Wild",
        "category": "Wild Card",
        "players": "2-8",
        "description": "The Jack of Spades and Jack of Hearts are wild!",
        "rules": [
            "J♠ and J♥ (one-eyed jacks) are WILD",
            "Play as 5-Card Draw or 7-Card Stud",
            "Only 2 wild cards in the deck — rare and powerful",
            "Standard hand rankings with Five of a Kind on top",
        ],
        "wild": "🂫 J♠ and J♥",
    },
    {
        "name": "Follow the Queen",
        "category": "Wild Card",
        "players": "2-8",
        "description": "7-Card Stud where the card after a face-up Queen becomes wild!",
        "rules": [
            "Played as 7-Card Stud",
            "When a Queen is dealt face-up, the NEXT face-up card's rank is wild",
            "ALL cards of that rank become wild",
            "If another Queen appears, the wild card changes!",
            "If the last up-card is a Queen, there are no wilds",
        ],
        "wild": "👑 Changes dynamically!",
    },
    {
        "name": "Kings & Little Ones",
        "category": "Wild Card",
        "players": "2-6",
        "description": "Kings are wild, AND your lowest card is wild too!",
        "rules": [
            "All Kings are WILD",
            "Your personal lowest-ranked card is ALSO wild for you",
            "5-Card Draw format",
            "Yes, this means lots of wild cards — embrace the chaos!",
        ],
        "wild": "👑 Kings + your lowest card",
    },
]

CRAZY_GAMES = [
    {
        "name": "Blind Man's Bluff",
        "category": "Crazy",
        "players": "2-10",
        "description": "You can see EVERYONE's card except your own!",
        "rules": [
            "Each player gets 1 card — hold it on your forehead!",
            "You CANNOT look at your own card",
            "You CAN see everyone else's cards",
            "Bet based on what you see — highest card wins",
            "Jokers added: Joker on forehead = automatic win!",
        ],
        "wild": "🃏 Joker = auto-win",
    },
    {
        "name": "Guts",
        "category": "Crazy",
        "players": "3-10",
        "description": "Quick and brutal — are you IN or OUT?",
        "rules": [
            "Each player gets 3 cards (or 2 cards variant)",
            "Everyone simultaneously declares IN or OUT",
            "Best hand among 'IN' players wins the pot",
            "ALL losing 'IN' players must MATCH the pot!",
            "Repeat until only one player goes 'IN'",
            "Jokers are wild if added to the deck!",
        ],
        "wild": "🃏 Jokers wild (optional)",
    },
    {
        "name": "Anaconda (Pass the Trash)",
        "category": "Crazy",
        "players": "4-7",
        "description": "Pass your worst cards to your neighbor!",
        "rules": [
            "Each player gets 7 cards",
            "Pass 3 cards to the left, then 2 to the left, then 1",
            "After all passes, select your best 5 cards",
            "Players reveal cards one at a time with betting rounds",
            "Best 5-card hand wins",
        ],
    },
    {
        "name": "Baseball",
        "category": "Crazy",
        "players": "2-8",
        "description": "7-Card Stud with 3s and 9s wild — but there's a catch!",
        "rules": [
            "Played as 7-Card Stud",
            "All 3s and 9s are WILD",
            "BUT a face-up 3 means you must match the pot or fold!",
            "A face-up 4 gets you an extra card immediately",
            "3 strikes (folds) and you're OUT of the game session!",
        ],
        "wild": "⚾ 3s and 9s",
    },
    {
        "name": "Indian Poker",
        "category": "Crazy",
        "players": "2-10",
        "description": "One card on your forehead — bluff big or go home!",
        "rules": [
            "Each player gets exactly 1 card",
            "Place it on your forehead WITHOUT looking",
            "One round of betting — go all in or fold!",
            "Highest card wins (Ace high)",
            "Add Jokers: they beat everything!",
        ],
        "wild": "🃏 Jokers beat everything",
    },
    {
        "name": "The Hurricane",
        "category": "Crazy",
        "players": "2-10",
        "description": "Only 2 cards! Fast, furious, and pure gambling!",
        "rules": [
            "Each player gets 2 cards face-down",
            "One round of betting",
            "Best 2-card hand wins (pair > high card)",
            "Pair of Aces is unbeatable… unless someone has Joker + Ace!",
            "Both Jokers in the deck — Jokers are wild",
        ],
        "wild": "🃏 Both Jokers",
    },
    {
        "name": "Screw Your Neighbor",
        "category": "Crazy",
        "players": "3-10",
        "description": "One card, one decision — swap or keep?",
        "rules": [
            "Everyone gets 1 face-down card",
            "Going clockwise, you may KEEP or SWAP with the next player",
            "The player to your left MUST swap... unless they have a King!",
            "Kings block swaps — King holders knock the table to reveal",
            "Lowest card after all swaps loses and puts a chip in the pot",
            "Last player with chips wins everything!",
        ],
    },
]

FUN_TWISTS = [
    {
        "name": "🔥 FIRE ROUND",
        "effect": "Lowest hand at showdown must do a dare chosen by the winner!",
    },
    {
        "name": "💰 DOUBLE STAKES",
        "effect": "All bets are doubled this round. Go big or go home!",
    },
    {
        "name": "🔄 REVERSE HAND",
        "effect": "WORST hand wins! Lowest possible hand takes the pot!",
    },
    {
        "name": "🎭 BLUFF MASTER",
        "effect": "Before showdown, each player must make one ridiculous bluff claim. Best poker face gets 5 bonus chips!",
    },
    {
        "name": "⏱️ SPEED ROUND",
        "effect": "Only 10 seconds per decision! Hesitate and you auto-fold!",
    },
    {
        "name": "🤫 SILENT ROUND",
        "effect": "No talking! All bets must be done with chips only. Any word = 2 chip penalty!",
    },
    {
        "name": "🎲 LUCKY CARD",
        "effect": "Before dealing, flip one card from the deck — anyone holding that rank gets 3 bonus chips!",
    },
    {
        "name": "👑 ROYALTY TAX",
        "effect": "If you win with a face card (J/Q/K), you must pay 1 chip back to each losing player!",
    },
    {
        "name": "🃏 JOKER BOUNTY",
        "effect": "If you're dealt a Joker face-up, everyone else instantly pays you 1 chip!",
    },
    {
        "name": "🎰 ALL-IN DARE",
        "effect": "If anyone goes all-in and LOSES, they must tell an embarrassing story!",
    },
    {
        "name": "🔀 MUSICAL CHAIRS",
        "effect": "After the deal, everyone shifts one seat to the left and plays the hand they find!",
    },
    {
        "name": "🤝 TEAM ROUND",
        "effect": "Pair up! Teammates combine their best cards to make the ultimate hand!",
    },
    {
        "name": "🎯 BULLSEYE BET",
        "effect": "Before the hand, predict your hand rank. Correct prediction = double your winnings!",
    },
    {
        "name": "🪞 MIRROR ROUND",
        "effect": "Your hole cards are placed face-UP for everyone to see. Community cards are face-DOWN!",
    },
]

ALL_GAMES = CLASSIC_GAMES + WILD_CARD_GAMES + CRAZY_GAMES

# Hand rankings reference
HAND_RANKINGS = """
┌─────────────────────────────────────┐
│     HAND RANKINGS (High to Low)     │
├─────────────────────────────────────┤
│ ★ Five of a Kind (with wilds only) │
│ 1. Royal Flush      A K Q J 10 ♠   │
│ 2. Straight Flush   5 6 7 8 9 ♥    │
│ 3. Four of a Kind   K K K K 3      │
│ 4. Full House       J J J 5 5      │
│ 5. Flush            2 5 7 J A ♦    │
│ 6. Straight         3 4 5 6 7      │
│ 7. Three of a Kind  8 8 8 Q 2      │
│ 8. Two Pair         A A 9 9 K      │
│ 9. One Pair         10 10 5 3 J    │
│ 10. High Card       A Q 9 6 3      │
└─────────────────────────────────────┘"""


# ──────────────────────────────────────────────────────────────
# DISPLAY HELPERS
# ──────────────────────────────────────────────────────────────

def clear_screen():
    print("\033[2J\033[H", end="")


def print_slow(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def print_banner():
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     🃏  P O K E R   G A M E   M A C H I N E  🃏            ║
║                                                              ║
║         ♠  ♥  ♦  ♣   Let's Play!   ♣  ♦  ♥  ♠              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝"""
    print(banner)


def print_separator():
    print("═" * 62)


def spinning_animation(text="Shuffling", duration=1.5):
    frames = ["🂠 ", "🂡 ", "🂢 ", "🂣 ", "🂤 ", "🃁 ", "🃑 ", "🃏 "]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        frame = frames[i % len(frames)]
        sys.stdout.write(f"\r  {frame} {text} {'.' * (i % 4)}   ")
        sys.stdout.flush()
        time.sleep(0.15)
        i += 1
    sys.stdout.write("\r" + " " * 50 + "\r")


def display_game(game, round_num, twist=None):
    print()
    print_separator()
    print(f"  🎰  ROUND {round_num}  🎰")
    print_separator()
    print()
    category_icons = {
        "Classic": "🏛️",
        "Wild Card": "🃏",
        "Crazy": "🤪",
    }
    icon = category_icons.get(game["category"], "🎴")
    print(f"  {icon}  Category: {game['category'].upper()}")
    print(f"  🎮  Game: {game['name']}")
    print(f"  👥  Players: {game['players']}")
    print()
    print(f"  📖  {game['description']}")
    print()
    print("  📋  Rules:")
    for i, rule in enumerate(game["rules"], 1):
        print(f"      {i}. {rule}")

    if "wild" in game:
        print()
        print(f"  🃏  Wild Cards: {game['wild']}")

    if twist:
        print()
        print("  ┌──────────────────────────────────────────┐")
        print(f"  │  {twist['name']}")
        print(f"  │  {twist['effect']}")
        print("  └──────────────────────────────────────────┘")

    print()
    print_separator()


# ──────────────────────────────────────────────────────────────
# GAME ENGINE
# ──────────────────────────────────────────────────────────────

class PokerMachine:
    def __init__(self):
        self.round_num = 0
        self.history = []
        self.games_pool = list(ALL_GAMES)
        self.twist_chance = 0.5  # 50% chance of a fun twist
        random.shuffle(self.games_pool)

    def pick_game(self):
        """Pick a game, avoiding immediate repeats. Reshuffles when pool is exhausted."""
        if not self.games_pool:
            self.games_pool = list(ALL_GAMES)
            random.shuffle(self.games_pool)

        game = self.games_pool.pop()

        # Avoid picking the same game twice in a row
        if self.history and game["name"] == self.history[-1]["name"] and self.games_pool:
            self.games_pool.insert(0, game)
            game = self.games_pool.pop()

        return game

    def maybe_twist(self):
        """Random chance to add a fun twist to the round."""
        if random.random() < self.twist_chance:
            return random.choice(FUN_TWISTS)
        return None

    def next_round(self):
        self.round_num += 1
        game = self.pick_game()
        twist = self.maybe_twist()
        self.history.append(game)
        return game, twist

    def show_stats(self):
        print()
        print_separator()
        print("  📊  SESSION STATS")
        print_separator()
        print(f"  Rounds played: {self.round_num}")

        if self.history:
            categories = {}
            for g in self.history:
                cat = g["category"]
                categories[cat] = categories.get(cat, 0) + 1

            print("  Games by category:")
            for cat, count in sorted(categories.items()):
                bar = "█" * count
                print(f"    {cat:12s} {bar} ({count})")

            print("  Games played:")
            for i, g in enumerate(self.history, 1):
                print(f"    Round {i}: {g['name']} [{g['category']}]")
        print()


def show_menu():
    print()
    print("  ╔════════════════════════════════╗")
    print("  ║  [N] Next Round                ║")
    print("  ║  [C] Choose Category           ║")
    print("  ║  [H] Hand Rankings             ║")
    print("  ║  [S] Session Stats             ║")
    print("  ║  [L] List All Games            ║")
    print("  ║  [Q] Quit                      ║")
    print("  ╚════════════════════════════════╝")
    print()


def choose_category():
    print()
    print("  Pick a category:")
    print("  [1] 🏛️  Classic — Traditional poker games")
    print("  [2] 🃏  Wild Card — Games with wild cards & Jokers")
    print("  [3] 🤪  Crazy — Weird, chaotic, hilarious games")
    print("  [4] 🎲  Surprise Me! (Random)")
    print()
    choice = input("  Your pick: ").strip()
    category_map = {
        "1": CLASSIC_GAMES,
        "2": WILD_CARD_GAMES,
        "3": CRAZY_GAMES,
        "4": ALL_GAMES,
    }
    return category_map.get(choice, ALL_GAMES)


def list_all_games():
    print()
    print_separator()
    print("  📚  ALL AVAILABLE GAMES")
    print_separator()
    for category_name, games in [("CLASSIC", CLASSIC_GAMES), ("WILD CARD", WILD_CARD_GAMES), ("CRAZY", CRAZY_GAMES)]:
        print(f"\n  ── {category_name} ──")
        for g in games:
            wild_tag = f" [Wild: {g['wild']}]" if "wild" in g else ""
            print(f"    • {g['name']} ({g['players']}){wild_tag}")
    print(f"\n  Total: {len(ALL_GAMES)} games + {len(FUN_TWISTS)} fun twists!")
    print()


# ──────────────────────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────────────────────

def main():
    machine = PokerMachine()
    clear_screen()
    print_banner()

    print()
    print_slow("  Welcome to the Poker Game Machine! 🎰")
    print_slow("  Each round, I'll pick a poker variant for you to play.")
    print_slow("  Classic games, wild card chaos, and crazy twists await!")
    print()

    while True:
        show_menu()
        choice = input("  Enter choice: ").strip().upper()

        if choice == "N":
            spinning_animation("Picking your next game")
            game, twist = machine.next_round()
            display_game(game, machine.round_num, twist)

        elif choice == "C":
            pool = choose_category()
            game = random.choice(pool)
            machine.round_num += 1
            machine.history.append(game)
            twist = machine.maybe_twist()
            spinning_animation("Dealing from chosen category")
            display_game(game, machine.round_num, twist)

        elif choice == "H":
            print(HAND_RANKINGS)

        elif choice == "S":
            machine.show_stats()

        elif choice == "L":
            list_all_games()

        elif choice == "Q":
            print()
            machine.show_stats()
            print_slow("  Thanks for playing! May the cards be in your favor! 🃏♠♥♦♣")
            print()
            break

        else:
            print("  ❓ Invalid choice. Try N, C, H, S, L, or Q.")


if __name__ == "__main__":
    main()
