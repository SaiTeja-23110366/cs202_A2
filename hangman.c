#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <ctype.h>

// --- Global Variables ---
const int MAX_GUESSES = 6;
char* word_list[] = {
    "PYTHON",
    "GRAPHVIZ",
    "LINUX",
    "UBUNTU",
    "ANALYSIS"
};
int num_words = 5;

// --- Function Prototypes ---
char* get_random_word();
int play_game(char* word);
void print_hangman(int guess_count);
int check_guess(char guess, char* word, char* display);

/**
 * Main game function
 */
int main() {
    // 1: Seed the random number generator
    srand(time(NULL));
    char* secret_word;
    int game_result;

    // 2: Get a random word
    secret_word = get_random_word();

    // 3: Play the game
    game_result = play_game(secret_word);

    // 4: Print final result
    printf("\n--- End of Game ---\n");
    if (game_result == 1) {
        // 5: Player won
        printf("Congratulations! You guessed the word: %s\n", secret_word);
    } else {
        // 6: Player lost
        printf("Sorry, you lost. The word was: %s\n", secret_word);
    }
    
    // 7: End of main
    return 0;
}

/**
 * Selects a random word from the global list
 */
char* get_random_word() {
    int index = rand() % num_words;
    return word_list[index];
}

/**
 * Main game loop
 */
int play_game(char* word) {
    int word_len = strlen(word);
    int guesses_left = MAX_GUESSES;
    int i;
    int found_in_word;
    int letters_found = 0;
    
    // 8: Create the display string (e.g., "______")
    char display[word_len + 1];
    for (i = 0; i < word_len; i++) {
        // 9:
        display[i] = '_';
    }
    // 10:
    display[word_len] = '\0';

    char guessed_letters[27] = ""; // 26 letters + null terminator
    int num_guessed = 0;
    char player_guess;

    printf("Welcome to Hangman!\n");

    // 11: Main game loop
    while (guesses_left > 0 && letters_found < word_len) {
        // 12:
        printf("\nWord: %s\n", display);
        printf("Guesses left: %d\n", guesses_left);
        printf("Guessed: %s\n", guessed_letters);
        print_hangman(MAX_GUESSES - guesses_left);

        // 13: Get player's guess
        printf("Enter your guess: ");
        scanf(" %c", &player_guess);
        player_guess = toupper(player_guess); // Make guess uppercase

        // 14: Check if already guessed
        if (strchr(guessed_letters, player_guess) != NULL) {
            // 15:
            printf("You already guessed that letter. Try again.\n");
            continue; // Skip rest of loop
        }

        // 16: Add to guessed list
        guessed_letters[num_guessed] = player_guess;
        num_guessed++;
        guessed_letters[num_guessed] = '\0';

        // 17: Check if guess is in the word
        found_in_word = check_guess(player_guess, word, display);

        // 18:
        if (found_in_word > 0) {
            // 19: Correct guess
            printf("Good guess!\n");
            letters_found = letters_found + found_in_word;
        } else {
            // 20: Incorrect guess
            printf("Sorry, that letter is not in the word.\n");
            guesses_left--;
        }
        // 21: (loop continues)
    }

    // 22: After loop, print final state
    print_hangman(MAX_GUESSES - guesses_left);
    printf("Final Word: %s\n", display);

    // 23:
    if (letters_found == word_len) {
        // 24: Win
        return 1;
    } else {
        // 25: Loss
        return 0;
    }
}

/**
 * Updates the display string with the correctly guessed letter
 * Returns the number of times the letter was found.
 */
int check_guess(char guess, char* word, char* display) {
    int found_count = 0;
    int len = strlen(word);
    
    // 26:
    for (int i = 0; i < len; i++) {
        // 27:
        if (word[i] == guess) {
            // 28:
            display[i] = guess;
            found_count++;
        }
        // 29:
    }
    // 30:
    return found_count;
}

/**
 * Prints the hangman ASCII art
 */
void print_hangman(int guess_count) {
    printf("  +---+\n");
    printf("  |   |\n");
    printf("  |   %c\n", (guess_count >= 1) ? 'O' : ' ');
    printf("  |  %c%c%c\n", (guess_count >= 3) ? '/' : ' ', (guess_count >= 2) ? '|' : ' ', (guess_count >= 4) ? '\\' : ' ');
    printf("  |  %c %c\n", (guess_count >= 5) ? '/' : ' ', (guess_count >= 6) ? '\\' : ' ');
    printf("  |\n");
    printf("=========\n");
}
