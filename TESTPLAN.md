# Test Plan - HOME ENERGY MONITOR

| No. | Test | Data Type | Input | Expected Result | Actual Result | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Add Fridge | Normal | Bosch Fridge, 24, 1.5 | Fridge added | Fridge added | Pass |
| 2 | Add Air Conditioner | Normal | Hisense AC, 8, 1.2 | Air Conditioner added | Air Conditioner added | Pass |
| 3 | View Appliances | Normal | Option 2 | List of appliances displayed | List of appliances displayed | Pass |
| 4 | Search Existing Appliance | Normal | Bosch Fridge | Appliance details displayed | Appliance details displayed | Pass |
| 5 | Search Non-Existing Appliance | Invalid | Apple Fridge | Appliance not found | Appliance not found | Pass |
| 6 | Update Appliance | Normal | Bosch Fridge, 20 , 1.2 | Appliance updated | Appliance updated |Pass |
| 7 | Calculate Energy Consumption | Normal | Option 5 | Energy usage and cost displayed | Energy usage and cost displayed | Pass |
| 8 | Save Data | Normal | Option 6 | Data saved to CSV file | Data saved to CSV file | Pass |
| 9 | Load Data | Normal | Restart Program | Previously saved appliances loaded | Previously saved appliances loaded | Pass |
| 10 | Invalid Menu Choice | Invalid | 99 | Invalid choice message displayed | Invalid choice message displayed | Pass |
| 11 | Hours = 0 | Boundary | 0 | Accepted as valid input | Accepted as valid input | Pass |
| 12 | Power Rating = 0 | Boundary | 0 | Accepted as valid input | Accepted as valid input | Pass |

# Bug Found and Fixed

Bug:
The Search Appliance feature displayed "Invalid choice" after successfully finding an appliance.

Cause:
Incorrect indentation in the search section.

Fix:
The search code was moved inside the correct elif block.

Result:
The appliance details are displayed correctly and the Invalid Choice message no longer appears.