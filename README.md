# When a partial truckload erases the benefit of a farther weathering site

**A synthetic logistics screen, not a forecast or an application recommendation.** A distant enhanced rock weathering site can have a higher retained-carbon yield per tonne than a local site, yet be worse for a small shipment once a whole round trip is charged. And consolidating independently unprofitable small loads can change that result.

## Synthetic example

Relative to the local option, assume each dry tonne sent remotely contributes 15 kg CO₂e of additional net benefit **before** charging the extra dispatch itself. This already subtracts any mass-proportional transport, handling, or other differential costs counted in the scenario. One incremental remote round trip costs a further 120 kg CO₂e, whether the truck is full or partially loaded. Capacity is 20 dry tonnes.

- Sending a **6 t** load on its own loses **30 kg CO₂e** relative to leaving it local: 6 × 15 − 120.
- Two independent 6 t loads are both better left local.
- If the two are already available at a shared origin, a **12 t** consolidated dispatch gains **60 kg CO₂e** before any extra consolidation emissions. Compared with each load using its best separate choice (stay local), the gain is 60 kg, not 120 kg.
- One dispatch strictly beats local only above **8 dry tonnes** at this margin; 8 t ties. The shared option loses its advantage if the incremental consolidation emissions reach 60 kg CO₂e.

These are illustrative inputs, not estimates for a vehicle or a weathering project. The exercise assumes both local and remote treatments are independently appropriate; it does not propose a field application.

## Model and exact optimum

Let each eligible lot i contain s_i divisible dry tonnes. Relative to keeping one tonne local, let m_i be the incremental kg CO₂e benefit of sending it remotely, after differential mass-proportional emissions. Let Q>0 be dry-tonne capacity per dispatched trip, F≥0 the incremental kg CO₂e fixed charge per trip, and H an optional cap on total remote intake. Local capacity is assumed sufficient. Candidate lots are available at the same dispatch origin, may share a truck, and may be partly sent. Trips share one route, capacity and fixed charge. Both options must use the same carbon boundary and horizon.

For remote allocations x_i∈[0,s_i], their total x≤H, incremental net benefit is

    gain = Σ m_i x_i − F ceil(x/Q),

with zero trips at x=0. Under the stated assumptions no optimum needs to send a nonpositive-margin lot: removing that mass cannot increase either costs or required trips. For fixed total x, sort the positive-margin lots descending and fill them in order. Any allocation with room in a better lot and mass in a worse one can improve by exchanging those amounts. Then, on each interval ((j−1)Q,jQ] the fixed charge is constant and the pre-trip gain increases with x. Therefore it is enough to compare **zero, each full-truck multiple, and the largest feasible remaining total**. This is exact for the modeled quantities; ties are resolved toward less dispatch in the implementation.

For identical margin m>0, let S be the maximum remotely eligible mass. If mQ≤F no shipment gives a strictly positive gain. Otherwise every feasible full truck adds positive gain, and a final r=S−Q floor(S/Q) is worth sending only when m r>F. The threshold is for a marginal extra truck, not the average loading of the entire fleet.

### Consolidation decision

Calculate the pooled optimum and subtract the sum of **separately optimized** optima, each with its own truck charge. With no common intake restriction across lots, pooling cannot hurt before its own overhead: combine the individually selected amounts into at most as many trucks, since ceil(x/Q)+ceil(y/Q)≥ceil((x+y)/Q). With a shared receiving-site cap, the separate counterfactual must honor that same cap jointly. The code reports both allocations for a pooled decision; the simple break-even overhead example assumes no conflicting caps. Add measured first-mile consolidation, transfer, storage, and waiting emissions separately before choosing.

## What a real ledger would need

- Estimate the **difference** in retained atmospheric CO₂ between the two sites over the same horizon, with appropriate counterfactuals, uncertainty, and comparable application conditions. A faster dissolution rate is not automatically a larger durable benefit.
- Observe actual shipment mass, dry-mass fraction, trip distance, returned empty mileage, vehicle duty cycle, and any displaced backhaul. Use a fixed and a slope term only if they represent the incremental route. A standard tonne-kilometre factor may already include typical payload and empty return; do not charge those twice.
- Test whether the effect survives uncertain yield, fixed dispatch emissions and pooling overhead. If a particular dispatch has positive gain only at an optimistic yield, report it as unresolved. No truck operations or credit claims follow from this model.

Related primary work: [Techno-Economic and Life Cycle Assessment of Enhanced Rock Weathering: A Case Study from the Midwestern United States](https://pubs.acs.org/esthag/article/57/37/13828/316171/Techno-Economic-and-Life-Cycle-Assessment-of) examines transport distance and yield in an enhanced-weathering supply chain. Here the focus is a small exact fixed-trip screen and its consolidation counterexample, not a claim that transport constraints are new.

## Reproduce

Python 3.10+, standard library only.

    python haul.py
    python -m unittest -v

The solver uses exact rational arithmetic. Six tests include 350 seeded small integer planning problems compared against exhaustive allocations, plus partial-load and route-cap edge cases.
