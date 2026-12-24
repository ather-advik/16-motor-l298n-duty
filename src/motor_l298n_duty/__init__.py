from __future__ import annotations

def solve(target_v,supply_v,driver_drop_v):
    if supply_v<=0 or driver_drop_v<0 or target_v<0: raise ValueError("invalid voltage")
    available=supply_v-driver_drop_v
    if available<=0 or target_v>available: raise ValueError("target exceeds available voltage")
    return target_v/available
