# Search and Rescue UAS

## Overview
This project is a comparatively simple and cheap Uncrewed Aerial System, designed to autonomously detect people and record their GPS co-ordinates.

The system consists of off-the-shelf components, which can be easily purchased online. It has been assembled entirely by myself, a mere hobbyist. The system can therefore be created by almost anyone, at a far lower price than commercial SAR UASs, making it ideal for an organisation composed of volunteers which relies on donations to continue operating.

The intended use of this project is to aid lowland and mountain rescue charities in locating and rescuing people who have encountered difficulty or become injured. In Northern Ireland, the Community Rescue Service, a registered charity, is the only accredited lowland search and rescue organisation in the entire region. As a charity, they rely on public donations and therefore have limited funds. I believe this project could be of great use to them.

## System Architecture

### Architecture Design Records 
* **[Airframe Selection](docs/adr/ADR-001-airframe-selection.md)**
* **[AI and Optical Pipeline](docs/adr/ADR-002-ai-and-optical-pipeline.md)**
* **[Power Distribution and Isolation](docs/adr/ADR-003-power-distribution-and-isolation.md)**
* **[Camera and Lens Selection](docs/adr/ADR-004-camera-and-lens-selection.md)**
* **[Autopilot and Telemetry](docs/adr/ADR-005-autopilot-and-telemetry.md)**
  
### System Architecture Diagram
![System Architecture Diagram](docs/images/system-architecture-diagram.png)

### Bill of Components
![System Architecture Diagram](docs/images/bill-of-components.png)

## License & Attribution

This project's original software, MAVLink autonomy controller, system architecture diagrams, and Architecture Decision Records (ADRs) are released under the **MIT License** — see the [LICENSE](LICENSE) file for full details.

If you use, fork, or build upon this work, please retain the original copyright notice and credit the author:

> **Conn Ashby** (2026). *Search and Rescue UAS*. GitHub: [https://github.com/ConnAshby/Search-and-Rescue-UAS]
