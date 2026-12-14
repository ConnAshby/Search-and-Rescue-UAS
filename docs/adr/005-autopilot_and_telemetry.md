# Context
The aircraft requires autonomous flight control, capable of following precise "lawnmower" survey grids while maintaining a constant altitude and airspeed. The exact altitude and airspeed will be defined by the user and depend on the search profile; if searching in mountainous terrain, more altitude may be required to prevent the drone impacting the terrain; if the weather is predicted to degrade, the airspeed may be increased to search more quickly. 
Additionally, the flight controller (FC) must maintain a low-latency, bidirectional data link with the Raspberry Pi (RPi), so the AI system can read real-time GPS/telemetry data to geotag locations of detected people and control the flight of the drone (e.g. switching to loiter mode when a person is detected).

## Considered Options
* ArduPilot + MAVLink
* iNav + MSP
* PX4 + MAVLink

## Pros and Cons of Considered Options
### ArduPilot + MAVLink
* Pro - Native support from the AtomRC F405 Navi, the FC which comes pre-installed on the AtomRC Dolphin. This means the drone can have full autonomous capabilities, e.g. built-in survey grids, automated take-off and landing profiles, and automated flight tuning.
* Pro - Native support from the pre-installed F405 Navi FC means a new FC does not need to be purchased, saving money and improving the project's SWaP-C profile.
* Pro - Built-in terrain following prevents the drone from flying into rising ground (e.g. hillsides, mountains),  or climbing above the chosen altitude when flying over valleys
* Con - While the AtomRC F405 Navi does have native support for ArduPilot, it does not come pre-installed. This requires more initial software configuration, increasing the complexity of the project.
