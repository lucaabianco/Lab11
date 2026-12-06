from dataclasses import dataclass


@dataclass
class Stazione:
    id : int
    nome : str
    localita : str
    altitudine : int
    binari : int
    attiva : int


    def __str__(self):
        print(f"[{self.id}] {self.nome} ({self.localita})")

    def __hash__(self) -> int:
        return hash(self.id)