# motor-l298n-duty

An ideal voltage-ratio estimate for the PWM duty needed to reach a target motor-terminal voltage after a specified driver drop.

## How it works

It computes target_v/(supply_v − driver_drop_v) and rejects an impossible target or nonpositive available voltage.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m motor_l298n_duty "{"target_v":6,"supply_v":9,"driver_drop_v":2}"
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

This estimate ignores motor back-EMF, load, current dependence of the L298N drop, switching losses, heating, and supply sag. It does not choose safe hardware settings; measure the actual driver and motor under supervised test conditions.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
