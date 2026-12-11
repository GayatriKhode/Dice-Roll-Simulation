
import random
import csv
from collections import Counter
import matplotlib.pyplot as plt

TRIALS = 10000

def roll_two_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    return die1 + die2

def main():
    results = [roll_two_dice() for _ in range(TRIALS)]
    counts = Counter(results)

    print("DICE ROLL SIMULATION")
    print("Total Rolls:", TRIALS)
    print("\nSum | Count | Empirical | Theoretical")

    ways = {
        2:1, 3:2, 4:3, 5:4, 6:5, 7:6,
        8:5, 9:4, 10:3, 11:2, 12:1
    }

    with open("probability_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Sum", "Count", "Empirical", "Theoretical"])

        for total in range(2, 13):
            empirical = counts[total] / TRIALS
            theoretical = ways[total] / 36

            print(total, counts[total],
                  round(empirical, 4),
                  round(theoretical, 4))

            writer.writerow([
                total, counts[total],
                empirical, theoretical
            ])

    sums = list(range(2, 13))
    empirical = [counts[s] / TRIALS for s in sums]
    theoretical = [ways[s] / 36 for s in sums]

    plt.plot(sums, empirical, marker="o",
             label="Empirical Probability")
    plt.plot(sums, theoretical, marker="s",
             label="Theoretical Probability")

    plt.xlabel("Sum of Two Dice")
    plt.ylabel("Probability")
    plt.title("Dice Roll Probability Comparison")
    plt.legend()
    plt.grid()
    plt.savefig("probability_graph.png")
    plt.show()

    print("\nSimulation completed successfully!")

if __name__ == "__main__":
    main()