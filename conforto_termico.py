import pandas as pd
from dataclasses import dataclass
from typing import Callable, Dict, List

@dataclass
class Rule:
    name: str
    condition: Callable[[Dict[str, float]], bool]
    label: str

def classify(row, rules: List[Rule]):
    for r in rules:
        if r.condition(row):
            return r.label
    return "Confortável"

rules = [

    Rule(
        name="Muito Frio",
        condition=lambda r: r['temperatura'] < 10,
        label="Muito Frio"
    ),

    Rule(
        name="Muito Quente",
        condition=lambda r: r['temperatura'] > 35,
        label="Muito Quente"
    ),

    Rule(
        name="Muito Seco",
        condition=lambda r: r['umidade'] < 30,
        label="Muito Seco"
    ),

    Rule(
        name="Muito Úmido",
        condition=lambda r: r['umidade'] > 80,
        label="Muito Úmido"
    )
]

data = pd.DataFrame({
    'temperatura': [5, 22, 40, 28, 18],
    'umidade': [50, 45, 60, 85, 20]
})

data['classificacao'] = data.apply(lambda row: classify(row, rules), axis=1)

print(data)