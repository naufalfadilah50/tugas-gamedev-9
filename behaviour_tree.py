class BTNode:
    def run(self, state):
        raise NotImplementedError


class BTCondition(BTNode):
    def __init__(self, name, func):
        self.name = name
        self.func = func

    def run(self, state):
        result = "SUCCESS" if self.func(state) else "FAILURE"
        print(f"   [Condition] {self.name} -> {result}")
        return result


class BTAction(BTNode):
    def __init__(self, name, status="SUCCESS"):
        self.name = name
        self.status = status

    def run(self, state):
        print(f"   [Action]    Menjalankan {self.name} -> {self.status}")
        return self.status


class BTSequence(BTNode):
    """Menjalankan semua child berurutan; berhenti jika ada FAILURE atau RUNNING."""
    def __init__(self, name, children):
        self.name = name
        self.children = children

    def run(self, state):
        for child in self.children:
            status = child.run(state)
            if status != "SUCCESS":
                return status
        return "SUCCESS"


class BTSelector(BTNode):
    """Mencoba alternatif berurutan; berhenti jika ada SUCCESS atau RUNNING."""
    def __init__(self, name, children):
        self.name = name
        self.children = children

    def run(self, state):
        for child in self.children:
            status = child.run(state)
            if status in ("SUCCESS", "RUNNING"):
                return status
        return "FAILURE"


def demo_behaviour_tree():
    print("=" * 55)
    print("2. BEHAVIOUR TREE (SURVIVAL NPC)")
    print("=" * 55)

    # Branch 1: Bertahan hidup dengan Medkit
    heal_branch = BTSequence("HealSequence", [
        BTCondition("HP < 30?", lambda s: s["hp"] < 30),
        BTCondition("Punya Medkit?", lambda s: s["medkit"] > 0),
        BTAction("HEAL_USING_MEDKIT", status="RUNNING")
    ])

    # Branch 2: Mundur jika sekarat tanpa Medkit
    retreat_branch = BTSequence("RetreatSequence", [
        BTCondition("HP < 30?", lambda s: s["hp"] < 30),
        BTAction("RETREAT_TO_COVER", status="SUCCESS")
    ])

    # Branch 3: Serang musuh jika dekat dan ada peluru
    combat_branch = BTSequence("CombatSequence", [
        BTCondition("Musuh Dekat (< 10m)?", lambda s: s["distance"] < 10),
        BTCondition("Ammo > 0?", lambda s: s["ammo"] > 0),
        BTAction("ATTACK_ENEMY", status="SUCCESS")
    ])

    # Branch 4: Fallback (cari sumber daya)
    scavenge_action = BTAction("SCAVENGE_RESOURCES", status="SUCCESS")

    # Root Selector
    root = BTSelector("RootSelector", [
        heal_branch,
        retreat_branch,
        combat_branch,
        scavenge_action
    ])

    test_states = [
        {"hp": 25, "medkit": 1, "ammo": 10, "distance": 5},
        {"hp": 75, "medkit": 0, "ammo": 8, "distance": 6},
    ]

    for i, state in enumerate(test_states, 1):
        print(f"Skenario {i} | State: {state}")
        final_status = root.run(state)
        print(f"   -> Status Akhir Tree: {final_status}\n")


if __name__ == "__main__":
    demo_behaviour_tree()