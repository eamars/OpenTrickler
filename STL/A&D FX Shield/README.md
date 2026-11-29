# A&D FX Shield Print and Assembly Guide

The OpenTrickler is designed to be mounted to the A&D FX Shield if you're using the A&D fx-120/300i series of precision scales. 

![fx_shield_assembly_overview.png](resources/fx_shield_assembly_overview.png)

## Print Guide

| Filename                                                             | Quantity | Remarks        |
| -------------------------------------------------------------------- | -------- | -------------- |
| [cup_base_7mm.stl](cup_base_7mm.stl)                                 | 1        |                |
| [front_discharger_mount.stl](front_discharger_mount.stl)             | 1        |                |
| [pan_cover.stl](pan_cover.stl)                                       | 1        |                |
| [pan_cover_lid.stl](pan_cover_lid.stl)                               | 1        |                |
| [powder_cup_body.stl](powder_cup_body.stl)                           | 1        |                |
| [powder_cup_handle.stl](powder_cup_handle.stl)                       | 1        |                |
| [rear_discharge_cup_ring.stl](rear_discharge_cup_ring.stl)           | 1        |                |
| [rear_discharge_mount.stl](rear_discharge_mount.stl)                 | 1        |                |
| [rear_discharger_cup.stl](rear_discharger_cup.stl)                   | 1        |                |
| [rear_discharger_sliding_door.stl](rear_discharger_sliding_door.stl) | 1        |                |
| [scale_base_adapter_ring.stl](scale_base_adapter_ring.stl)           | 1        |                |
| [scale_pan_cover.stl](scale_pan_cover.stl)                           | 1        |                |
| [scale_shield.stl](scale_shield.stl)                                 | 1        |                |
| [scale_weighing_pan_adapter.stl](scale_weighing_pan_adapter.stl)     | 1        |                |
| [trickler_adapter_plate.stl](trickler_adapter_plate.stl)             | 1        |                |
| [weighing_pan_27mm.stl](weighing_pan_27mm.stl)                       | 1        | See note below |

### How to Print Weighing Pan?

