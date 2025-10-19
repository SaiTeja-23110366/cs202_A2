#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>

// --- Global Variables ---
int player_money = 500;
int jackpot = 10000;
const int SPIN_COST = 10;

// --- Function Prototypes ---
void print_welcome();
int get_bet();
void spin_reels(int *r1, int *r2, int *r3);
void print_reels(int r1, int r2, int r3);
int calculate_winnings(int r1, int r2, int r3, int bet);
void update_score(int winnings);

/**
 * Main game function
 */
int main() {
    int bet;
    int reel1, reel2, reel3;
    int winnings;

    // 1: Seed the random number generator
    srand(time(NULL));
    print_welcome();

    // 2: Main game loop
    while (player_money >= SPIN_COST) {
        // 3: Get the player's bet
        bet = get_bet();

        // 4: Check if player wants to quit
        if (bet == 0) {
            // 5: Player quits
            printf("You cashed out with $%d. Thanks for playing!\n", player_money);
            break;
        }

        // 6: Process the spin
        player_money = player_money - bet;
        jackpot = jackpot + (bet / 2);

        printf("Spinning the reels... Good luck!\n");
        sleep(1); // Add a small delay

        // 7: Spin the reels
        spin_reels(&reel1, &reel2, &reel3);
        print_reels(reel1, reel2, reel3);

        // 8: Calculate winnings
        winnings = calculate_winnings(reel1, reel2, reel3, bet);

        // 9: Check for win
        if (winnings > 0) {
            // 10: Player won
            if (winnings == jackpot) {
                // 11: JACKPOT!
                printf("!!! JACKPOT !!!\n");
                printf("You win the jackpot of $%d!\n", jackpot);
                player_money = player_money + jackpot;
                jackpot = 10000; // Reset jackpot
            } else {
                // 12: Regular win
                printf("You won $%d!\n", winnings);
                player_money = player_money + winnings;
            }
        } else {
            // 13: Player lost
            printf("Sorry, you lost this round.\n");
        }

        // 14: Print new score
        update_score(0); // 0 is a placeholder, just prints status
        
        // 15: (loop continues)
    }

    // 16: Game over
    printf("\n--- GAME OVER ---\n");
    if (player_money < SPIN_COST) {
        // 17: Out of money
        printf("You're out of money!\n");
    }
    printf("Final score: $%d\n", player_money);

    // 18: End of main
    return 0;
}

/**
 * Prints the welcome message and rules
 */
void print_welcome() {
    printf("*****************************************\n");
    printf("* Welcome to the C Slot Machine!   *\n");
    printf("*****************************************\n");
    printf("Symbols: 1 2 3 4 5 6 | 7 = JACKPOT\n");
    printf("Payouts:\n");
    printf("  Two matching: 5x your bet\n");
    printf("  Three matching: 50x your bet\n");
    printf("  Three 7s (7 7 7): The JACKPOT!\n");
    printf("*****************************************\n\n");
}

/**
 * Gets and validates the player's bet
 */
int get_bet() {
    int bet;
    while (1) {
        printf("You have $%d. Jackpot is $%d.\n", player_money, jackpot);
        printf("Enter your bet (Min %d, 0 to quit): ", SPIN_COST);
        scanf("%d", &bet);

        if (bet == 0) {
            return 0; // Player quits
        }
        if (bet < SPIN_COST) {
            printf("Your bet must be at least %d.\n", SPIN_COST);
        } else if (bet > player_money) {
            printf("You don't have enough money for that bet.\n");
        } else {
            return bet; // Valid bet
        }
    }
}

/**
 * "Spins" the reels by generating 3 random numbers
 */
void spin_reels(int *r1, int *r2, int *r3) {
    // rand() % 7 gives a number from 0-6. Add 1 to get 1-7.
    *r1 = (rand() % 7) + 1;
    *r2 = (rand() % 7) + 1;
    *r3 = (rand() % 7) + 1;
}

/**
 * Prints the reel results in a nice format
 */
void print_reels(int r1, int r2, int r3) {
    printf("\n+---+---+---+\n");
    printf("| %d | %d | %d |\n", r1, r2, r3);
    printf("+---+---+---+\n\n");
}

/**
 * Calculates the winnings based on the reel results
 */
int calculate_winnings(int r1, int r2, int r3, int bet) {
    if (r1 == 7 && r2 == 7 && r3 == 7) {
        // Jackpot
        return jackpot;
    }
    if (r1 == r2 && r2 == r3) {
        // Three of a kind (non-jackpot)
        return bet * 50;
    }
    if (r1 == r2 || r2 == r3 || r1 == r3) {
        // Two of a kind
        return bet * 5;
    }
    
    // No win
    return 0;
}

/**
 * Simple function to print the player's status
 */
void update_score(int winnings) {
    // Note: 'winnings' param is not used here,
    // but is used in the Reaching Defs analysis
    // to show a variable being passed.
    printf("-----------------------------------------\n");
    printf("Current Money: $%d\n", player_money);
    printf("Current Jackpot: $%d\n", jackpot);
    printf("-----------------------------------------\n\n");
    sleep(1);
}
