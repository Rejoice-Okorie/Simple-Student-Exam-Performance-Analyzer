import numpy as np
import matplotlib.pyplot as plt


def analyze_scores(scores):
    """Calculate basic statistics from student scores."""

    average = np.mean(scores)
    highest = np.max(scores)
    lowest = np.min(scores)
    variance = np.var(scores)
    standard_deviation = np.std(scores)

    return average, highest, lowest, variance, standard_deviation


def plot_scores(names, scores):
    """Display student scores in a bar chart."""

    plt.bar(names, scores)
    plt.title("Student Exam Performance")
    plt.xlabel("Students")
    plt.ylabel("Scores")
    plt.ylim(0, 100)
    plt.show()


def main():
    names = ["John", "Mary", "David", "Sarah", "Peter"]

    scores = np.array([75, 85, 60, 90, 70])

    results = analyze_scores(scores)

    print("EXAM PERFORMANCE ANALYSIS")
    print("-------------------------")
    print("Average:", results[0])
    print("Highest score:", results[1])
    print("Lowest score:", results[2])
    print("Variance:", results[3])
    print("Standard deviation:", results[4])

    plot_scores(names, scores)


if __name__ == "__main__":
    main()
