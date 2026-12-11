# AI and Optical Pipeline

## Context
The system needs to be able to detect people from its operating altitude of 40-50m. It needs to be able to "see" them on the ground, identify them as people and record their co-ordinates. This information needs to be accessible from a ground station.

## Considered Options
* On-board (Edge) AI Processing
* Ground Station AI Processing

## Pros and Cons of Considered Options

### On-board (edge) AI Processing
* Pro - Having the AI run onboard the UAS means it can process every raw frame from the camera directly, and only transmit low-bandwidth MAVLink text and GPS packets
* Pro Over rough terrain, live video links are likely to break up and drop packets. Having the AI process the frames directly on-board means people on the ground will not be missed due to poor bandwidth
* Pro - The Raspberry Pi 5 running the AI can interact directly with the ArduPlane autopilot, allowing the aircraft to loiter around people the AI detects          automatically, lessening the need for manual interaction with the UAS
* Con - Increased SWaP-C penalty - Having the Raspberry Pi 5 and AI HAT+ on-board the UAS adds approximately 76g of weight. Additionally, the AI setup draws power from the UAS battery, reducing flight time and requiring the installation of a 5V/5A BEC capacitor, adding another 5g of weight.

 ### Ground Station AI Processing
 * Pro - Having a laptop/tablet as a ground station allows for greater processing power and person detection, as it has greater RAM than a Raspberry Pi and can run more complex AIs
 * Pro - As the AI would be running on the ground station, the Raspberry Pi's AI HAT could be removed from the project entirely. This would reduce the cost of the project, and also remove approximately 30g of weight. Additionally, the Raspberry Pi's workload would be reduced, now only needing to transmit the camera system's video feed rather than having to process it first
 * Con - The AI would rely on the video feed being transmitted from the UAS. Over rough or mountainous terrain, the video feed could lose quality and drop out,     meaning the AI could struggle to detect people or fail to detect them entirely
 * Con - Separating the AI from the UAS would require manual input whenever a person is detected, in order to have the drone loiter around them and record its      co-ordinates

## Decision
I chose to have the processing be done on-board the UAS. While there are advantages of removing the requirement for the Raspberry Pi to run the AI, the main purpose of the entire system is to detect people. Therefore, I am willing to accept compromises in weight and cost, in order to increase the AIs detection capability.
