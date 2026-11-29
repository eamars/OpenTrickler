# OpenTrickler Initialization Guide

![final_product](Resources/opentrickler_v2_rendered_raw.png)

## Pre-requisite

Below are pre-requisite steps you need to follow before continue.

1. [OpenTrickler assembly](assembly.md)

2. [Firmware deployment](https://github.com/eamars/OpenTrickler-RP2040-Controller/blob/main/manuals/firmware_update_via_usb.md)

3. Make sure you have everything prepared from [Sourcing Guide](sourcing_guide.md)

> [!IMPORTANT]  
> Below instructions are for OpenTrickler Controller v2.x. You can tell the board revision by inspecting the silkscreen. The settings pages shown are those of firmware v2.0.

### RS232 Cable Type Select

To match the type of RS232 cable (with DB9 header), you need to select between the straight through wiring and null modem wiring with J9. 

[*What is NULL modem and straight through?*](https://www.decisivetactics.com/support/view?article=crossover-or-null-modem-vs-straight-through-serial-cable)

- NULL Modem: Connect two jumpers horizontally using 2x jumpers. 
- Straight Through: Connect two jumpers vertically using 2x jumpers. 

![select_straight_through](Resources/select_straight_through.png "Straight Through Configuration")

## Install Plug-in Components

### Install Raspberry Pico W

If your Raspberry Pico W doesn't come with headers pre-soldered, you will need to solder 2x 20 pin headers (2.54mm pitch) to the Pico W, then insert to the socket. Make sure the mini USB port is pointing towards the edge of the board. 

*Tips: Insert the 2x 20 pin header to the socket first, then solder pins to the Pico W will save your effort to line everything up.*

![picow_with_header](Resources/picow_with_header.jpg)

### Install Stepper Motor Driver

Stepper motor drivers need to be inserted with specific orientation. Failed to do so will result in permanent damage to the board and the stepper motor driver. Make sure both VM and EN are lined up with the footprint from the board. 

![install_stepper_motor_driver](Resources/install_stepper_motor_driver.drawio.png)

## Wiring

It is time to wire everything up. Before turning on the power, double check the connection and placement of components. 

![overview](Resources/opentrickler_electronics_wiring_overview.drawio.png)

**Notes**

- If you happen to use the Fysetc mini 12864 display, you may need to flip both EXP1 and EXP2 upside down (notch to the opposite side) due to the mirrored PIN out.
- There is no standard colour code, or the PIN order for the stepper motor cable. We will get into the stepper motor wiring and diagnose later.
- The servo motors are optional (servo gate). Connect the left servo motor (from the front perspective) to **Servo L** and the right servo motor to **Servo R**, as printed on the board.
- Pay special attention to the placement of power supply cable, Pico W and stepper motor drivers. Incorrect installation of those components may result in permanent damage to those components.

## Initial Startup Checks

It is time to power the board up! You may proceed if there is no visible [magic smoke](https://en.wikipedia.org/wiki/Magic_smoke).

### Inspect LED

There are 3x LEDs on the board and one on the Pico W. See the definition from the diagram below. You're supposed to see all power related LEDs (3.3V, 5V and 12V) turned on.

![led_status](Resources/led_interface.png)

With the firmware loaded (otherwise see the pre-requisite section above), the green LED on the Pico W shows the Wi-Fi:

* Fast flickering: starting up, or joining a network.
* Slow flashing (one second on, one second off): the unit is its own hotspot, waiting to be set up.
* Solid: joined to your Wi-Fi.

### Inspect Screen

You should be able to see the OpenTrickler menu from the screen, with back lights turned on. A unit that is not set up yet also lists "Set up this unit" in the menu. The two RGB LEDs underneath the rotary button is also supposed to emit white light. 

![mini_12864_menu](Resources/mini_12864_menu.png)

Troubleshooting

* If the screen shows blank but there is backlight, you may need to press the RESET button on the board and check again. 
* If the screen shows blank and no backlight, you may need to check the EXP1 and EXP2 wiring. 
* If you have any doubt, join our discord and ask for help. 

### Connect to WiFi

Choose "Set up this unit" from the menu and follow the [OpenTrickler Wireless](https://github.com/eamars/OpenTrickler-RP2040-Controller/blob/main/manuals/connect_to_wireless.md) procedure to connect the Pico W to your home wireless. The same set-up lets you choose the make of your scale. Afterwards the web interface is at the address shown on the unit's Wi-Fi page.

A setting changed from the web interface is kept only after you press **Store**: the page shows "Changed, not stored: lost at the next restart." until you do.

### Inspect Rotary Buttons

Subject to the vender of mini 12864 display, the rotary button direction can be interpreted in opposite direction. The designed direction is, when you rotate the nub clockwise, the menu cursor is suppose to move downwards. 

If the cursor moves in the opposite direction, you can correct it from the web interface: select "Settings" -> "Display", turn on "Invert the encoder" and press Store. 

![invert_rotary_button_direction](Resources/invert_rotary_button_direction.png)

### Inspect Motors

A quick way to validate the function of motors is to use Purge. 

*Purge runs both motors to empty the remaining powder from the tubes into the cup.*

**Steps:**

1. Make sure there is no powder in the reservoir. 

2. From the main menu, rotate the button until the cursor points to "Purge", press the button downwards to continue.

3. The screen asks you to put the cup on the scale to catch the powder. Press the button on "Start".

4. On the Purge screen, press the button on "Speed", rotate the button to set the speed of both motors, and press again. Each click of the knob is 1 rev/s; below zero the motors turn the other way, and at zero they stand still. 

5. Choose "Stop" to end. The RESET button stops the motors too. 

The same can be done from the Purge tab of the web interface's Trickler page.

**Validations:**

* If any of, or both motor vibrates, instead of moving clockwise or counter clockwise, you need to swap the middle two pins of the motor cable. 

![swap_motor_cable_pin](Resources/swap_motor_cable_pin.png)

* For positive speed, the both motors should rotate clockwise. If not, then you need to invert the motor direction via the web interface: select "Settings" -> "Motors", choose "Coarse" or "Fine" at the top, turn on "Invert direction" at the bottom of the page and press Store. 

![invert_motor_step_direction](Resources/invert_motor_step_direction.png)

### Configure Fine Trickler Motor Ratio

The OpenTrickler V2 enlarges the outer diameter of the small trickler tube. The number of teeth of the trickler tube also increased. You need to ensure the gear ratio is properly configured: select "Settings" -> "Motors" -> "Fine" and check "Gear ratio". Please use the table below as reference. 

| OpenTrickler Revision | Gear Ratio |
| --------------------- | ---------- |
| v1.x                  | 2.105      |
| v2.x                  | 1.818      |

![fine_trickler_motor_gear_ratio.png](Resources/fine_trickler_motor_gear_ratio.png)

### Configure and Inspect Scale Communication

* If you're using A&D fx120i/300i series scale, follow the [guide by OE5AMP](https://github.com/eamars/OpenTrickler-RP2040-Controller/blob/main/manuals/OpenTrickler%20manual%20for%20ADFX%20scale.pdf) to configure the scale to report automatically. 
  
  - If your scale was previously configured for AutoTrickler v3/v4, you will only need to follow Step 2 to update the data output mode.

* If you're using G&G J100B scales follow steps from the [guide](https://github.com/eamars/OpenTrickler-RP2040-Controller/blob/main/manuals/configure_g%26g_scales.md).

* For other scales, select "Settings" -> "Scale" in the web interface, choose the make of your scale and set the baud rate and frame format as the scale is set. A change of make takes effect at restart. 

The Purge screen can be used to validate the scale communication. 

**Steps:**

1. Follow steps from **Inspect Motors** to open the Purge screen. Leave the speed at zero.
2. Inspect the weight on the first line, and compare it with the scale's own screen while you press lightly on the pan. 

**Validations:**

* If the weight does not follow the scale's own screen, review the connection to the scale, the make chosen under "Settings" -> "Scale", and the scale's own settings. 
