# OpenTrickler Print and Assembly Guide

![opentrickler_preview](resources/open_trickler_preview.png)

## Print Guide

### Main Body

| Filename                                                         | Quantity | Alternative                                                                                                                            | Remarks                                                                                                                                                                                                                                                                                     |
| ---------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [40_teeth_gt2_pulley_x2.stl](40_teeth_gt2_pulley_x2.stl)         | 2        |                                                                                                                                        | Can be substituted with aftermarket metal 40T pulley.                                                                                                                                                                                                                                       |
| [front_body.stl](front_body.stl)                                 | 1        |                                                                                                                                        | The front body of the OpenTrickler.                                                                                                                                                                                                                                                         |
| [front_body_cover.stl](front_body_cover.stl)                     | 1        |                                                                                                                                        | The top cover that sits on top of the front body.                                                                                                                                                                                                                                           |
| [front_rear_door_x2.stl](front_rear_door_x2.stl)                 | 2        |                                                                                                                                        | Recommended to print in translucent material.                                                                                                                                                                                                                                               |
| [GT2_82T_Belt.stl](GT2_82T_Belt.stl)                             | 1        |                                                                                                                                        | (Optional Printable Part) Can be substituted with aftermarket 83T (166 mm) GT2 belt. This part has to be printed in TPU or any flexible material.                                                                                                                                           |
| [GT2_86T_Belt.stl](GT2_86T_Belt.stl)                             | 1        |                                                                                                                                        | (Optional Printable Part) Can be substituted with aftermarket 87T (174 mm) GT2 belt. This part has to be printed in TPU or any flexible material.                                                                                                                                           |
| [large_rotary_tube.stl](large_rotary_tube.stl)                   | 1        |                                                                                                                                        | Recommended to print with random Z seam position.                                                                                                                                                                                                                                           |
| [rear_body.stl](rear_body.stl)                                   | 1        |                                                                                                                                        | The rear body of the OpenTrickler                                                                                                                                                                                                                                                           |
| [small_rotary_tube_low_flow.stl](small_rotary_tube_low_flow.stl) | 1        | [small_rotary_tube_mid_flow.stl](small_rotary_tube_mid_flow.stl) or [small_rotary_tube_high_flow.stl](small_rotary_tube_high_flow.stl) | Recommended to print with random Z seam position.<br/> - The default design has blocked rear end, good for normal and generic flow application. <br/> - The alternative design has flow through rear end, good for high flow application, e.g,. magnum charges. |

### Servo Gate (Optional)

The servo gate closes the discharge opening under the front body between charges. It is optional: without it, print only the [front_shutter_blank.stl](ServoGate/front_shutter_blank.stl) from this table and skip every step marked **Optional: servo gate**.

| Filename                                                             | Quantity | Alternative | Remarks                                                                                    |
| -------------------------------------------------------------------- | -------- | ----------- | ------------------------------------------------------------------------------------------ |
| [ServoGate/left_servo_hanger.stl](ServoGate/left_servo_hanger.stl)   | 1        |             | Left servo hanger (from the front perspective)                                             |
| [ServoGate/left_shutter.stl](ServoGate/left_shutter.stl)             | 1        |             | Left shutter underneath the front body (from the front perspective)                        |
| [ServoGate/right_servo_hanger.stl](ServoGate/right_servo_hanger.stl) | 1        |             | Right servo hanger (from the front perspective)                                            |
| [ServoGate/right_shutter.stl](ServoGate/right_shutter.stl)           | 1        |             | Right shutter underneath the front body (from the front perspective)                       |
| [ServoGate/spur_gear_x2.stl](ServoGate/spur_gear_x2.stl)             | 2        |             | Spur gear for both servo motors                                                            |
| [ServoGate/front_shutter_blank.stl](ServoGate/front_shutter_blank.stl) | 1      |             | Only without the servo gate: takes the place of both shutters                              |

### Volume Reducer

