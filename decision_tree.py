class DTAction:
    def __init__(self, action_name):
        self.action_name = action_name

    def make_decision(self, state):
        return self.action_name


class DTDecision:
    def __init__(self, condition, true_node, false_node):
        self.condition = condition
        self.true_node = true_node
        self.false_node = false_node

    def make_decision(self, state):
        if self.condition(state):
            return self.true_node.make_decision(state)
        return self.false_node.make_decision(state)


def demo_decision_tree():
    print("=" * 55)
    print("1. DECISION TREE (SURVIVAL NPC)")
    print("=" * 55)

    # Action Nodes
    heal = DTAction("HEAL (Gunakan Medkit)")
    retreat = DTAction("RETREAT (Mundur Menjauhi Musuh)")
    attack = DTAction("ATTACK (Serang Musuh)")
    reload_ammo = DTAction("RELOAD (Isi Ulang Amunisi)")
    scavenge = DTAction("SCAVENGE (Cari Sumber Daya / Patrol)")

    # Decision Nodes (disusun dari bawah ke atas)
    medkit_check = DTDecision(lambda s: s["medkit"] > 0, heal, retreat)
    ammo_check = DTDecision(lambda s: s["ammo"] > 0, attack, reload_ammo)
    distance_check = DTDecision(lambda s: s["distance"] < 10, ammo_check, scavenge)
    root = DTDecision(lambda s: s["hp"] < 30, medkit_check, distance_check)

    # Uji beberapa skenario kondisi NPC
    scenarios = [
        {"hp": 70, "ammo": 15, "medkit": 1, "distance": 5},
        {"hp": 20, "ammo": 10, "medkit": 2, "distance": 6},
        {"hp": 25, "ammo": 5, "medkit": 0, "distance": 4},
        {"hp": 80, "ammo": 0, "medkit": 1, "distance": 8},
        {"hp": 90, "ammo": 12, "medkit": 1, "distance": 20},
    ]

    for i, state in enumerate(scenarios, 1):
        decision = root.make_decision(state)
        print(f"Skenario {i} | State: {state}")
        print(f"   -> Keputusan: {decision}\n")


if __name__ == "__main__":
    demo_decision_tree()