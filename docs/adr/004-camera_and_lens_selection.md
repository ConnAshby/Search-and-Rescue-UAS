# Camera and Lens Selection

## Context
In order to capture a video feed for the AI to "see", so it may detect people, the Raspberry Pi requires a camera module, and a lens. Mounting the camera system to an aircraft creates specific challenges, such as stabilising the camera and focusing the lens, to ensure the AI gets as clear an image of people on the ground as it can.

## Considered Options
### Camera Modules
* Raspberry Pi AI Camera (Sony IMX500)
* Raspberry Pi High Quality Camera (Sony IMX477)
* Raspberry Pi Global Shutter Camera (Sony IMX296)

### Lenses (Compatible with considered camera modules)
* Raspberry Pi 6mm Wide-Angle Lens (SC15618)
* Arducam 8mm Lens (LN039)
* Arducam 12mm Telephoto Lens (LN044)

## Pros and Cons of Considered Camera Modules
### Raspberry Pi AI Camera
* Pro - The module uses the Sony IMX500 Intelligent Vision Camera, allowing for AI processing without the need for the AI HAT - improving the system's SWaP-C profile
* Con - Wide-angle lens (78.3° FOV) cannot be swapped. At operating altitude (40-50m), people would shrink to only a few pixels - virtually unrecognisable to the AI

### Raspberry Pi High Quality Camera
* Pro - Very high 12.3MP resolution allows for high-quality images, greatly aiding the AI's ability to detect people
* Con - Uses a rolling shutter. At the speeds a fixed-wing aircraft operates, this shutter will warp images and introduce motion smear, requiring vastly increased processing power from the AI and physical

### Raspberry Pi Global Shutter Camera
* Pro - The global shutter captures every pixel simultaneously, completely eliminating the image quality problems of a rolling shutter at high speeds
* Con - Low resolution (1.6MP) requires a longer focal length lens to ensure people are large enough in the frame for the AI to detect, increasing SWaP-C profile

## Pros and Cons of Considered Lenses
Metrics such as Focal Length, Ground Swath Width, Ground Sample Distance, Grid Spacing, Pixel Density will be found in this section. Please refer to the Optical Calculations section for exact definitions and formulas.
### Raspberry Pi 6mm Wide-Angle Lens
* Pro - Covers ground quickly -  The lens' 63° FOV provides a 1.03cm/px ground sample distance
* Pro - Allows for ~7 AI scans per pass, the most of any of the considered lenses, greatly increasing the AI's chances of correctly identifying people
* Pro - Compact dimensions and small CS mount provide the best balance between SWaP-C penalties and optical performance
* Con - The wide FOV introduces distortion in the corners of the image, negatively impacting the AI's ability to detect people there

### Arducam 8mm Lens
* Pro - Provides a higher pixel density (~77px) for partially obscured targets, e.g. people in tall grass or between rocks
* Pro - Longer focal length reduces distortion in the corners of the image
* Con - Scans ground 25% slower per full battery charge than the 6mm lens
* Con - C/CS mount versions of the lens are virtually impossible to source in the UK, requiring one to be imported from Europe and greatly increasing cost

### Arducam 12mm Lens
* Pro - Longest focal length of considered lenses grants it superior pixel density (~115px)
* Con - Narrows ground swatch width by 50% compared to the 6mm lens, doubling required flight passes to ensure the AI can accurately detect them
* Con - Long focal length increases its susceptibility to motor vibrations and turbulence, decreasing the quality of the video feed

## Decision
I decided to use the combination of the Raspberry Pi High Quality Camera module, paired with the 6mm Wide-Angle Lens. While the Global Shutter camera eliminates issues relating to the other cameras' rolling shutters, its lack of resolution makes it unsuitable for aerial imaging. The AI camera does not allow for lenses other than the built-in option to be equipped. The High Quality camera is therefore the best option for the AI to detect people.
As for the lenses, the 6mm offers the best balance between the amount of pixels per frame, and the amount of ground seen by the camera. It also has the best SWaP-C profile. While there are image quality issues in the corner of the image, the wide angle of the lens helps to ameliorate further quality issues by reducing the effects of turbulence and motor vibrations.