| Filename                                                                                                   | Quantity | Alternative | Remarks                        |
| ---------------------------------------------------------------------------------------------------------- | -------- | ----------- | ------------------------------ |
| [VolumeReducer/FrontVolumeReductionInsert_Bottom.stl](VolumeReducer/FrontVolumeReductionInsert_Bottom.stl) | 1        |             | Front volume reducer body      |
| [VolumeReducer/FrontVolumeReductionInsert_Top.stl](VolumeReducer/FrontVolumeReductionInsert_Top.stl)       | 1        |             | Serving as front bearing plate |
| [VolumeReducer/RearVolumeReductionInsert_Bottom.stl](VolumeReducer/RearVolumeReductionInsert_Bottom.stl)   | 1        |             | Rear volume reducer body       |
| [VolumeReducer/RearVolumeReductionInsert_Top.stl](VolumeReducer/RearVolumeReductionInsert_Top.stl)         | 1        |             | Serving as rear bearing plate  |

### Neopixel LED (Optional)

Print these only if you fit the optional Neopixel LED. Each part takes the place of the standard part named in the remarks. The LEDs and their cables are covered in the manual of the [A&D FX Shield](../A%26D%20FX%20Shield/README.md).

| Filename                                                                                                             | Quantity | Remarks                                                                                              |
| -------------------------------------------------------------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------------------------------- |
| [NeopixelLED/front_body_with_shutter_with_led.stl](NeopixelLED/front_body_with_shutter_with_led.stl)                 | 1        | Replaces [front_body.stl](front_body.stl)                                                            |
| [NeopixelLED/FrontVolumeReductionInsert_Bottom_with_LED.stl](NeopixelLED/FrontVolumeReductionInsert_Bottom_with_LED.stl) | 1    | Replaces [FrontVolumeReductionInsert_Bottom.stl](VolumeReducer/FrontVolumeReductionInsert_Bottom.stl) |
| [NeopixelLED/FrontVolumeReductionInsert_Top_with_LED.stl](NeopixelLED/FrontVolumeReductionInsert_Top_with_LED.stl)   | 1        | Replaces [FrontVolumeReductionInsert_Top.stl](VolumeReducer/FrontVolumeReductionInsert_Top.stl)       |

## BOM

| **Name**               | **Quantity** | **Remarks**                                                                                                                                  |
| ---------------------- |:------------ |:-------------------------------------------------------------------------------------------------------------------------------------------- |
| M2x8 self-tapping      | 4            | Optional, for the servo gate. Each servo motor should come with 2x screw in the package                                                      |
| Heatset Inserts M3x5x4 | 14           | 8 for the bottom of both bodies. 4 are optional, for parts mounted to the sides of the rear body. 2 are optional, for the servo gate         |
| M2.5x3.5 BHCS          | 2            | Optional, for the servo gate. Each servo motor should come with 1x screw in the package                                                      |
| M3x8 BHCS              | 8            |                                                                                                                                              |
| M3x12 SHCS             | 2            | Optional, for the servo gate                                                                                                                 |
| Shim Washer            | 8            | OD=6mm, ID=3mm, Thick=0.5mm                                                                                                                  |
| 6804 Bearing           | 2            |                                                                                                                                              |
| 6801 Bearing           | 2            |                                                                                                                                              |
| Nema 17 Stepper Motor  | 2            | See the sourcing guide for recommendations                                                                                                   |
| TowerPro MG90s         | 2            | Optional, for the servo gate. 180 deg servo motor is recommended. Other servo motors that have identical footprint than MG90s, for example, SG90, S0009M can also be used. |

## Tools

* 2.5 mm hex driver

* 2.0 mm hex driver

* Small phillips screwdriver

## Assembly of Rear Body

![open_trickler_rear_body_overview.png](resources/open_trickler_rear_body_overview.png)

### Component Prep

Melt 4x heatset inserts to the bottom of the [rear_body.stl](rear_body.stl). Make sure the heatset inserts are sitting flush with the surface.

![open_trickler_rear_body_install_heatset_inserts.png](resources/open_trickler_rear_body_install_heatset_inserts.png)

Optionally, the additional 4x heatset inserts can be melt to either sides of the body to support the installation of additional parts, for example, the [WeightHolder](Optional/WeightHolder). 

![open_trickler_rear_body_install_heatset_inserts_sides.png](resources/open_trickler_rear_body_install_heatset_inserts_sides.png)

### Assembly

