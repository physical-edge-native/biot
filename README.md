# biot

**biot turns a room into a digital twin that small devices keep up to date.** Microcontrollers with distance sensors measure the shape of the room, compute it together on the devices themselves, and hand it to robot simulators and flow simulators.

biot uses the splitting library [Dyne](https://github.com/physical-edge-native/dyne): every device computes its own part of the room and exchanges only the values at the edges with its neighbours. biot was part of Dyne until December 2026.

> **Status: research prototype.** One real room has been measured (2026-11-21), in one night and without calibration. Since the move from Dyne, nothing has been run on boards again.

## One real room

| Real room (4.0 m × 2.6 m) | Its twin, computed on the devices |
|---|---|
| ![Six devices on cardboard boxes along the walls of a 4.0 m × 2.6 m room](docs/img/siteA/real.jpg) | ![The room shape computed by the six devices, in the web dashboard](docs/img/siteA/twin.jpg) |

Six ESP32 boards, each with a distance sensor of 8 × 8 zones (VL53L5CX) on a small servo ([one device](docs/img/siteA/device.jpg)), stood along the long walls. The room is split into 3 × 2 parts, one per device. The colour of the floor in the dashboard is a made-up temperature, not a measurement.

**How accurate is it?**

| | Simulator, same room and placement | Real room, 2026-11-21 |
|---|---|---|
| Mean distance from the computed walls to the measured walls | 7.7 mm | 49 mm (at most 100 mm) |
| The same, with the devices' own stands on the floor | – | 120 mm |
| Share of the visible surfaces recovered | – | 83 % |

The run in the real room was not compared bit for bit with the simulator. Likely causes of the gap: the sensors see the stands, the servo angles were not calibrated, the beams spread, and the devices were placed by hand.

## What the twin is used for

**A robot simulator.** The shape is written as USD. In Isaac Sim, a Unitree Go2 walks in the room with a pretrained policy; no policy has been trained in this room yet.

![Unitree Go2 walking in the twin of the real room, in Isaac Sim](docs/img/siteA/go2.jpg)

**A flow simulator.** The same shape becomes an OpenFOAM mesh that leaves out the cells inside walls and objects. The starting temperatures here are made up.

![OpenFOAM on the mesh made from the real room's shape, with made-up starting temperatures](docs/img/siteA/openfoam.png)

## Check without hardware

    bash scripts/ci-check.sh

This needs [Rust](https://rustup.rs/) (stable) with the `wasm32-unknown-unknown` target, and Python for some of the checks. It builds biot and runs every check that needs no hardware: among others, a room computed on several simulated devices must equal the same room computed on one device, bit for bit.

Commands for the single tools will follow when they have been tried again after the move. The [room tutorial](docs/en/tutorial-room.md) shows all steps with a made-up room.

## Limits

- Parts of the walls are not seen, and parts of the shape are wrong. More devices would probably help.
- The shape is two-dimensional: a slice of the room at the height of the sensors.
- For the shape alone, the LiDAR of a smartphone is often the simpler choice. What biot aims at is a twin that stays up to date and whose devices can form a sensor network with a robot in the room.
- We cannot yet claim that existing IoT devices are enough to make a twin.

## More

- [What a room twin costs and how long it takes](docs-site/results/room-twin-cost.md), [how the twin grows](docs-site/results/twin-growth.md) (simulator)
- [`EXPORTED_FROM_DYNE.md`](EXPORTED_FROM_DYNE.md): what moved from Dyne, and how its history was kept. biot uses Dyne's crates at one fixed commit.
- The project behind both: [Physical-Edge Native Architecture](https://physical-edge-native.github.io/)

## Licence

MIT OR Apache-2.0, as Dyne ([LICENSE-MIT](LICENSE-MIT), [LICENSE-APACHE](LICENSE-APACHE)).

*Written by an AI assistant (Claude Code) from Dyne's earlier README.*
