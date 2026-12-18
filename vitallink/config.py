from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    seed: int = 42
    dt: float = 5.0                 # segundos simulados por paso
    ranging_period: float = 10.0
    telemetry_period: float = 15.0
    range_limit: float = 1600.0     # hipótesis, no especificación SX1280
    telemetry_limit: float = 3500.0
    range_sigma: float = 5.0
    nlos_sigma: float = 9.0
    nlos_bias: float = 12.0
    accel_sigma: float = 0.04
    origin_lat: float = -39.5875
    origin_lon: float = -71.4313
    half_width: float = 1300.0
    half_height: float = 1000.0

CONFIG = Config()