Press 6804 bearing to the top pocket and 6801 bearing to the bottom pocket of [rear_body.stl](rear_body.stl). [Printable bearing insert helpers](Tools) are supplied to use with benchtop vise if the bearings can't be pressed in by hands. 

![open_trickler_rear_body_install_bearings.png](resources/open_trickler_rear_body_install_bearings.png)

Slide the [RearVolumeReductionInsert_Top.stl](VolumeReducer/RearVolumeReductionInsert_Top.stl) to the first cut out next to the bearings from the top, serving as the bearing cover. Ensure the part is sitting flush with the top surface. 

![open_trickler_rear_body_install_rear_volume_reduction_insert_top.png](resources/open_trickler_rear_body_install_rear_volume_reduction_insert_top.png)

Push the [RearVolumeReductionInsert_Bottom.stl](VolumeReducer/RearVolumeReductionInsert_Bottom.stl) from the rear opening against the bearing cover. 

![open_trickler_rear_body_install_rear_volume_reduction_insert_bottom.png](resources/open_trickler_rear_body_install_rear_volume_reduction_insert_bottom.png)

Then slide the [front_rear_door_x2.stl](front_rear_door_x2.stl) to the second cut out from the top, Ensure the part is sitting flush with the top surface.

![open_trickler_rear_body_install_rear_door.png](resources/open_trickler_rear_body_install_rear_door.png)

Use 8x M3x8 BHCS screws with the optional M3 shim washers to mount two stepper motors onto the [rear_body.stl](rear_body.stl), but don't tighten them yet. Make sure the motor can slide left to right with little to none resistance.

![open_trickler_rear_body_install_motors.png](resources/open_trickler_rear_body_install_motors.png)

Slide 2x [40_teeth_gt2_pulley_x2.stl](40_teeth_gt2_pulley_x2.stl) to the motor shaft but don't tighten the set screws yet. The pulley position will be adjusted in the later step.

![open_trickler_rear_body_install_pulley.png](resources/open_trickler_rear_body_install_pulley.png)

The rear body assembly is now complete. 



## Assembly of Front Body

![open_trickler_front_body_overview.png](resources/open_trickler_front_body_overview.png)

**Optional: Neopixel LED.** With the LED, use the front body and the two front volume reducer parts from [NeopixelLED](NeopixelLED/) wherever the steps below name the standard ones. The LED itself and its cable are fitted later, in the manual of the [A&D FX Shield](../A%26D%20FX%20Shield/README.md).

### Crimping

