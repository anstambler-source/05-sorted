from dataclasses import dataclass, field

@dataclass(unsafe_hash=True, order=True)
class Student:
    id: int
    name: str = field(compare=False) # pri sravnenii objektov po etim polyam ne sravnivat
    score: int = field(compare=False)
