def clamp(value):
    return max(0.0, min(1.0, value))


def low_health(hp):
    return clamp((50 - hp) / 30)


def medium_health(hp):
    return max(0.0, 1.0 - abs(hp - 50) / 30)


def high_health(hp):
    return clamp((hp - 50) / 30)


def enemy_near(distance):
    return clamp((10 - distance) / 8)


def fuzzy_decision(hp, distance):
    low = low_health(hp)
    medium = medium_health(hp)
    high = high_health(hp)
    near = enemy_near(distance)

    scores = {
        "RETREAT": round(min(low, near), 4),
        "DEFEND": round(min(medium, near), 4),
        "ATTACK": round(min(high, near), 4),
    }

    if max(scores.values()) == 0:
        return "SCAVENGE", scores

    # Prioritas jika terjadi nilai seri (tie)
    priority = {"RETREAT": 3, "DEFEND": 2, "ATTACK": 1}
    action = max(scores, key=lambda a: (scores[a], priority[a]))
    return action, scores


def demo_fuzzy_logic():
    print("=" * 55)
    print("3. FUZZY LOGIC (SURVIVAL NPC)")
    print("=" * 55)

    test_cases = [
        (35, 4),   # Kasus tie antara RETREAT & DEFEND
        (85, 3),   # HP tinggi, musuh dekat -> ATTACK
        (50, 15),  # Musuh jauh -> SCAVENGE
    ]

    for hp, dist in test_cases:
        action, scores = fuzzy_decision(hp, dist)
        print(f"Input: HP={hp}, Jarak Musuh={dist}m")
        print(f"   -> Fuzzy Scores : {scores}")
        print(f"   -> Keputusan    : {action}\n")


if __name__ == "__main__":
    demo_fuzzy_logic()