**Optional: servo gate.** The [Pico Motor Expansion Board v2](https://github.com/eamars/RaspberryPi-Pico-Motor-Expansion-Board) assumes the servo motor comes with the JST PH2.54 connector. You may need to re-crimp the connector to 3pin JST PH 2.54 connectors in order to connect the servo motor to the motor expansion board. The colour code for MG90s servo motor is provided below.

![wiring_colour_code](resources/wiring_colour_code.png)

### Component Prep

Melt 4x heatset inserts to the bottom of the [front_body.stl](front_body.stl). The 2x heatset inserts in the sides are optional: they are only needed for the servo gate. Make sure the heatset inserts are sitting flush with the surface.

![open_trickler_front_body_install_heatset_inserts.png](resources/open_trickler_front_body_install_heatset_inserts.png)

### Assembly

**Optional: servo gate.** Use 2x M3x12 SHCS to fix the [left_servo_hanger.stl](ServoGate/left_servo_hanger.stl) and [right_servo_hanger.stl](ServoGate/right_servo_hanger.stl) to both sides. Servo hangers are polarised. A dot on the body is used to indicate the face pointing towards the servo motor.

![install_servo_hangers](resources/install_servo_hangers.png)

**Optional: servo gate.** Slide the [spur_gear_x2.stl](ServoGate/spur_gear_x2.stl) to the output gear of both servo motors. Make sure the side with the teeth is pushed against the gear. Use the M2.5x3.5 BHCS (came with the servo motor) to fix the spur gear in place.

![install_spur_gear](resources/install_spur_gear.png)

**Optional: servo gate.** Use 4x M2x8 self-tapping screw to fix the servo motors to the front body at both sides. Make sure the servo motors are installed so the spur gear is closer to the rear of the body.

![install_servo_motors](resources/install_servo_motors.png)

Press 6804 bearing to the top bearing pocket and 6801 bearing to the bottom bearing pocket. [Printable bearing insert helpers](Tools) are supplied to use with benchtop vise if the bearings can't be pressed in by hands.

![open_trickler_front_body_install_bearings.png](resources/open_trickler_front_body_install_bearings.png)

Slide the [FrontVolumeReductionInsert_Top.stl](VolumeReducer/FrontVolumeReductionInsert_Top.stl) to the first cut out next to the bearing from the top, serving as the bearing cover. Ensure the part is sitting flush with the top surface. 

![open_trickler_front_body_install_front_volume_reduction_insert_top.png](resources/open_trickler_front_body_install_front_volume_reduction_insert_top.png)

Push the [FrontVolumeReductionInsert_Bottom.stl](VolumeReducer/FrontVolumeReductionInsert_Bottom.stl) from the front opening against the bearing cover. 

![open_trickler_front_body_install_front_volume_reduction_insert_bottom.png](resources/open_trickler_front_body_install_front_volume_reduction_insert_bottom.png)

Slide the [front_rear_door_x2.stl](front_rear_door_x2.stl) to the cut out, the front door should sit flush with the top of the [front_body.stl](front_body.stl).

![open_trickler_front_body_install_front_door](resources/open_trickler_front_body_install_front_door.png)

Slide the [front_body_cover.stl](front_body_cover.stl) to the groove top of the [front_body.stl](front_body.stl) then the front body assembly is complete.

![open_trickler_front_body_install_front_body_cover](resources/open_trickler_front_body_install_front_body_cover.png)

**Without the servo gate:** turn the front body upside down and place the [front_shutter_blank.stl](ServoGate/front_shutter_blank.stl) into the cut-out underneath. It takes the place of both shutters and is held in place once the body is screwed to the scale shield. Skip the Servo Gate Tuning Guide below.

![open_trickler_front_body_install_shutter_blank.png](resources/open_trickler_front_body_install_shutter_blank.png)

### Servo Gate Tuning Guide

**Optional: servo gate.** This whole section only applies if you fitted the servo gate.

#### Connect Servo Motors to the Controller Board

* For Pico Motor Expansion Board v1 + PWM Expansion Board, you need to connect the left servo motor (from the front perspective) to J1, and the right servo motor to J2.

* For Pico Motor Expansion Board v2, you need to connect the left servo motor (from the front perspective) to the connector marked **Servo L** on the board, and the right servo motor to **Servo R**. Follow the names printed on the board, not the J numbers: those differ between board revisions.

#### Servo Motor Control Basics

The TowerPro MG90s uses PWM duty cycle to accept external command for position control. The period of the "on" cycle determines the absolute position shown in the table below. Intermediate positions between -90 to 90 degrees are linearly interpolated with respect to the duration of the "on" period.

![pwm_servo_control](resources/pwm_servo_control.png)

The OpenTrickler uses the duty cycle (the ratio of the time between on and off per cycle) as the input to control the opening and closing of the servo gate.

| Period | Absolute Position | Duty Cycle (period/20ms) |
| ------ | ----------------- | ------------------------ |
| 1 ms   | -90 degree        | 0.050                    |
| 1.5 ms | 0 degree          | 0.075                    |
| 2 ms   | 90 degree         | 0.100                    |

The servo gate opening and closing duty cycle need to be tuned before the final assembly. Please follow the [initialization guide](https://github.com/eamars/OpenTrickler/blob/main/Manual/initialization_guide.md) to bring up the wireless controller. The following steps assumes the WebUI is functional. 

#### Enable Servo Gate

The servo gate is disabled by default. In the WebUI, open Settings -> Servo gate and turn on **Fitted**. The Open and Close buttons at the top of the same page then move the gate.

![enable_servo_gate](resources/enable_servo_gate.png)

#### Tune the Shutters

The left shutter is assigned to Shutter 0. By default the shutter is operating at a very limited range. You need to follow the below steps. 

The picture shows the front body upside down with both shutters in place, half open. The left shutter (from the front perspective) is Shutter 0 and the right shutter is Shutter 1.

![place_left_shutter](resources/place_left_shutter.png)

1. Flip the front body up-side-down. 

2. Set "Shutter 0 closed" to 0.1. A new value takes effect at the next move.

3. Press the Close button at the top of the page. Wait for the servo motor to change position.

4. Place the left shutter to the bottom cut out at the closed position, with its blade reaching the middle of the opening. Make sure the left shutter engages with the spur gear. If not, adjust "Shutter 0 closed" up a bit (around 0.005) and press Close again. 

5. Press the Open button, wait for the servo motor to change position. 

6. The shutter is now moved to the open position. If the shutter is not fully closed, you need to adjust "Shutter 0 open" up, then press Open. This process may need to be repeated multiple times until the full open duty cycle is termined by experiment. 

7. Repeat above procedures with the shutter 1. Note the shutter 1 is operating at the opposite position, where the open and close duty cycle is roughly opposite to the shutter 0. 

8. **(Important)** make sure the settings are stored in the end. After a change the page shows "Changed, not stored: lost at the next restart." with a **Store** button. Press **Store**. 

Once the shutter open and close angles are tuned, you can continue with the full body assembly. 

## Assembly of Open Trickler Front and Rear Body

The front and rear body are joined on the bench, before they go onto the scale shield. Until the shield is fitted, only the rotary tubes hold the two bodies together.

### Assembly

Insert both [large_rotary_tube.stl](large_rotary_tube.stl) and one of the small rotary tubes through the rear bearing. You may experience some resistance subject to the 
tolerance of the printed part. It is recommended to sand the mating surface of the tube if it cannot be inserted into the bearing by hand. 

- [small_rotary_tube_low_flow.stl](small_rotary_tube_low_flow.stl): for small size kernels, or ball powder. 

- [small_rotary_tube_mid_flow.stl](small_rotary_tube_mid_flow.stl): For medium size kernels. 

- [small_rotary_tube_high_flow.stl](small_rotary_tube_high_flow.stl): For large size kernels. 

*Note: Only one of the small rotary tube is required. If you are uncertain of which tube to use, you can always start with the low flow tube.*

![open_trickler_body_install_rotary_tubes.png](resources/open_trickler_body_install_rotary_tubes.png)

Slide the pully assembly towards rotary tubes to the nearest position. Once done, slide the belt onto rotary tubes and pulleys. Make
sure the longer belt is connected to the motor on the right side. **Do not tension the belt, nor adjust the depth of the pulley for now.**

![open_trickler_body_install_belt.png](resources/open_trickler_body_install_belt.png)

Slide the front body assembly over the rotary tubes through bearings. Push it on until the rotary tubes are seated in the front bearings.

*Note: with the optional servo gate, you may need to flip the full assembly up-side-down to ensure the shutters don't accidently move or shift when sliding the front body over the bearings.*

![open_trickler_connect_front_body.png](resources/open_trickler_connect_front_body.png)

The OpenTrickler body is now ready for the scale shield. Continue with the manual of your scale, which screws both bodies to the shield, and come back here for the adjustments below.

## Post Installation Adjustments

Assuming you have already built the suitable scale shield and attached the OpenTrickler to it, you can finalize the installation by tensioning the belt and fitting the powder hopper.

### Adjust Pulley Depth

Look through the unit from the left and right side, push or pull the pulley on the shaft to align the flange with the rotary tubes.

![pulley_alignment.png](resources/pulley_alignment.png)

### Tension The Belt

You need to adjust the tension of the belt. First loosen 4x M3x8 BHCS used to secure stepper motors. 
Then pull motors slightly to tension the belts. Once done, tighten all 4 screws. Repeat the process for both larger and small rotary tube motors. The front body is hidden in the picture.

![belt_tensioning.png](resources/belt_tensioning.png)

### Fit the Powder Hopper

Slide the [Powder Hopper](../Powder%20Hopper/) to the rear body, then the OpenTrickler is fully assembled. 

![open_trickler_install_powder_hopper.png](resources/open_trickler_install_powder_hopper.png)

# Congratulations

Your Open Trickler is now assembled!


