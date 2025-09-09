from dataclasses import dataclass
from typing import List, Dict

@dataclass
class CreditState:
    balance: float
    accumulated_interest: float
    history: List[Dict[str, float]]