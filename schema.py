from typing import List, Dict

class Architecture:
    def __init__(self, services: List[str], dependencies: List[Dict[str, str]]):
        self.services = services  # List of services in the architecture
        self.dependencies = dependencies  # List of dependencies between services

class EvaluationResult:
    def __init__(self, architecture: Architecture, flaws: List[str], score: Dict[str, float]):
        self.architecture = architecture
        self.flaws = flaws
        self.score = score