# openLCA parameters and formulas

Generated from `openlca/SiToLub_parametrised_processes.zip` by `scripts/list_formulas.py`.

`amt` stands for the original ecoinvent 3.12 cut-off amount of the exchange and `ei_const` for another constant taken from ecoinvent. Neither is published here (ecoinvent licence); both are in the openLCA processes on your own licensed copy.

## Global parameters

Default values are not listed: the benchmark defaults are ecoinvent values.

| Parameter | Type | Formula |
|---|---|---|
| `lifetime_ref` | input |  |
| `sump_life` | input |  |
| `electricity_mwf_benchmark` | input |  |
| `diesel_consumption` | input |  |
| `lube_production` | input |  |
| `electricity_forming` | input |  |
| `machine_output_forming` | input |  |
| `lube_mwf_benchmark` | input |  |
| `machine_output_mwf_benchmark` | input |  |
| `oil_fill_benchmark` | input |  |
| `lube_mwf` | input |  |
| `fuel_factor` | dependent | `diesel_consumption / diesel_consumption_benchmark` |
| `machine_output_forming_benchmark` | input |  |
| `lube_production_benchmark` | input |  |
| `electricity_mwf` | input |  |
| `drain_interval` | input |  |
| `lifetime_km` | input |  |
| `lube_forming` | input |  |
| `diesel_consumption_benchmark` | input |  |
| `oil_fill` | input |  |
| `drain_interval_benchmark` | input |  |
| `electricity_forming_benchmark` | input |  |
| `sump_life_benchmark` | input |  |
| `machine_output_mwf` | input |  |

## Parametrised processes (30)

### deep drawing, steel, 650 kN press, automode | deep drawing, steel, 650 kN press, automode | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_forming / electricity_forming_benchmark` |
| input | lubricating oil | `lube_forming` |
| input | metal working machine, unspecified | `amt * machine_output_forming_benchmark / machine_output_forming` |
| output | waste mineral oil | `lube_forming` |

### deep drawing, steel, 650 kN press, automode | deep drawing, steel, 650 kN press, automode | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_forming / electricity_forming_benchmark` |
| input | lubricating oil | `lube_forming` |
| input | metal working machine, unspecified | `amt * machine_output_forming_benchmark / machine_output_forming` |
| output | waste mineral oil | `lube_forming` |

### deep drawing, steel, 650 kN press, single stroke | deep drawing, steel, 650 kN press, single stroke | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_forming / electricity_forming_benchmark` |
| input | lubricating oil | `lube_forming` |
| input | metal working machine, unspecified | `amt * machine_output_forming_benchmark / machine_output_forming` |
| output | waste mineral oil | `lube_forming` |

### deep drawing, steel, 650 kN press, single stroke | deep drawing, steel, 650 kN press, single stroke | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_forming / electricity_forming_benchmark` |
| input | lubricating oil | `lube_forming` |
| input | metal working machine, unspecified | `amt * machine_output_forming_benchmark / machine_output_forming` |
| output | waste mineral oil | `lube_forming` |

### energy and auxilliary inputs, metal working machine, with process heat from hard coal | energy and auxilliary inputs, metal working machine | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_mwf / electricity_mwf_benchmark` |
| input | lubricating oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |
| output | waste mineral oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |

### energy and auxilliary inputs, metal working machine, with process heat from hard coal | energy and auxilliary inputs, metal working machine | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_mwf / electricity_mwf_benchmark` |
| input | lubricating oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |
| output | waste mineral oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |

### energy and auxilliary inputs, metal working machine, with process heat from heavy fuel oil | energy and auxilliary inputs, metal working machine | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_mwf / electricity_mwf_benchmark` |
| input | lubricating oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |
| output | waste mineral oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |

### energy and auxilliary inputs, metal working machine, with process heat from heavy fuel oil | energy and auxilliary inputs, metal working machine | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_mwf / electricity_mwf_benchmark` |
| input | lubricating oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |
| output | waste mineral oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |

