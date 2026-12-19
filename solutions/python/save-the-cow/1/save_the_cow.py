from enum import Enum


class GameStatus(Enum):
    ONGOING = "ongoing"
    WIN = "win"
    LOSE = "lose"


class GameOverError(RuntimeError):
    """Raised when a guess is made after the game has ended."""


class SaveTheCow:
    MAX_WRONG_GUESSES = 10

    def __init__(self, secret_word):
        self.secret_word = secret_word
        self.guessed = set()
        self.wrong_guesses = 0
        self.status = GameStatus.ONGOING

    @property
    def remaining_guesses(self):
        return max(0, self.MAX_WRONG_GUESSES - 1 - self.wrong_guesses)

    def guess(self, letter):
        if self.status != GameStatus.ONGOING:
            raise GameOverError("You cannot guess after the game is over.")

        if letter in self.secret_word and letter not in self.guessed:
            self.guessed.add(letter)
        else:
            self.wrong_guesses += 1
            self.guessed.add(letter)

        if all(char in self.guessed for char in self.secret_word):
            self.status = GameStatus.WIN
        elif self.wrong_guesses >= self.MAX_WRONG_GUESSES:
            self.status = GameStatus.LOSE

    def get_masked_word(self):
        return "".join(
            char if char in self.guessed else "_" for char in self.secret_word
        )

    def get_status(self):
        return self.status