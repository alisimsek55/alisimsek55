<p align="center"><img src="assets/hero.webp" width="100%" alt="Ali Şimşek, Software Engineering student. The TAYGUN aircraft separates into its 501 parts and comes back together."></p>

<p align="center">
  Final-year Software Engineering student at OSTİM Technical University, Ankara (graduating 2027).<br>
  <b>Open to software engineering internships and junior roles.</b>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/ali-%C5%9Fim%C5%9Fek-701a88294">LinkedIn</a> ·
  <a href="https://github.com/PX4/PX4-Autopilot/issues/30130">PX4 bug report</a> ·
  <a href="https://launchpad-cyan-nu.vercel.app">Launchpad demo</a> ·
  <a href="README.tr.md">Türkçe</a>
</p>

## TAYGUN, a fixed-wing UAV

My capstone and TEKNOFEST team project. I work on flight simulation and software integration.

<!-- film -->

https://github.com/user-attachments/assets/d2413629-fadf-4f3b-bbf5-0b66458a3ad3

<!-- /film -->

<sub>The TAYGUN film: 79 seconds, 1080p, with sound. A Blender render of the CAD model, not flight footage.</sub>

- **Found a bug in PX4, the open-source autopilot.** In v1.18.0, a fixed-wing aircraft switched from Mission to Offboard flew along a line from latitude 0, longitude 0. I traced the cause and reported it with three simulation logs; another contributor's fix was [merged into PX4](https://github.com/PX4/PX4-Autopilot/pull/30271) ([my report](https://github.com/PX4/PX4-Autopilot/issues/30130)). [A small C++ check](https://github.com/alisimsek55/px4-log-regression) now catches that bug in a flight log and exits with an error if it is there.
- **800+ automated Python tests** run in CI on every push to the flight software.
- **PX4, Gazebo and QGroundControl working together over MAVLink**, with takeoff, return-to-launch and landing scenarios tested in simulation.
- **Camera feed to Python**: detection and tracking experiments on a virtual target in Gazebo.

<table>
  <tr>
    <td width="33%"><img src="https://raw.githubusercontent.com/alisimsek55/TAYGUN-Portfolio/main/media/flight-controller.webp" alt="Cube Orange+ flight controller"></td>
    <td width="33%"><img src="https://raw.githubusercontent.com/alisimsek55/TAYGUN-Portfolio/main/media/airframe.webp" alt="Flying through the fuselage frames"></td>
    <td width="33%"><img src="https://raw.githubusercontent.com/alisimsek55/TAYGUN-Portfolio/main/media/motor.webp" alt="Brushless motor assembling"></td>
  </tr>
  <tr>
    <td align="center"><sub>Cube Orange+ flight controller</sub></td>
    <td align="center"><sub>Through the fuselage frames</sub></td>
    <td align="center"><sub>Brushless motor</sub></td>
  </tr>
</table>

`PX4 SITL` `Gazebo` `ROS 2` `MAVLink` `QGroundControl` `Python` `C++` `OpenCV`  
**[See the TAYGUN repo](https://github.com/alisimsek55/TAYGUN-Portfolio)** (the flight code itself is in a private team repo)

## 3rd Floor, a walkable 3D model of my university

<!-- okul-film -->

<a href="https://github.com/alisimsek55/okul-3b/releases/tag/film"><img src="assets/okul-film.jpg" width="100%" alt="Play the 3rd Floor film: TAYGUN flies through a ring in the 3D atrium"></a>

<!-- /okul-film -->

<sub>The 3rd Floor film: 88 seconds, 1080p, with sound. Opens with real footage, then moves into the 3D model. [Full quality](https://github.com/alisimsek55/okul-3b/releases/tag/film)</sub>

The top floor of OSTİM Technical University, explored in the browser. No install needed. A three-person team project.

- **One walk, one 3D floor.** A single 12 min 40 s take with a 360° camera gave 1,732 camera positions. They guided a surface model built to scale, textured with the real photos.
- **Walk** through the classrooms, corridors and atrium, or teleport from the map.
- **Fly TAYGUN**, our UAV, through 38 rings around the whole floor.
- **Solve the poster mystery**: 11 posters, each hiding one letter.
- **Streams by area** instead of loading everything at once, on desktop and phone.

`PlayCanvas` `WebGL 2` `JavaScript` `Python` `Blender`
**[Open the 3D model](https://alisimsek55.github.io/okul-3b/)** (best on a computer, interface in Turkish)

## Launchpad, a token launch platform

[![CI](https://github.com/alisimsek55/launchpad/actions/workflows/ci.yml/badge.svg)](https://github.com/alisimsek55/launchpad/actions/workflows/ci.yml)

<a href="https://launchpad-cyan-nu.vercel.app"><img src="https://raw.githubusercontent.com/alisimsek55/launchpad/main/docs/screenshots/demo.gif" width="100%" alt="Launchpad demo: launching a token and trading it on the bonding curve"></a>

Smart contracts, an indexer and a trading interface, live on the Robinhood Chain testnet.

- **The last buy opens the real market.** One transaction fills the curve, creates a Uniswap v3 position and locks it, so the creator cannot pull the liquidity.
- **Closed an attack that could have blocked that step forever**, then wrote a [fuzz test](https://github.com/alisimsek55/launchpad/blob/main/packages/contracts/test/Manipulation.t.sol) that attacks it with random price manipulation.
- **Cut a full re-index to about 3 minutes** by measuring the delay, moving the service next to its database and reducing writes per block.

`Solidity` `Foundry` `TypeScript` `Next.js` `Ponder` `PostgreSQL`  
**[Code](https://github.com/alisimsek55/launchpad)** · **[Live demo](https://launchpad-cyan-nu.vercel.app)** (testnet; the first load can take about a minute)

## Computer vision

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/alisimsek55/el-yuz-takibi">Hand and face tracking</a></h3>
      <p>A desktop app that tracks landmarks from a webcam in real time. The neural networks run on their own thread and old frames are dropped, so the window stays responsive. Its tests need no camera.</p>
      <p><code>Python</code> <code>OpenCV</code> <code>MediaPipe</code></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/alisimsek55/bean-leaf-disease-cnn"><img src="assets/bean.jpg" alt="Bean leaves before and after background removal"></a>
      <h3><a href="https://github.com/alisimsek55/bean-leaf-disease-cnn">Bean leaf disease CNN</a></h3>
      <p>A 16-layer network built from scratch. It reached 96.6% validation accuracy, so I ran control experiments to find out why. It had partly learned which source each photo came from, and the README shows the evidence.</p>
      <p><code>PyTorch</code> <code>OpenCV</code> <code>scikit-learn</code></p>
    </td>
  </tr>
</table>

## About me

<p align="center"><img src="assets/terminal.svg?v=4" width="100%" alt="Terminal-style card: my black cat drawn in ASCII next to a short summary"></p>

I use AI-assisted development (Claude Code) every day, and I back it with tests and CI.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/languages-light.svg">
  <img src="assets/languages-light.svg" width="480" alt="Languages across my public repositories by bytes of code">
</picture>