### energy and auxilliary inputs, metal working machine, with process heat from light fuel oil | energy and auxilliary inputs, metal working machine | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_mwf / electricity_mwf_benchmark` |
| input | lubricating oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |
| output | waste mineral oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |

### energy and auxilliary inputs, metal working machine, with process heat from light fuel oil | energy and auxilliary inputs, metal working machine | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_mwf / electricity_mwf_benchmark` |
| input | lubricating oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |
| output | waste mineral oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |

### energy and auxilliary inputs, metal working machine, with process heat from natural gas | energy and auxilliary inputs, metal working machine | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_mwf / electricity_mwf_benchmark` |
| input | lubricating oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |
| output | waste mineral oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |

### energy and auxilliary inputs, metal working machine, with process heat from natural gas | energy and auxilliary inputs, metal working machine | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | electricity, low voltage | `amt * electricity_mwf / electricity_mwf_benchmark` |
| input | lubricating oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |
| output | waste mineral oil | `amt * lube_mwf / lube_mwf_benchmark * sump_life_benchmark / sump_life` |

### glider production, passenger car | glider, passenger car | Cutoff, U (Global)

| Direction | Flow | Formula |
|---|---|---|
| input | lubricating oil | `amt * lube_production / lube_production_benchmark` |

### internal combustion engine production, passenger car | internal combustion engine, passenger car | Cutoff, U (Global)

| Direction | Flow | Formula |
|---|---|---|
| input | lubricating oil | `amt * lube_production / lube_production_benchmark` |

### maintenance, passenger car | passenger car maintenance | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | lubricating oil | `amt * (oil_fill / drain_interval) / (oil_fill_benchmark / drain_interval_benchmark)` |
| output | waste mineral oil | `amt * (oil_fill / drain_interval) / (oil_fill_benchmark / drain_interval_benchmark)` |

### maintenance, passenger car | passenger car maintenance | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | lubricating oil | `amt * (oil_fill / drain_interval) / (oil_fill_benchmark / drain_interval_benchmark)` |
| output | waste mineral oil | `amt * (oil_fill / drain_interval) / (oil_fill_benchmark / drain_interval_benchmark)` |

### metal working, average for aluminium product manufacturing | metal working, average for aluminium product manufacturing | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for aluminium product manufacturing | metal working, average for aluminium product manufacturing | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for chromium steel product manufacturing | metal working, average for chromium steel product manufacturing | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for chromium steel product manufacturing | metal working, average for chromium steel product manufacturing | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for copper product manufacturing | metal working, average for copper product manufacturing | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for copper product manufacturing | metal working, average for copper product manufacturing | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for metal product manufacturing | metal working, average for metal product manufacturing | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for metal product manufacturing | metal working, average for metal product manufacturing | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for steel product manufacturing | metal working, average for steel product manufacturing | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### metal working, average for steel product manufacturing | metal working, average for steel product manufacturing | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | metal working machine, unspecified | `amt * machine_output_mwf_benchmark / machine_output_mwf` |

### transport, passenger, car, diesel, large size, EURO 3 | transport, passenger, car, diesel, large size, EURO 3 | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | diesel, low-sulfur | `amt * fuel_factor` |
| input | passenger car maintenance | `car_mass / (ei_const * lifetime_ref)` |
| input | passenger car, diesel | `car_mass / lifetime_km` |
| output | Ammonia | `amt * fuel_factor` |
| output | Cadmium II | `amt * fuel_factor` |
| output | Carbon dioxide, fossil | `amt * fuel_factor` |
| output | Chromium III | `amt * fuel_factor` |
| output | Chromium VI | `amt * fuel_factor` |
| output | Copper ion | `amt * fuel_factor` |
| output | Dinitrogen monoxide | `amt * fuel_factor` |
| output | Lead II | `amt * fuel_factor` |
| output | Mercury II | `amt * fuel_factor` |
| output | Nickel II | `amt * fuel_factor` |
| output | PAH, polycyclic aromatic hydrocarbons | `amt * fuel_factor` |
| output | Selenium IV | `amt * fuel_factor` |
| output | Sulfur dioxide | `amt * fuel_factor` |
| output | Zinc II | `amt * fuel_factor` |

