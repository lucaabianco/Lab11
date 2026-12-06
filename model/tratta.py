from dataclasses import dataclass


@dataclass
class Tratta:
    id : int
    id_stazione1 : int
    id_stazione2 : int
    distanza : float
    tipo : str
    durata : float
    anno: int



    def __hash__(self) -> int:
        return hash(self.id)