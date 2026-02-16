from typing import Dict



class Patients:
    def __init__(self):
        self.patients: Dict[int, Patients] = {}
    
    