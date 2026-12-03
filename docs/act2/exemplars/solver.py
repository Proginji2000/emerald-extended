"""Modèle logique autonome de l'énigme C2.3 ; aucune donnée moteur."""
POSITIONS = frozenset('ABC')
CAP = frozenset('AB')
HALTE = frozenset('BC')
CHENAL = frozenset('BC')
REQUIRED = frozenset({'cap_alignment', 'cap_base', 'test_date', 'halt_log', 'halt_alignment'})


def candidates(cap=True, halte=True, chenal=True):
    possible = POSITIONS
    for enabled, allowed in ((cap, CAP), (halte, HALTE), (chenal, CHENAL)):
        if enabled:
            possible = possible & allowed
    return possible


def propose(evidence, choice):
    if not REQUIRED <= set(evidence):
        return 'preuves_incompletes'
    if choice not in POSITIONS:
        return 'choix_invalide'
    return 'plan' if choice in candidates() else 'refus_sans_pose'


def verify(plan, inspected):
    return bool(plan and inspected)


if __name__ == '__main__':
    print('Solution :', ', '.join(sorted(candidates())))