You **DO NOT** need to enable support to print the weighing pan. The slicer (using the OrcaSlicer as example) will automatically recognize the floating surface as bridge (or Overhang if you're using PrusaSlicer). The slicer will automatically reduce the speed and flow, and increase the fan speed to print mid air. 

![print_weighting_pan_with_bridge](resources/print_weighting_pan_with_bridge.png)

Using the [tutorial](https://help.prusa3d.com/article/poor-bridging_1802) to tune the slicer for better bridging performance. 

## BOM

| Name                   | Quantity | Remarks |
| ---------------------- | -------- | ------- |
| Heatset Inserts M3x5x4 | 19       |         |
| M3x6 BHCS              | 8        |         |
| M3x12 SHCS             | 4        |         |
| M3x10 SHCS             | 8        |         |
| M3x8 SHCS              | 7        |         |
| Neopixel RGBW Button PCB | 2      | Optional, for the Neopixel LED. [Adafruit 4776](https://www.adafruit.com/product/4776) |
| Three lead cable, AWG24-26 | 470 mm | Optional, for the Neopixel LED |
| 3 pin JST connector, 2.54 mm pitch | 1 | Optional, for the Neopixel LED |

## Tools

* 2.0 mm hex driver

* 2.5 mm hex driver

## Assembly Order

The shield, the controller and the display are built as one unit. Follow the order below. The scale pan cover goes on last, so the screws and cables in the wiring compartment stay within reach until everything is connected.

1. **Shield.** Melt the heatset inserts into the shield. See [Assembly of A&D FX Shield](#assembly-of-ad-fx-shield).
2. **OpenTrickler.** Build the [OpenTrickler](../OpenTrickler/README.md) body.
3. **Trickler adapter plate.** Screw the trickler adapter plate and both discharger mounts to the underside of the OpenTrickler body.
4. **Join.** Mount the OpenTrickler body with its adapter plate onto the shield.
5. **Controller.** Mount the bottom of the enclosure to the side of the shield, then fit the PCB. Leave the lid off. See [Controller](Controller/README.md).
6. **Display.** Mount the display adapter and the bottom of the case, then fit the display. Leave the top off. See [Mini 12864 Case](Mini%2012864%20Case/README.md).
7. **Wiring.** Route the cables through the openings and cable channels to the controller, tuck them through the opening at the edge of the controller PCB and connect them. See [Wiring](Controller/README.md#wiring).
8. **Lids.** Fit the controller lid and the display top.
9. **Scale pan cover.** Close the shield from below with the scale pan cover and the scale base adapter ring.
10. **Loose parts.** Weighing pan, powder cup, pan cover, rear discharge cup and the [Powder Hopper](../Powder%20Hopper/README.md).

The bottom of the controller enclosure can also be mounted any time after step 1.

## Assembly of A&D FX Shield

![fx_shield_overview.png](resources/fx_shield_overview.png)

### Component Prep

12x heatset inserts are to be melted into the [scale_shield.stl](scale_shield.stl): 4x into the top, 4x into the side where the controller is mounted, and 4x into the bottom. Make sure the heatset inserts are sitting flush with the surface.

![fx_shield_install_heatset_inserts.png](resources/fx_shield_install_heatset_inserts.png)

Flip the shield over for the 4x on the bottom.

![fx_shield_install_heatset_inserts_bottom.png](resources/fx_shield_install_heatset_inserts_bottom.png)

**Optional: Neopixel LED.** The two LEDs light the discharge port and the front body. Skip every step marked this way if you build without them. With the LEDs, print the front body and the front volume reducer from [NeopixelLED](../OpenTrickler/NeopixelLED/) instead of the standard ones.

Prepare the two Neopixel LEDs. They are daisy chained: the controller feeds the LED at the discharge port, and that LED feeds the LED on top of the OpenTrickler front body.

1. Cut the three lead cable into two lengths: 250 mm and 220 mm.
2. Crimp one end of the 250 mm cable with the 3 pin JST connector. Match the pin order of the PWM OUT port on the controller board (GPIO28, 5V, GND). Solder the other end to the **DIN** side of the first LED (GND, DIN, 5V). This is the LED for the discharge port.
3. Solder one end of the 220 mm cable to the **DOUT** side of the same LED (GND, DOUT, 5V).
4. Solder the other end of the 220 mm cable to the **DIN** side of the second LED. This is the LED for the front body.

![neopixel_cable_prep.png](resources/neopixel_cable_prep.png)

### Assembly

**Optional: Neopixel LED.** Install the Neopixel LED, with both cables soldered, into the pocket of the [front_discharger_mount.stl](front_discharger_mount.stl). Make sure both cables are tucked into the cable channel and sit flush with or below the surface.

![fx_shield_install_led.png](resources/fx_shield_install_led.png)

Turn the assembled OpenTrickler body upside down. Use 8x M3x10 SHCS to fix the [trickler_adapter_plate.stl](trickler_adapter_plate.stl), with the [front_discharger_mount.stl](front_discharger_mount.stl) and the [rear_discharge_mount.stl](rear_discharge_mount.stl) on top of it, to the heatset inserts in the bottom of the OpenTrickler front and rear body. Before the plate goes on, check that the two shutters of the optional servo gate, or the shutter blank if you build without it, are in the cut-out under the front body: the plate holds them in.

![fx_shield_upper_assembly.png](resources/fx_shield_upper_assembly.png)

Slide the [rear_discharger_sliding_door.stl](rear_discharger_sliding_door.stl) into the rear discharge mount. It has no end stop: it simply slides in, and can be taken out at any time.

![fx_shield_install_sliding_door.png](resources/fx_shield_install_sliding_door.png)

**Optional: Neopixel LED.** Both LED cables leave the front discharger mount at the end of its cable channel. Run the 220 mm cable (red) through the opening in the trickler adapter plate, so it comes out behind the OpenTrickler front body. Leave the 250 mm cable with the JST connector (blue) loose for now; it goes to the controller later.

![fx_shield_led_cable_routing.png](resources/fx_shield_led_cable_routing.png)

**Optional: Neopixel LED.** Run the 220 mm cable up the back of the front body, clear of the two rotary tube openings, and through the cut-out at the top into the cable channel. Install the second Neopixel LED into the pocket of the [FrontVolumeReductionInsert_Bottom_with_LED.stl](../OpenTrickler/NeopixelLED/FrontVolumeReductionInsert_Bottom_with_LED.stl) and tuck the cable into the channel. The rear body is hidden in the picture.

![fx_shield_led_cable_routing_top.png](resources/fx_shield_led_cable_routing_top.png)

Place the OpenTrickler body with its trickler adapter plate onto the shield. Use 4x M3x8 SHCS to fix the plate to the heatset inserts in the top of the shield.

![fx_shield_general_assembly.png](resources/fx_shield_general_assembly.png)

Mount the controller enclosure and the display case, connect the cables, and fit both lids. See [Controller](Controller/README.md) and [Mini 12864 Case](Mini%2012864%20Case/README.md).

Once everything is connected, close the shield from below. Use 4x M3x12 SHCS through the [scale_base_adapter_ring.stl](scale_base_adapter_ring.stl) and the [scale_pan_cover.stl](scale_pan_cover.stl) into the heatset inserts in the bottom of the [scale_shield.stl](scale_shield.stl). Do this last: afterwards the screws and cables in the wiring compartment can no longer be reached.

![fx_shield_lower_assembly.png](resources/fx_shield_lower_assembly.png)

## Assembly of Weighing Pan

![weighing_pan_overview](resources/weighing_pan_overview.png)

### Inspection

Insert the [scale_weighing_pan_adapter.stl](scale_weighing_pan_adapter.stl) to the square groove of the A&D FX-120i/300i scale bottom down, make sure the adapter can be inserted to be groove and seat firmly. If not, you may need to re-print with more or less flow ratio. 

![scale_to_weighing_pan_adapter_inspection](resources/scale_to_weighing_pan_adapter_inspection.jpg)

### Component Prep

Melt 1x heatset insert into the bottom side of the [cup_base_7mm.stl](cup_base_7mm.stl). Make sure the heatset insert seats flush with the bottom surface.

![cup_base_install_heatset_insert](resources/cup_base_install_heatset_insert.png)

Melt 1x heatset insert into to the [scale_weighing_pan_adapter.stl](scale_weighing_pan_adapter.stl). Make sure the heatset insert seats flush with the top surface.

![scale_to_weighing_pan_adapter_install_heatset_insert](resources/scale_to_weighing_pan_adapter_install_heatset_insert.png)

### Assembly

Use 1x M3x6 BHCS to join the [weighing_pan_27mm.stl](weighing_pan_27mm.stl) with the [scale_weighing_pan_adapter.stl](scale_weighing_pan_adapter.stl).

![mate_scale_adapter_with_weight_pan](resources/mate_scale_adapter_with_weighing_pan.png)

Then use 1x M3x6 BHCS to join the [cup_base_7mm.stl](cup_base_7mm.stl) to the [weighing_pan_27mm.stl](weighing_pan_27mm.stl). 

![mate_cup_base_with_weighing_pan](resources/mate_cup_base_with_weighing_pan.png)

### Put some money in the pocket

You need to provide some coins in all 3 pockets to increase the overall weight of the [weighing_pan_27mm.stl](weighing_pan_27mm.stl) to reach the minimum weight of A&D FX-120i/300i. The stock weighing pan is measured about 100 grams. Coins are needed to add up to this weight. 

What coin to use? Below is the reference table. 

| Coin            | Diameter | Weight | Minimum Quantity |
| --------------- | -------- | ------ | ---------------- |
| New Zealand \$2 | 26.5 mm  | 10 g   | 6                |
| Australia $1    | 25 mm    | 9 g    | 7                |
| Euro €2         | 25.75 mm | 8.5 g  | 7                |
| US $1           | 26.49 mm | 8.1 g  | 8                |

## Assembly of Powder Cup

Powder cup assembly is straight forward. Two M3x6 BHCS are designed to be tapped into the [powder_cup_body.stl](powder_cup_body.stl) directly in order to join with the [powder_cup_handle.stl](powder_cup_handle.stl).

![powder_cup_assembly](resources/powder_cup_assembly.png)

## Assembly of Pan Cover

The pan cover is used to protect the pan from dust or accidental drops. The pan cover can be seamly
put onto the shield body when not used. 

![pan_cover_overview.png](resources/pan_cover_overview.png)

### Component Prep

Melt 3x heatset inserts into the [pan_cover.stl](pan_cover.stl) from the top.

![pan_cover_install_heatset_inserts.png](resources/pan_cover_install_heatset_inserts.png)

### Assembly

From the inside of the [pan_cover.stl](pan_cover.stl), thread 2x M3x6 BHCS into the bottom. The end of each screw sticks out underneath and acts as an indexing pin. Do not over tighten those screws as they are designed to directly screw into the plastic.

![pan_cover_install_locator.png](resources/pan_cover_install_locator.png)

Use 3x M3x8 SHCS to join the [pan_cover_lid.stl](pan_cover_lid.stl) to the [pan_cover.stl](pan_cover.stl). 

![pan_cover_assembly.png](resources/pan_cover_assembly.png)

## Assembly of Rear Discharge Cup

The discharge cup is used to help cleaning powder from the reservoir by catching remaining powder from the drainage hole. 

![rear_discharge_cup_overview.png](resources/rear_discharge_cup_overview.png)

### Component Prep

Melt 2x heatset inserts into the [rear_discharge_cup_ring.stl](rear_discharge_cup_ring.stl). 

![rear_discharge_cup_install_heatset_inserts.png](resources/rear_discharge_cup_install_heatset_inserts.png)

### Assembly

Use 2x M3x6 BHCS to join the [rear_discharge_cup_ring.stl](rear_discharge_cup_ring.stl) to the [rear_discharger_cup.stl](rear_discharger_cup.stl). 

![rear_discharge_cup_assembly.png](resources/rear_discharge_cup_assembly.png)

Now you can slide the Rear Discharger Cup to the A&D FX Shield and finish the assembly. 

## Neopixel LED Configuration

**Optional: Neopixel LED.** Once the controller is running (see the [initialization guide](../../Manual/initialization_guide.md)), open Settings -> Lights in the WebUI. Under PWM3, set "PWM3 LEDs" to 2, the number of LEDs on the chain, and turn on "PWM3 RGBW". The RGBW setting takes effect at restart. The Neopixel LEDs follow the colour of LED 1 of the display board.

## Appendix A - Interface Drawing

If you're the designer and looking to port the A&D FX Shield to other precision scale, you could use the below interface drawing to design the adapter. 

![interface_drawing](resources/interface_drawing.png)
