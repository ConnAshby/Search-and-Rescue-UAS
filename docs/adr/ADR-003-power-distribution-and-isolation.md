# Power Distribution and Isolation

## Context
The Raspberry Pi, AI HAT and camera system requires a 5V power supply, drawing up to 5A during peak processing and MicroSD card writes. If the voltage dips below ~4.65V, the system may suffer a brownout reboot mid-flight, killing the AI.
A second potential issue is that the aircraft's flight systems can interfere with the Raspberry Pi system. Rapid current switching from the motor and electronic speed controller (ESC) generates voltage ripple, causing the voltage being supplied to the Raspberry Pi to fluctuate. Additionally, high-frequency transmitters, such as the VTX and radio receiver can create electromagnetic interference, distorting telemetry and person detection packets to be lost during transmission.

## Considered Options
* Separate batteries for flight and Raspberry Pi systems
* Single battery for entire UAS, with a BEC (battery eliminator circuit) to regulate power supply to the Raspberry Pi system
* Powering the Raspberry Pi system from the flight controller (FC) via the built-in 5V rail

## Pros and Cons of Considered Options

### Separate batteries for flight and Raspberry Pi systems
* Pro - Raspberry Pi has its own electrical supply, entirely isolated from that of the flight systems thus completely eliminating the risk of brownouts due to dips in voltage
* Con - Severe SWaP-C penalty, adding anywhere between 100-200g of weight depending on the battery chosen. An additional battery would also drastically reduce space in the electronics bays.
* Con - Having two batteries of different capacities/voltages will create an imbalance in runtimes, meaning the Raspberry Pi system could lose power before the flight has completed. It also complicates charging in the field, with different charging times and connectors.

### Single battery for entire UAS, with BEC to regulate power to the Raspberry Pi
* Pro - Using a single battery to power both flight and Raspberry Pi systems reduces SWaP-C penalties and simplifies charging/operation times
* Pro - Having the same battery connected to the Raspberry Pi and the flight controller allows for monitoring of power levels in ArduPlane, which can send battery information to the ground station
* Con - Aforementioned risks of brownout due to voltage loss during moments of high power draw from the flight systems, e.g. when the motor is set to full throttle
* Con - Requires soldering a 5V/5A BEC and a 1000uF 35V low-ESR capacitor to the battery pads on the FC, increasing the complexity of the project

### Powering the Raspberry Pi system from the FC via the built-in 5V rail
* Pro - Extremely minimal SWaP-C penalties, in weight or cost, as the only hardware requirements would be the two wires between the 5V and GND pins
* Con - Greatly increases the risk of brownout, as the FC's 5V BEC is shared between the servos for the control surfaces, the GPS module and the radio receiver, leaving insufficient current margins for the onboard AI system

## Decision
After careful consideration, I have decided to use a single battery to power both the flight and AI systems. This setup will unify charging times, as only one type of battery will need to be charged, and will ensure flight time and AI operations are of the identical lengths. It will also allow the remaining power levels to be sent directly to the ground station, increasing situational awareness for the operator.
It does introduce complexity into the project in the form of soldering, which is at odds with one of its main goals; that is, to be relatively simple to create. However, the soldering techniques required are quite simple, and are standard for custom UAS builds. The SWaP-C and operational benefits of a single, unified power supply are a worthy trade-off for this modest increase in complexity.
