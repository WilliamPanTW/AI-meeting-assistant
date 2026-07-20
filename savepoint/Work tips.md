---
title: Work tips

---



## Role and term 

| Term         | Full Name                                | Description                                                                         |
| ------------ | ---------------------------------------- | ----------------------------------------------------------------------------------- |
| OEM          | Original Equipment Manufacturer          | Manufactures products for other brands based on their designs                       |
| JDM          | joint design manufacturing               | Client and vender both design and and manufacture                                   |
| ODM          | Original Design Manufacturer             | Designs and manufactures products that others can rebrand                           |
| IDM          | Integrated Device Manufacturer           | Designs, manufactures, and sells products under its own brand                       |
| Customer DRI | Customer Directly Responsible Individual | The owner of the case/branch (the person who commits the most)                      |
| SOW          | Statement of Work                        | A formal document that defines project scope (responsible,deliverable and timeline) |


## FATP(Final Assembly Test & Pack) 
Ensure quality, reliability, and ready-to-ship products.
### Pre-Assembly
PCB assembly - Combine PCB + components →  do board-level testing.
#### PCBA(printed circuit board assembly) vs FPCBA (flex circuit board assembly) 

![image](https://hackmd.io/_uploads/Sk_PqKzZ-l.png)

#### SMT vs THT
![image](https://hackmd.io/_uploads/S1Si8Tiagl.png)



| Feature              | THT (Through-Hole Technology)                                              | SMT (Surface-Mount Technology)                                   |
| -------------------- | -------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Component Mounting   | Inserted into PCB holes and soldered on the opposite side                  | Soldered directly onto the PCB surface                           |
| Structure & Size     | Larger size, suitable for components requiring strong mechanical structure | Small size, suitable for miniaturization and high-density design |
| Mechanical Strength  | Stronger, resistant to vibration and impact                                | Weaker mechanical strength                                       |
| Level of Automation  | Often requires manual operation                                            | Highly automated                                                 |
| Soldering Method     | Wave soldering                                                             | Reflow soldering                                                 |
| Typical Applications | Products requiring high durability, such as sockets and power supplies     | Consumer electronics, IoT devices, wearables                     |
| Component Type       | THD (Through-Hole Device)                                                  | SMD (Surface-Mount Device)                                       |


### Post-Assembly (FATP)
final Assembly)、燒機(Burn/In 或 Run/in)、整機測試(Final Testing)、包裝(Packing)、OBA(開箱品質檢查，Out of Box Audit)、入庫(ship to stock)…

*  Automatice production  - Most labor job should be automatices and process need consider ROI(return on inverstment )



## Product development life cycle 
Each stage take 2-3 months 
![Untitled Diagram](https://hackmd.io/_uploads/HyjFzqMZZx.jpg)


| Phase   | Meaning                       | Notes                                                                                                      |
| ------- | ----------------------------- | ---------------------------------------------------------------------------------------------------------- |
| VSB     | vendor support branch         | Vendor does initial bring-up. Drivers                                                                      |
| OSB     | OS Support Branch             | Your team adapts OS (Yocto/Linux/Android), integrates vendor BSP, configures system services & middleware. |
| **POC** | Proof of Concept              | Validate idea feasibility.                                                                                 |
| **HVT** | Hardware Verification Test    | Check hardware robustness & stress behavior.                                                               |
| **EVT** | Engineering Verification Test | Verify core electrical/mechanical design.                                                                  |
| **DVT** | Design Verification Test      | Validate performance & reliability standards.                                                              |
| **PVT** | Production Verification Test  | Trial production run to confirm yield.                                                                     |
| **MP**  | Mass Production               | Fully locked, ready to ship                                                                                |
| **EOM** | End of manufacturing          |                                                                                                            |

ECO( Engineering Change Order) - It is the formal process to make any change to the product after the design has moved into controlled phases (DVT → PVT → MP).

Software OS will develop a alpha tyee then beta version depend on venders apps release where golden sample(gm) would set when everything is completed  

#### Bom (bill of materials)
| BOM Status               | Phase           | Notes                                            |
| ------------------------ | --------------- | ------------------------------------------------ |
| Rough BOM                | POC / Prototype | Many parts temporarily chosen for testing only.  |
| **BOM under validation** | **EVT**         | Confirm correct components; identify risk parts. |
| **BOM Lock (Frozen)**    | **DVT**         | BOM is finalized and approved for production.    |
| Production BOM           | **PVT**         | Used in trial production, should not change.     |


Request for quote (RFQ) - Enterprise asks for potential suppliers/providers to submit their price quotations (exact cost of specific goods or services under defined terms and conditions)


#### manufacture
| Name                                | Phase            | Volume                       | Purpose                                                     | Simple Meaning                |
| ----------------------------------- | ---------------- | ---------------------------- | ----------------------------------------------------------- | ----------------------------- |
| Line Bring Out (LBO / LBU)          | EVT → DVT        | Very small sample units      | Set up assembly line, train operators, validate steps       | Can we build it at all?       |
| GM (Golden Machine / Golden Sample) | After DVT Freeze | 1–5 reference units          | Lock cosmetic, assembly, and test standards as QC reference | The “perfect example” to copy |

DFM 5 key principle - Design, Process, Material, Environment, and Compliance/Testing

ID (industrial design) - the apperance of product 

#### Supplier will review SOP with Amazon PD/MTM/MTE/MDE
* PD  – Product Development team
* MTM – Manufacturing Technical Manager
* MTE - Manufacturing Test Engineering Deliverables
* MDE - Manufacturing Design Engineering Deliverables




### Project manager


| Term | Full name                 | Work                                         |
| ---- | ------------------------- | -------------------------------------------- |
| BPM  | business project manager  | Customer management ,Request for quote (RFQ) |
| OPM  | Operation project manager | production,material, shipment Schedule       |
| QAPM | quality assurance PM      | Quality validation, issue tracking           |
| SWPM | Software PM               | SW requirements and version mangement        |
| SCM  | Supply Chain Manage       | Import/export customs and customs inspection |


#### Meeting minutes 
summarized action and DRI for the meeting 




#### RACI　matrix 
A tool in project management that clarifies task ownership

Responsible - The person or people who do the actual work to complete the task.
Accountable - The person(only one) who is the "owner" of the task and gives the final sign-off.
Consulted  - Expert(s) who provide feedback, or information
Informed - The people who need to be kept up-to-date on the progress

### QA(Quality-Assurance )
#### regression test 
when intergration new component after whole system test have to do it again because new component added

#### Sanity test
Quick check to ensure that the software’s specific functionalities are working correctly after changes or fixes have been made. T 
#### Smoke testing: (automated)
initial, basic check
https://fourweekmba.com/poka-yoke/

![image](https://hackmd.io/_uploads/H1xNGZN--x.png)
