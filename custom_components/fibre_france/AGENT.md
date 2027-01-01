# Fibre France — Agent Context

## Purpose
Fibre coverage of a town in France, from the open data of the Arcep: share of the premises that can be connected, and their number.

## Architecture

```
custom_components/fibre_france/
├── __init__.py       # Setup, unload
├── client.py         # What is asked to the service, and the reading of its answer (pure functions)
├── coordinator.py    # Polling; the reader in `entry.runtime_data`
├── config_flow.py    # Setup
├── sensor.py         # The sensors
├── diagnostics.py    # Counts only, nothing personal
├── const.py          # Constants, VERSION
└── icons.json        # Icons of the sensors
```

## Rules
- Read the root `CLAUDE.md` first.
- Only the code of the town is sent; the diagnostics do not hold it.
- To be told when the coverage moves, use the sensor in an automation:
- The answers are bounded (`MAX_BYTES`, `TIMEOUT`) and anything unexpected raises `UpdateFailed`: never an empty result shown as a real one.
- The tests mock the service: never call it from a test.
