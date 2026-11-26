import random


def demo_markov_system():
    print("=" * 55)
    print("4. MARKOV SYSTEMS (SURVIVAL NPC)")
    print("=" * 55)

    random.seed(42)
    states = ["SCAVENGE", "ATTACK", "RETREAT"]

    # Matriks probabilitas transisi (setiap baris berjumlah 1.0)
    transition = {
        "SCAVENGE": [0.60, 0.35, 0.05],
        "ATTACK":   [0.20, 0.70, 0.10],
        "RETREAT":  [0.50, 0.10, 0.40],
    }

    # Bagian A: Simulasi perpindahan state acak berbobot (10 langkah)
    print("A. Simulasi Transisi State (10 Step):")
    current_state = "SCAVENGE"
    for step in range(1, 11):
        current_state = random.choices(
            states,
            weights=transition[current_state],
            k=1
        )[0]
        print(f"   Step {step:2d}: {current_state}")

    # Bagian B: Perhitungan distribusi probabilitas matriks (5 langkah, tanpa NumPy)
    print("\nB. Distribusi Probabilitas State [SCAVENGE, ATTACK, RETREAT]:")
    matrix_P = [
        [0.60, 0.35, 0.05],
        [0.20, 0.70, 0.10],
        [0.50, 0.10, 0.40],
    ]
    distribution = [1.0, 0.0, 0.0]  # Mulai 100% di SCAVENGE

    for step in range(1, 6):
        next_dist = [0.0, 0.0, 0.0]
        for j in range(3):
            next_dist[j] = sum(distribution[i] * matrix_P[i][j] for i in range(3))
        distribution = next_dist
        formatted = [round(val, 4) for val in distribution]
        print(f"   Step {step}: {formatted}")


if __name__ == "__main__":
    demo_markov_system()