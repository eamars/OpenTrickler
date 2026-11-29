# Controller Enclosure Print and Assembly Guide

The controller enclosure holds the [Pico Motor Expansion Board](https://github.com/eamars/RaspberryPi-Pico-Motor-Expansion-Board) and mounts to the side of the [A&D FX Shield](../README.md). It fits this shield only.

Follow the [Assembly Order](../README.md#assembly-order) of the shield. The enclosure is built in two parts: the bottom and the PCB go on first, and the lid is fitted last, after the wiring.

## Print Guide

| Filename                                                                                                 | Quantity | Remarks |
| -------------------------------------------------------------------------------------------------------- | -------- | ------- |
| [pico_expansion_board_enclosure_side_mnt_bottom.stl](pico_expansion_board_enclosure_side_mnt_bottom.stl) | 1        |         |
| [pico_expansion_board_enclosure_side_mnt_top.stl](pico_expansion_board_enclosure_side_mnt_top.stl)       | 1        | The lid |

## BOM

| Name                        | Quantity | Remarks                                                        |
| --------------------------- | -------- | -------------------------------------------------------------- |
| Heatset Inserts M3x5x4      | 4        |                                                                |
| M3x6 BHCS                   | 4        |                                                                |
| M3x40 SHCS                  | 4        |                                                                |
| Pico Motor Expansion Board  | 1        | See the [sourcing guide](../../../Manual/sourcing_guide.md)    |

## Tools

* 2.0 mm hex driver

* 2.5 mm hex driver

## Component Prep

Melt 4x heatset inserts into the [pico_expansion_board_enclosure_side_mnt_bottom.stl](pico_expansion_board_enclosure_side_mnt_bottom.stl), from the outside: the face that sits against the shield. Make sure the heatset inserts are sitting flush with the surface.

![controller_install_heatset_inserts.png](resources/controller_install_heatset_inserts.png)

## Assembly

Use 4x M3x6 BHCS to mount the bottom of the enclosure to the heatset inserts in the side of the shield. The screws go in from inside the enclosure, so the bottom must be mounted before the PCB.

![controller_mount_bottom.png](resources/controller_mount_bottom.png)

Place the PCB onto the four corner posts of the bottom. Leave the lid off: the cables are connected first.

![controller_install_pcb.png](resources/controller_install_pcb.png)

Continue with the [Assembly Order](../README.md#assembly-order) of the shield, and come back here for the wiring.

## Wiring

Route each cable through the openings and cable channels of the shield to the enclosure, tuck it through the opening at the edge of the PCB, and plug it in. The [wiring overview](../../../Manual/initialization_guide.md#wiring) in the initialization guide shows every connector on the board.

| Connector on the board | Cable                                              | Remarks                                   |
| ---------------------- | -------------------------------------------------- | ----------------------------------------- |
| Coarse Trickler        | Stepper motor of the large rotary tube             |                                           |
| Fine Trickler          | Stepper motor of the small rotary tube             |                                           |
| EXP1 and EXP2          | The two ribbon cables of the Mini 12864 display    |                                           |
| Servo connectors       | Left and right servo motor                         | Optional, for the servo gate. The wiring overview shows the left servo on J11 and the right servo on J12 |
| PWM OUT                | The 250 mm cable of the Neopixel LEDs              | Optional, for the Neopixel LED            |
| RS232                  | The scale                                          |                                           |
| USB-C                  | Power supply                                       | Connect it last                           |

The photo below shows a finished unit with the lid off. Each cable comes up at the edge of the PCB next to its own connector:

* Top edge: the two stepper motor cables.
* Left edge: the two display ribbon cables, folded flat against the edge, and below them the two servo cables.
* Right edge: the Neopixel LED cable and the USB-C power cable.
* Bottom edge: the RS232 connector, which sticks out of the enclosure.

![controller_wiring_photo.jpg](resources/controller_wiring_photo.jpg)

**If you feel resistance while tucking a cable in, stop and inspect the wire.** Do not force it: a pinched wire can be cut or shorted.

## Fitting the Lid

Once every cable is connected, use 4x M3x40 SHCS to fix the [pico_expansion_board_enclosure_side_mnt_top.stl](pico_expansion_board_enclosure_side_mnt_top.stl). The screws pass through the lid and the PCB into the heatset inserts in the bottom.

![controller_install_lid.png](resources/controller_install_lid.png)

The lid should close without force. If it does not sit flat, stop, take it off and look for a trapped cable.
