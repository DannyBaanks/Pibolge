# Pibolge v2.0 — Intérprete Malbolge Classic & Unshackled en Pitón

[![Version](https://img.shields.io/badge/version-2.0-blue.svg)](https://github.com/DannyBaanks/Pibolge)
[![Pitón](https://img.shields.io/badge/lenguaje-Pitón-yellow.svg)](https://github.com/DannyBaanks/PITON)
[![Gate](https://img.shields.io/badge/gate-48%20steps%20PASS-brightgreen.svg)]()

Intérprete de Malbolge Classic y Unshackled (3^19) escrito en [Pitón](https://github.com/DannyBaanks/PITON) —
el lenguaje de Danny que traduce Python a español. Pibolge es el miembro "vive
dentro de tu propio lenguaje" de la familia -bolge y forma parte de la **Flota de Consenso Multi-Oráculo v2.0**.

## Ejecutar

Requiere el intérprete Pitón (`pip install -e .` en el repo PITON):

```powershell
piton ejecutar pibolge.piton fixture.mal
```

o directo con Python:

```powershell
py -m piton.cli ejecutar pibolge.piton fixture.mal
```

## Gate verificado

`fixture.mal` (hello_classic canónico):

```text
stdout hex: 48 65 6c 6c 6f 2c 20 77 6f 72 6c 64 2e 0a
stderr:     {"final":{"a":19758,"c":85,"d":63},"halt_reason":"VInstruction","output_len":13,"status":"HALTED","steps":48}
```

Byte-exact vs Rustbolge, Swiftbolge, Javolge, Cobolge, Wasmbolge y
Fortranbolge.

## Unshackled 3^19

`pibolge19.piton` is the complete Unshackled 3^19 runtime: lazy memory,
base-9 crazy, third rotation, region offsets, XLAT encryption, and EOF
`END-1`. The Classic runtime above remains unchanged.

## Notas de Pitón

- Los métodos de objetos nativos (`bytes`, `dict`, `list`, archivos) usan sus
  nombres Python en inglés: `read`, `write`, `append`, `get`.
- `min` y `max` no tienen alias Pitón: `rango` sí pero `maximo` no.
- El CLI `piton ejecutar` pasa `sys.argv` incluyendo el script como `[0]`.
