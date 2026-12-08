
from collections import deque


def simulate_game(player_a, player_b):
    decks = [deque(player_a), deque(player_b)]

    penalty_cards = {
        "J": 1,
        "Q": 2,
        "K": 3,
        "A": 4
    }

    total_cards = len(decks[0]) + len(decks[1])

    cards_played = 0
    tricks = 0

    pile = []
    current_player = 0

    penalty_due = 0
    penalty_owner = None
    payer = None

    seen = set()

    def normalize(deck):
        # All ordinary number cards are treated as equivalent.
        return tuple(
            card if card in penalty_cards else "N"
            for card in deck
        )

    def collect_pile(winner):
        nonlocal pile, tricks, current_player

        decks[winner].extend(pile)
        pile.clear()

        tricks += 1
        current_player = winner

    while True:

        # Check for a repeated game state at the beginning of a trick.
        if not pile:
            state = (
                normalize(decks[0]),
                normalize(decks[1]),
                current_player
            )

            if state in seen:
                return {
                    "status": "loop",
                    "cards": cards_played,
                    "tricks": tricks
                }

            seen.add(state)

        # Handle penalty payment.
        if penalty_due > 0:

            # The player cannot pay the remaining penalty.
            if not decks[payer]:
                winner = penalty_owner
                collect_pile(winner)

                if len(decks[winner]) == total_cards:
                    return {
                        "status": "finished",
                        "cards": cards_played,
                        "tricks": tricks
                    }

                penalty_due = 0
                penalty_owner = None
                payer = None
                continue

            card = decks[payer].popleft()
            pile.append(card)
            cards_played += 1

            # Another penalty card changes the penalty.
            if card in penalty_cards:
                penalty_owner = payer
                penalty_due = penalty_cards[card]
                payer = 1 - payer

            else:
                penalty_due -= 1

                # Penalty has been completely paid.
                if penalty_due == 0:
                    winner = penalty_owner
                    collect_pile(winner)

                    if len(decks[winner]) == total_cards:
                        return {
                            "status": "finished",
                            "cards": cards_played,
                            "tricks": tricks
                        }

                    penalty_owner = None
                    payer = None

            continue

        # Normal turn: player cannot play a card.
        if not decks[current_player]:
            winner = 1 - current_player
            collect_pile(winner)

            if len(decks[winner]) == total_cards:
                return {
                    "status": "finished",
                    "cards": cards_played,
                    "tricks": tricks
                }

            continue

        # Play a normal card.
        card = decks[current_player].popleft()
        pile.append(card)
        cards_played += 1

        if card in penalty_cards:
            penalty_owner = current_player
            penalty_due = penalty_cards[card]
            payer = 1 - current_player

        else:
            current_player = 1 - current_player