### transport, passenger, car, diesel, large size, EURO 3 | transport, passenger, car, diesel, large size, EURO 3 | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | diesel, low-sulfur | `amt * fuel_factor` |
| input | passenger car maintenance | `car_mass / (ei_const * lifetime_ref)` |
| input | passenger car, diesel | `car_mass / lifetime_km` |
| output | Ammonia | `amt * fuel_factor` |
| output | Cadmium II | `amt * fuel_factor` |
| output | Carbon dioxide, fossil | `amt * fuel_factor` |
| output | Chromium III | `amt * fuel_factor` |
| output | Chromium VI | `amt * fuel_factor` |
| output | Copper ion | `amt * fuel_factor` |
| output | Dinitrogen monoxide | `amt * fuel_factor` |
| output | Lead II | `amt * fuel_factor` |
| output | Mercury II | `amt * fuel_factor` |
| output | Nickel II | `amt * fuel_factor` |
| output | PAH, polycyclic aromatic hydrocarbons | `amt * fuel_factor` |
| output | Selenium IV | `amt * fuel_factor` |
| output | Sulfur dioxide | `amt * fuel_factor` |
| output | Zinc II | `amt * fuel_factor` |

### transport, passenger, car, diesel, medium size, EURO 3 | transport, passenger, car, diesel, medium size, EURO 3 | Cutoff, U (Europe)

| Direction | Flow | Formula |
|---|---|---|
| input | diesel, low-sulfur | `amt * fuel_factor` |
| input | passenger car maintenance | `car_mass / (ei_const * lifetime_ref)` |
| input | passenger car, diesel | `car_mass / lifetime_km` |
| output | Ammonia | `amt * fuel_factor` |
| output | Cadmium II | `amt * fuel_factor` |
| output | Carbon dioxide, fossil | `amt * fuel_factor` |
| output | Chromium III | `amt * fuel_factor` |
| output | Chromium VI | `amt * fuel_factor` |
| output | Copper ion | `amt * fuel_factor` |
| output | Dinitrogen monoxide | `amt * fuel_factor` |
| output | Lead II | `amt * fuel_factor` |
| output | Mercury II | `amt * fuel_factor` |
| output | Nickel II | `amt * fuel_factor` |
| output | PAH, polycyclic aromatic hydrocarbons | `amt * fuel_factor` |
| output | Selenium IV | `amt * fuel_factor` |
| output | Sulfur dioxide | `amt * fuel_factor` |
| output | Zinc II | `amt * fuel_factor` |

### transport, passenger, car, diesel, medium size, EURO 3 | transport, passenger, car, diesel, medium size, EURO 3 | Cutoff, U (Rest of World)

| Direction | Flow | Formula |
|---|---|---|
| input | diesel, low-sulfur | `amt * fuel_factor` |
| input | passenger car maintenance | `car_mass / (ei_const * lifetime_ref)` |
| input | passenger car, diesel | `car_mass / lifetime_km` |
| output | Ammonia | `amt * fuel_factor` |
| output | Cadmium II | `amt * fuel_factor` |
| output | Carbon dioxide, fossil | `amt * fuel_factor` |
| output | Chromium III | `amt * fuel_factor` |
| output | Chromium VI | `amt * fuel_factor` |
| output | Copper ion | `amt * fuel_factor` |
| output | Dinitrogen monoxide | `amt * fuel_factor` |
| output | Lead II | `amt * fuel_factor` |
| output | Mercury II | `amt * fuel_factor` |
| output | Nickel II | `amt * fuel_factor` |
| output | PAH, polycyclic aromatic hydrocarbons | `amt * fuel_factor` |
| output | Selenium IV | `amt * fuel_factor` |
| output | Sulfur dioxide | `amt * fuel_factor` |
| output | Zinc II | `amt * fuel_factor` |

