"""Política de adquisición intercambiable: futura interfaz para TFI de Emma."""
from typing import Protocol
class AcquisitionPolicy(Protocol):
    def due(self,t,last,uncertainty=None)->bool: ...
class Periodic:
    def __init__(self,period):self.period=period
    def due(self,t,last,uncertainty=None):return t-last>=self.period-1e-9