## Optical Calculations
### Definition of mathematical terms
* Ground Swath Width (GSW) - The horizontal width of the strip of ground the camera can see through the lens at any one time (measured in metres)
* Along-Track Footprint - The vertical length of the strip of ground visible in the direction of flight (measured in metres)
* Grid Spacing - The perpendicular distance between two adjacent parallel flight lines in the drone's "lawnmower" search pattern, measured in metres (m)
* Side Overlap - The amount of ground per pass that is rescanned from the previous pass, to ensure targets are not missed on the edge of the search pattern (measured as a percentage)
* Ground Sample Distance - The physical width of one pixel projected onto the ground, (measured in centimetres per pixel, cm/px)
* Time in Frame - The amount of time a stationary subject remains in the camera's field of view ( measured in seconds)
* Pixel Pitch - The centre-to-centre physical width of a single pixel on the camera's sensor (measured in µm)

### Input Constants
* Optimal operating altitude (H) - 40 m
* Optimal cruise velocity (v) - 40 mph (≈17.88 m/s)
* Pixel Pitch (p) - 1.55 µm (On Sony IMX477 sensor, used by chosen RPi HQ camera)
* Sensor Resolution ($N_x$ X $N_y$) - 4056 X 3040 px
* Lens Focal Length (f) - 6 mm
* Side Overlap - 20%

### Core Formulas
**1. Ground Sample Distance ($\text{GSD}$):**

$$\text{GSD} = \frac{H \times p}{f} \times 100$$

**2. Ground Swath Width ($W_{\text{ground}}$):**

$$W_{\text{ground}} = \frac{\text{GSD} \times N_x}{100}$$

**3. Along-Track Footprint ($L_{\text{ground}}$):**

$$L_{\text{ground}} = \frac{\text{GSD} \times N_y}{100}$$

**4. Grid Spacing ($S_{\text{grid}}$):**

$$S_{\text{grid}} = W_{\text{ground}} \times (1 - \text{Overlap})$$

**5. Time in Frame ($t_{\text{frame}}$):**

$$t_{\text{frame}} = \frac{L_{\text{ground}}}{v}$$

---

### Worked Values for Chosen 6mm Lens ($H = 40\text{ m}$, $v = 40\text{ mph} \approx 17.88\text{ m/s}$)

**1. Ground Sample Distance ($\text{GSD}$):**

$$\text{GSD} = \frac{40 \times 1.55 \times 10^{-6}}{0.006} \times 100 = \mathbf{1.03\text{ cm/px}}$$

**2. Ground Swath Width ($W_{\text{ground}}$):**

$$W_{\text{ground}} = \frac{1.033 \times 4056}{100} = \mathbf{41.9\text{ m}}$$

**3. Along-Track Footprint ($L_{\text{ground}}$):**

$$L_{\text{ground}} = \frac{1.033 \times 3040}{100} = \mathbf{31.4\text{ m}}$$

**4. Grid Spacing ($S_{\text{grid}}$):**

$$S_{\text{grid}} = 41.9 \times (1 - 0.20) = \mathbf{33.5\text{ m}}$$

**5. Time in Frame ($t_{\text{frame}}$):**

$$t_{\text{frame}} = \frac{31.4}{17.88} = \mathbf{1.76\text{ s}}$$


## Worked Values
For RPi HQ camera (Sony IMX477 sensor) and RPi 6mm Wide-Angle Lens, at 40 m altitude and 40 mph velocity

**Ground Sample Distance ($\text{GSD}$):**
$$
\text{GSD} = \frac{40 \times 1.55 \times 10^{-6}}{0.006} \times 100 = \mathbf{1.03\text{ cm/px}}
$$

**Ground Swath Width ($W_{\text{ground}}$):**
$$
W_{\text{ground}} = \frac{1.033 \times 4056}{100} = \mathbf{41.9\text{ m}}
$$

**Along-Track Footprint ($L_{\text{ground}}$):**
$$
L_{\text{ground}} = \frac{1.033 \times 3040}{100} = \mathbf{31.4\text{ m}}
$$

**Grid Spacing ($S_{\text{grid}}$):**
$$
S_{\text{grid}} = 41.9 \times (1 - 0.20) = \mathbf{33.5\text{ m}}
$$

**Time in Frame ($t_{\text{frame}}$):**
$$
t_{\text{frame}} = \frac{31.4}{17.88} = \mathbf{1.76\text{ s}}
$$
