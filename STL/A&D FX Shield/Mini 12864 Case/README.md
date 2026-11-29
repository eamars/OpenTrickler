# Mini 12864 Display Case Print and Assembly Guide

The display case holds a Mini 12864 display and mounts on top of the [A&D FX Shield](../README.md), next to the OpenTrickler front body. It fits this shield only.

Follow the [Assembly Order](../README.md#assembly-order) of the shield. The case is built in two parts: the display adapter, the bottom of the case and the display go on first, and the top is fitted last, after the wiring.

## Print Guide

| Filename                                                       | Quantity | Alternative                                                    | Remarks                                         |
| -------------------------------------------------------------- | -------- | -------------------------------------------------------------- | ----------------------------------------------- |
| [display_adapter.stl](display_adapter.stl)                     | 1        |                                                                | Sits between the shield and the case            |
| [mini_12864_display_bottom.stl](mini_12864_display_bottom.stl) | 1        |                                                                |                                                 |
| [mini_12864_display_fly_top.stl](mini_12864_display_fly_top.stl) | 1      | [mini_12864_display_btt_top.stl](mini_12864_display_btt_top.stl) | Print the top that matches your display: Fly or BigTreeTech |

## BOM

| Name                   | Quantity | Remarks                                                     |
| ---------------------- | -------- | ----------------------------------------------------------- |
| Heatset Inserts M3x5x4 | 8        |                                                             |
| M3x8 SHCS              | 2        |                                                             |
| M3x6 BHCS              | 2        |                                                             |
| M3x30 SHCS             | 4        |                                                             |
| Mini 12864 display     | 1        | See the [sourcing guide](../../../Manual/sourcing_guide.md) |

## Tools

* 2.0 mm hex driver

* 2.5 mm hex driver

## Component Prep

Melt 4x heatset inserts into the back of the [mini_12864_display_bottom.stl](mini_12864_display_bottom.stl). Make sure the heatset inserts are sitting flush with the surface.

![display_install_heatset_inserts.png](resources/display_install_heatset_inserts.png)

Melt 4x heatset inserts into the [display_adapter.stl](display_adapter.stl): 2x into the underside and 2x into the angled face that the case sits on. Make sure the heatset inserts are sitting flush with the surface.

![display_adapter_install_heatset_inserts.png](resources/display_adapter_install_heatset_inserts.png)

## Assembly

Place the [display_adapter.stl](display_adapter.stl) on the trickler adapter plate. From inside the shield, use 2x M3x8 SHCS up through the trickler adapter plate into the heatset inserts in the underside of the display adapter.

![display_mount_adapter.png](resources/display_mount_adapter.png)

Use 2x M3x6 BHCS to mount the bottom of the case to the heatset inserts in the angled face of the display adapter. The screws go in from inside the case, so the bottom must be mounted before the display.

![display_mount_bottom.png](resources/display_mount_bottom.png)

Place the display into the bottom of the case. Leave the top off: the ribbon cables are connected first. The pictures show the Fly display.

![display_install_display.png](resources/display_install_display.png)

Continue with the [Assembly Order](../README.md#assembly-order) of the shield, and come back here once the ribbon cables are connected (see [Wiring](../Controller/README.md#wiring)).

## Fitting the Top

Once both ribbon cables are connected, use 4x M3x30 SHCS to fix the top of the case. The screws pass through the top and the display into the heatset inserts in the bottom. The top should close without force: if it does not sit flat, stop and look for a trapped cable.

![display_install_top.png](resources/display_install_top.png)
