# 🔥 HEAT TRANSFER & THERMODYNAMICS - Complete Study Material

> **Comprehensive preparation guide** covering all 5 units with formulas, diagrams, solved examples, and possible exam questions. Written for beginners with clear, detailed explanations.

---

## 📋 Table of Contents

| Unit | Topic | Page |
|------|-------|------|
| I | [Basic Concepts & First Law of Thermodynamics](#unit-i-basic-concepts-and-first-law-of-thermodynamics) | Below |
| II | [Second Law of Thermodynamics](#unit-ii-second-law-of-thermodynamics) | Below |
| III | [Conduction](#unit-iii-conduction) | Below |
| IV | [Convection](#unit-iv-convection) | Below |
| V | [Radiation](#unit-v-radiation) | Below |

---


# UNIT I: Basic Concepts and First Law of Thermodynamics

## 1.1 Thermodynamic Systems

A **thermodynamic system** is a definite quantity of matter or a region in space upon which attention is focused for study. Everything outside the system is called the **surroundings**. The real or imaginary surface that separates the system from surroundings is the **boundary**.

### Types of Systems

| Type | Mass Transfer | Energy Transfer | Example |
|------|:---:|:---:|---------|
| **Closed System** | ❌ No | ✅ Yes (Q, W) | Gas in piston-cylinder |
| **Open System** | ✅ Yes | ✅ Yes (Q, W) | Turbine, Compressor |
| **Isolated System** | ❌ No | ❌ No | Thermos flask |

### Diagram: Closed System

```
         Q (Heat In)
            ↓
    ┌───────────────────┐
    │                   │
    │     SYSTEM        │
    │   (Fixed mass)    │  ──→ W (Work Out)
    │  No mass crosses  │
    │    boundary       │
    └───────────────────┘
         System Boundary
```

### Diagram: Open System (Control Volume)

```
                    Q (Heat)
                       ↓
    Mass In    ┌──────────────────┐    Mass Out
    ──────→    │   CONTROL        │    ──────→
    P₁,V₁,T₁  │   VOLUME         │    P₂,V₂,T₂
    C₁, Z₁    │   (Steady Flow)  │    C₂, Z₂
               └──────────────────┘
                       ↑
                    W (Work)
```

---


## 1.2 Concept of Continuum

The **continuum** assumption treats matter as continuous rather than made up of discrete molecules. This is valid when the mean free path of molecules is much smaller than the characteristic dimension of the system. It allows us to define properties like pressure, temperature, and density at a point.

> 📝 **Note:** Continuum breaks down at very low pressures (vacuum) or very high altitudes where molecular spacing becomes large compared to system dimensions.

---

## 1.3 Basic Definitions and Properties

| Term | Definition |
|------|-----------|
| **Intensive Properties** | Independent of mass (Temperature, Pressure, Density) |
| **Extensive Properties** | Depend on mass (Volume, Energy, Entropy) |
| **State** | Condition of a system described by its properties |
| **Process** | Change from one state to another |
| **Cycle** | Series of processes returning system to initial state |
| **Equilibrium** | No unbalanced forces/potentials exist |

### Types of Processes:
- **Isobaric** → Constant Pressure
- **Isochoric** → Constant Volume
- **Isothermal** → Constant Temperature
- **Adiabatic** → No Heat Transfer (Q = 0)

---

## 1.4 Heat and Work

**Heat (Q):** Energy transfer due to temperature difference. It is a **path function** (not a property).
- Convention: Q is **positive** when heat is added TO the system.

**Work (W):** Energy transfer due to force acting through a distance. Also a **path function**.
- Convention: W is **positive** when work is done BY the system.

### 📐 Formula: Work in Various Processes

> **W = ∫P dV** (for a quasi-static process)

| Process | Condition | Work Done (W) |
|---------|-----------|---------------|
| Isobaric (P=const) | P = constant | **W = P(V₂ - V₁)** |
| Isochoric (V=const) | V = constant | **W = 0** |
| Isothermal (T=const) | PV = constant | **W = P₁V₁ ln(V₂/V₁)** |
| Adiabatic (Q=0) | PVᵞ = constant | **W = (P₁V₁ - P₂V₂)/(γ-1)** |
| Polytropic | PVⁿ = constant | **W = (P₁V₁ - P₂V₂)/(n-1)** |

---


## 1.5 Zeroth Law of Thermodynamics

> If two systems are each in thermal equilibrium with a third system, then they are in thermal equilibrium with each other.

### 📐 Formula:
```
If T_A = T_C  and  T_B = T_C  →  then T_A = T_B
```

This law forms the **basis for temperature measurement** (thermometers work on this principle).

---

## 1.6 First Law of Thermodynamics

The First Law is essentially the **Law of Conservation of Energy**: Energy can neither be created nor destroyed; it can only be transformed from one form to another.

### For a Closed System (Non-flow process):

> ### 📐 **Q - W = ΔU = U₂ - U₁**

Where:
- Q = Heat added to system (J or kJ)
- W = Work done by system (J or kJ)
- ΔU = Change in internal energy (J or kJ)

### For a Cycle:

> ### 📐 **ΣQ = ΣW** (Net heat = Net work in a cycle)

---

## 1.7 Steady Flow Energy Equation (SFEE)

For an open system operating under steady-state conditions:

> ### 📐 **Q - W = (h₂ - h₁) + (C₂² - C₁²)/2 + g(Z₂ - Z₁)**

Where:
- Q = Heat transfer per unit mass (J/kg)
- W = Shaft work per unit mass (J/kg)
- h = Specific enthalpy (J/kg)
- C = Velocity (m/s)
- Z = Elevation (m)
- g = Gravitational acceleration (9.81 m/s²)

### Diagram: SFEE - Control Volume

```
                         Q (Heat input)
                             ↓
    Inlet (1)        ┌──────────────────┐        Outlet (2)
    ─────────→       │   STEADY FLOW    │       ─────────→
    P₁, T₁, h₁      │     DEVICE       │       P₂, T₂, h₂
    C₁, Z₁          │  (Turbine/Pump/  │       C₂, Z₂
                     │   Compressor)    │
                     └──────────────────┘
                             ↑
                         W (Work output)
```

### Simplifications for Common Devices:

| Device | Simplification | Reduced SFEE |
|--------|---------------|--------------|
| **Turbine/Compressor** | KE, PE negligible | Q - W = h₂ - h₁ |
| **Nozzle/Diffuser** | W=0, Q≈0 | h₁ + C₁²/2 = h₂ + C₂²/2 |
| **Boiler/Condenser** | W=0, KE & PE negligible | Q = h₂ - h₁ |
| **Throttling valve** | Q=W=0, KE & PE negligible | **h₁ = h₂** |

---


## ✏️ Solved Examples - Unit I

### Example 1: First Law - Closed System

**Problem:** A gas in a piston-cylinder receives 500 kJ of heat. During the process, the gas expands and does 200 kJ of work. Find the change in internal energy.

**Solution:**
```
Given: Q = +500 kJ (heat added), W = +200 kJ (work done by system)
Using First Law: Q - W = ΔU
ΔU = 500 - 200 = 300 kJ ✅

Answer: The internal energy increases by 300 kJ.
```

---

### Example 2: Work in Isothermal Process

**Problem:** Air at 100 kPa and 0.5 m³ is compressed isothermally to 0.1 m³. Find the work done on the air.

**Solution:**
```
Given: P₁ = 100 kPa, V₁ = 0.5 m³, V₂ = 0.1 m³
For isothermal process: W = P₁V₁ × ln(V₂/V₁)

W = 100 × 0.5 × ln(0.1/0.5)
W = 50 × ln(0.2)
W = 50 × (-1.6094)
W = -80.47 kJ ✅

Answer: W = -80.47 kJ (Negative sign → work done ON the system)
```

---

### Example 3: SFEE Application - Turbine

**Problem:** Steam enters a turbine at h₁ = 3200 kJ/kg with velocity C₁ = 50 m/s and leaves at h₂ = 2600 kJ/kg with C₂ = 120 m/s. Heat loss = 10 kJ/kg. Find the power output for mass flow rate = 5 kg/s.

**Solution:**
```
SFEE: Q - W = (h₂ - h₁) + (C₂² - C₁²)/2  [neglecting PE]

Q = -10 kJ/kg (heat loss, so negative)

-10 - W = (2600 - 3200) + (120² - 50²)/(2×1000)
-10 - W = -600 + (14400 - 2500)/2000
-10 - W = -600 + 5.95
-10 - W = -594.05
W = -10 + 594.05 = 584.05 kJ/kg

Power = ṁ × W = 5 × 584.05 = 2920.25 kW ✅
```

---

## ❓ Possible Exam Questions - Unit I

1. Define thermodynamic system, surroundings, and boundary. Classify systems with examples.
2. Explain the concept of continuum. When does it break down?
3. Distinguish between intensive and extensive properties with examples.
4. State and explain the Zeroth Law of Thermodynamics.
5. State the First Law for (a) a closed system (b) a cycle. Derive the expressions.
6. Derive the expression for work done in isothermal, adiabatic, and polytropic processes.
7. Derive the Steady Flow Energy Equation (SFEE) from first principles.
8. Apply SFEE to: (a) Turbine (b) Nozzle (c) Compressor (d) Throttling valve.
9. A gas undergoes a cycle: Process 1-2 (const V): Q=200 kJ; Process 2-3 (const P): Q=-100 kJ, W=-50 kJ; Process 3-1: W=100 kJ. Find Q for process 3-1.
10. Steam enters a turbine at 3 MPa, 400°C with negligible velocity. Exit: 50 kPa, 100°C, 180 m/s. Heat loss = 25 kJ/kg. Find work output per kg.

---
---


# UNIT II: Second Law of Thermodynamics

## 2.1 Statements of the Second Law

### Kelvin-Planck Statement:
> It is impossible to construct a device that operates in a cycle and produces no effect other than the transfer of heat from a single thermal reservoir and the production of an equal amount of work.

**Simple version: No heat engine can have 100% efficiency.**

### Clausius Statement:
> It is impossible to construct a device that operates in a cycle and produces no effect other than the transfer of heat from a cooler body to a hotter body.

**Simple version: Heat cannot flow from cold to hot without external work.**

> 📝 **Note:** Both statements are equivalent. Violation of one implies violation of the other.

---

## 2.2 Reversible and Irreversible Processes

A **reversible process** is one that can be reversed without leaving any trace on the surroundings. Both the system AND surroundings return to their original states.

### Conditions for Reversibility:
- Process must be quasi-static (infinitely slow)
- No friction or dissipative effects
- No heat transfer across a finite temperature difference
- No mixing of different substances
- No free expansion

### Causes of Irreversibility:

| Internal Irreversibilities | External Irreversibilities |
|:---:|:---:|
| Friction | Heat transfer through finite ΔT |
| Unrestrained expansion | Mixing of substances |
| Mixing of non-identical gases | Chemical reactions |
| Inelastic deformation | Electrical resistance |

---


## 2.3 Carnot Cycle

The Carnot cycle is the **most efficient cycle possible** between two thermal reservoirs. It consists of four reversible processes:

| Process | Type | Description |
|---------|------|-------------|
| 1 → 2 | Reversible Isothermal Expansion | Heat Q_H absorbed from hot reservoir at T_H |
| 2 → 3 | Reversible Adiabatic Expansion | Temperature drops from T_H to T_L, no heat transfer |
| 3 → 4 | Reversible Isothermal Compression | Heat Q_L rejected to cold reservoir at T_L |
| 4 → 1 | Reversible Adiabatic Compression | Temperature rises from T_L to T_H, no heat transfer |

### Diagram: Carnot Cycle - P-V and T-S

```
   P-V Diagram:                         T-S Diagram:
   
   P ↑                                  T ↑
     │    1                                │    1─────────────2  (T_H)
     │   ╱ ╲  Isothermal (T_H)            │    │             │
     │  ╱   ╲                              │    │   W_net     │
     │ ╱     ╲ 2                           │    │   (Area)    │
     │╱       ╲                            │    │             │
     4    Adiabatic ╲                      │    4─────────────3  (T_L)
     │ ╲         ╲   3                     │
     │  ╲ Isothermal (T_L)                 └──────────────────→ S
     └──────────────────→ V
```

### 📐 Carnot Efficiency:

> ### **η_Carnot = 1 - (T_L / T_H) = (T_H - T_L) / T_H**

Where T_H and T_L are **ABSOLUTE temperatures (in Kelvin)**.

Also: **η = W_net / Q_H = (Q_H - Q_L) / Q_H**

> 📝 **Carnot Theorem:** No real engine can be more efficient than a Carnot engine operating between the same temperature limits.

---

## 2.4 Reversed Carnot Cycle

When the Carnot cycle is reversed, it operates as a **refrigerator** or **heat pump**.

### 📐 Coefficient of Performance (COP):

> **COP_Refrigerator = Q_L / W_net = T_L / (T_H - T_L)**

> **COP_Heat Pump = Q_H / W_net = T_H / (T_H - T_L)**

> **Relationship: COP_HP = COP_Ref + 1**

---


## 2.5 Thermodynamic Temperature Scale

The thermodynamic temperature scale is independent of the working substance. Defined using the Carnot engine:

> ### 📐 **Q₁/Q₂ = T₁/T₂** (for reversible engines)

The **Kelvin scale** is the thermodynamic temperature scale where the triple point of water is exactly 273.16 K.

---

## 2.6 Entropy

**Entropy (S)** is a measure of molecular disorder or randomness of a system. It is a **property (state function)** introduced to quantify the Second Law mathematically.

### 📐 Definition:

> **dS = (δQ/T)_reversible**

For a process from state 1 to state 2:
> **ΔS = S₂ - S₁ = ∫(δQ/T)_rev**

### Important Entropy Relations:

| Equation | Name |
|----------|------|
| **TdS = dU + PdV** | First TdS equation |
| **TdS = dH - VdP** | Second TdS equation |
| **ΔS = Cv ln(T₂/T₁) + R ln(V₂/V₁)** | For ideal gas (T,V) |
| **ΔS = Cp ln(T₂/T₁) - R ln(P₂/P₁)** | For ideal gas (T,P) |

### Principle of Increase of Entropy:

> ### 📐 **ΔS_universe = ΔS_system + ΔS_surroundings ≥ 0**

- `= 0` for reversible processes
- `> 0` for irreversible processes (always!)

**The entropy of an isolated system always increases or remains constant.**

---

## 2.7 Clausius Inequality

For any thermodynamic cycle:

> ### 📐 **∮ (δQ/T) ≤ 0**

- `= 0` for a reversible cycle
- `< 0` for an irreversible cycle
- `> 0` is **impossible** (violates Second Law)

---


## ✏️ Solved Examples - Unit II

### Example 1: Carnot Efficiency

**Problem:** A Carnot engine operates between a source at 800 K and a sink at 300 K. If the engine receives 2000 kJ of heat, find: (a) Efficiency (b) Work output (c) Heat rejected.

**Solution:**
```
Given: T_H = 800 K, T_L = 300 K, Q_H = 2000 kJ

(a) η = 1 - T_L/T_H = 1 - 300/800 = 1 - 0.375 = 0.625 = 62.5% ✅

(b) W = η × Q_H = 0.625 × 2000 = 1250 kJ ✅

(c) Q_L = Q_H - W = 2000 - 1250 = 750 kJ ✅

Verification: Q_H/Q_L = T_H/T_L → 2000/750 = 2.67 ≈ 800/300 = 2.67 ✓
```

---

### Example 2: Reversed Carnot - Refrigerator

**Problem:** A refrigerator maintains -5°C inside while rejecting heat to surroundings at 30°C. For 1 kW power input, find: (a) COP (b) Refrigerating capacity (c) Heat rejected.

**Solution:**
```
Given: T_L = -5 + 273 = 268 K, T_H = 30 + 273 = 303 K, W = 1 kW

(a) COP_Ref = T_L/(T_H - T_L) = 268/(303 - 268) = 268/35 = 7.66 ✅

(b) Q_L = COP × W = 7.66 × 1 = 7.66 kW (refrigerating capacity) ✅

(c) Q_H = Q_L + W = 7.66 + 1 = 8.66 kW ✅
```

---

### Example 3: Entropy Change - Mixing

**Problem:** 2 kg of water at 80°C is mixed with 3 kg of water at 20°C in an insulated container. Find the entropy change of the universe. (Cp = 4.187 kJ/kgK)

**Solution:**
```
Step 1: Find final temperature
  m₁Cp(T₁ - Tf) = m₂Cp(Tf - T₂)
  2(80 - Tf) = 3(Tf - 20)
  160 - 2Tf = 3Tf - 60
  5Tf = 220 → Tf = 44°C = 317 K

Step 2: Convert to Kelvin
  T₁ = 80 + 273 = 353 K
  T₂ = 20 + 273 = 293 K

Step 3: Calculate entropy changes
  ΔS_hot = m₁Cp ln(Tf/T₁) = 2 × 4.187 × ln(317/353)
         = 8.374 × (-0.1075) = -0.900 kJ/K

  ΔS_cold = m₂Cp ln(Tf/T₂) = 3 × 4.187 × ln(317/293)
           = 12.561 × (0.0786) = +0.987 kJ/K

Step 4: Total entropy change
  ΔS_universe = -0.900 + 0.987 = +0.087 kJ/K ✅

Positive value confirms this is an irreversible process! ✓
```

---

## ❓ Possible Exam Questions - Unit II

1. State the Kelvin-Planck and Clausius statements of the Second Law. Prove their equivalence.
2. What is a reversible process? List the conditions for reversibility.
3. Explain the various causes of irreversibility with examples.
4. Describe the Carnot cycle with P-V and T-S diagrams. Derive the expression for Carnot efficiency.
5. State and prove the Carnot theorem.
6. Explain the reversed Carnot cycle. Derive COP for refrigerator and heat pump.
7. Define entropy. Show that entropy is a property (state function).
8. Derive the Clausius inequality and explain its significance.
9. State and prove the principle of increase of entropy.
10. A heat engine operates between 1000 K and 400 K. It receives 500 kJ/s. Find maximum possible power and heat rejection rate.
11. Two Carnot engines work in series. Source: 1000 K, Sink: 300 K. Equal work output. Find intermediate temperature.
12. 5 kg of water at 90°C is mixed with 5 kg at 10°C. Find entropy change of universe.

---
---


# UNIT III: Conduction

## 3.1 Introduction to Heat Transfer

Heat transfer is the science that deals with the **rates** of energy transfer between bodies due to temperature difference. There are three modes:

| Mode | Mechanism | Medium Required | Rate Law |
|------|-----------|:---:|----------|
| **Conduction** | Molecular vibration / electron transport | Solid (mainly) | Fourier's Law |
| **Convection** | Bulk fluid motion + conduction | Fluid (liquid/gas) | Newton's Law of Cooling |
| **Radiation** | Electromagnetic waves | No medium needed | Stefan-Boltzmann Law |

---

## 3.2 Fourier's Law of Heat Conduction

> The rate of heat conduction through a material is proportional to the temperature gradient and the area perpendicular to heat flow.

### 📐 Formula:

> ### **Q = -kA (dT/dx)**

Where:
- **Q** = Rate of heat transfer (W or J/s)
- **k** = Thermal conductivity (W/mK) — a material property
- **A** = Cross-sectional area perpendicular to heat flow (m²)
- **dT/dx** = Temperature gradient (K/m or °C/m)
- **Negative sign** indicates heat flows from HIGH to LOW temperature

### Typical Thermal Conductivity Values:

| Material Type | Range (W/mK) | Examples |
|--------------|:---:|----------|
| Metals | 50 - 400 | Copper: 385, Aluminum: 205, Steel: 50 |
| Non-metals | 0.1 - 5 | Brick: 0.7, Glass: 1.0 |
| Liquids | 0.1 - 0.7 | Water: 0.6 |
| Gases | 0.01 - 0.1 | Air: 0.026 |

---

## 3.3 General Heat Conduction Equation

### Cartesian Coordinates (x, y, z):

> ### 📐 **∂²T/∂x² + ∂²T/∂y² + ∂²T/∂z² + q_gen/k = (1/α)(∂T/∂t)**

### Cylindrical Coordinates (r, φ, z):

> ### 📐 **(1/r)∂/∂r(r ∂T/∂r) + (1/r²)(∂²T/∂φ²) + ∂²T/∂z² + q_gen/k = (1/α)(∂T/∂t)**

### Spherical Coordinates (r, θ, φ):

> ### 📐 **(1/r²)∂/∂r(r² ∂T/∂r) + (1/r²sinθ)∂/∂θ(sinθ ∂T/∂θ) + (1/r²sin²θ)(∂²T/∂φ²) + q_gen/k = (1/α)(∂T/∂t)**

Where:
- **q_gen** = Internal heat generation per unit volume (W/m³)
- **α = k/(ρ×Cp)** = Thermal diffusivity (m²/s)
- **ρ** = Density (kg/m³), **Cp** = Specific heat (J/kgK)

### Special Cases:

| Condition | Name | Equation |
|-----------|------|----------|
| Steady state (∂T/∂t = 0) | **Poisson's equation** | ∇²T + q_gen/k = 0 |
| No heat generation | **Diffusion equation** | ∇²T = (1/α)(∂T/∂t) |
| Steady + No generation | **Laplace equation** | ∇²T = 0 |

---


## 3.4 One-Dimensional Steady State Conduction

### A) Plane Wall (Slab):

For a plane wall of thickness L, with temperatures T₁ and T₂:

> ### 📐 **Q = kA(T₁ - T₂) / L**

> **Thermal Resistance (Conduction): R_cond = L / (kA)**

> **Thermal Resistance (Convection): R_conv = 1 / (hA)**

### Composite Plane Wall:

For walls in series (layers one after another):

> ### 📐 **Q = (T_hot - T_cold) / ΣR_total**

> **R_total = (1/h₁A) + (L₁/k₁A) + (L₂/k₂A) + (L₃/k₃A) + (1/h₂A)**

### Diagram: Composite Wall

```
    T_hot                                              T_cold
    (h₁)     │  Wall 1  │  Wall 2  │  Wall 3  │     (h₂)
              │  k₁, L₁  │  k₂, L₂  │  k₃, L₃  │
    ←─────→  │          │          │          │  ←─────→
    Conv.     │          │          │          │  Conv.
    Resist.   │          │          │          │  Resist.
              │          │          │          │
    ──────────┴──────────┴──────────┴──────────┴──────────
                    Heat Flow (Q) ────→

    Electrical Analogy:
    T_hot ─┤ R_conv1 ├─┤ R₁ ├─┤ R₂ ├─┤ R₃ ├─┤ R_conv2 ├─ T_cold
```

> 📝 **Electrical Analogy:**
> - Heat flow (Q) → Current (I)
> - Temperature difference (ΔT) → Voltage (V)
> - Thermal resistance (R) → Electrical resistance (R)
> - Ohm's Law: V = IR → ΔT = QR

---

### B) Hollow Cylinder:

For a cylinder of inner radius r₁, outer radius r₂, length L:

> ### 📐 **Q = 2πkL(T₁ - T₂) / ln(r₂/r₁)**

> **R_cond (cylinder) = ln(r₂/r₁) / (2πkL)**

### Composite Cylinder:

> ### 📐 **Q = (T_i - T_o) / [(1/2πr₁Lh_i) + ln(r₂/r₁)/(2πk₁L) + ln(r₃/r₂)/(2πk₂L) + (1/2πr₃Lh_o)]**

### Diagram: Composite Cylinder (Cross-section)

```
           ╭─────────────────╮  r₃ (outer surface, T₃)
          ╱    Layer 2 (k₂)   ╲
         ╱  ╭───────────────╮  ╲
        ╱  ╱   Layer 1 (k₁)  ╲  ╲
       │  ╱  ╭─────────────╮  ╲  │
       │ │  │   Inner       │  │ │
       │ │  │   space       │  │ │  Q →→→ (radially outward)
       │ │  │   r₁, T₁      │  │ │
       │  ╲  ╰─────────────╯  ╱  │
        ╲  ╲     r₂           ╱  ╱
         ╲  ╰───────────────╯  ╱
          ╲                    ╱
           ╰─────────────────╯
```

---

### C) Hollow Sphere:

For a sphere of inner radius r₁, outer radius r₂:

> ### 📐 **Q = 4πk(T₁ - T₂) / (1/r₁ - 1/r₂)**

> **R_cond (sphere) = (1/r₁ - 1/r₂) / (4πk) = (r₂ - r₁) / (4πk r₁r₂)**

### Composite Sphere:

> ### 📐 **Q = (T_i - T_o) / [(1/4πr₁²h_i) + (r₂-r₁)/(4πk₁r₁r₂) + (r₃-r₂)/(4πk₂r₂r₃) + (1/4πr₃²h_o)]**

---


## 3.5 Conduction with Internal Heat Generation

Heat generation occurs in nuclear fuel rods, electric wires, exothermic chemical reactions, etc.

### Plane Wall (both surfaces at T_s, wall thickness 2L):

> ### 📐 **T(x) = T_s + (q_gen/2k)(L² - x²)**
> ### **T_max (at center, x=0) = T_s + q_gen × L² / (2k)**

### Solid Cylinder (radius R):

> ### 📐 **T(r) = T_s + (q_gen/4k)(R² - r²)**
> ### **T_max (at center, r=0) = T_s + q_gen × R² / (4k)**

### Solid Sphere (radius R):

> ### 📐 **T(r) = T_s + (q_gen/6k)(R² - r²)**
> ### **T_max (at center, r=0) = T_s + q_gen × R² / (6k)**

---

## 3.6 Extended Surfaces (Fins) — Description

Fins are extended surfaces used to **increase the rate of heat transfer** from a surface by increasing the effective area. Examples: cooling fins on engines, radiator fins, heat sinks in electronics.

### Diagram: Fin

```
    ┌──────┐
    │ BASE │         ←── h, T∞ (surrounding fluid)
    │WALL  │         ↗ ↗ ↗ (heat dissipation)
    │ T_b  ├════════════════════════════╗  Tip (T_L)
    │      ├════════════════════════════╝
    │      │         ↘ ↘ ↘ (heat dissipation)
    │      │
    └──────┘
              ←─────── L (fin length) ───────→
    
    Fin Parameters: k (conductivity), P (perimeter), A_c (cross-section area)
```

### Key Parameters:
- **P** = Perimeter of fin cross-section (m)
- **A_c** = Cross-sectional area of fin (m²)
- **k** = Thermal conductivity of fin material (W/mK)
- **h** = Convective heat transfer coefficient (W/m²K)
- **L** = Length of fin (m)
- **m = √(hP / kA_c)** — fin parameter (1/m)

### Governing Equation:

> ### 📐 **d²θ/dx² - m²θ = 0**, where θ = T - T∞ (excess temperature)

### Heat Transfer for Different Fin Tip Conditions:

| Fin Tip Condition | Heat Transfer (Q_fin) |
|-------------------|----------------------|
| **Infinitely long fin** (T→T∞ as x→∞) | **Q = √(hPkA_c) × (T_b - T∞)** |
| **Insulated tip** (dT/dx=0 at x=L) | **Q = √(hPkA_c) × (T_b - T∞) × tanh(mL)** |
| **Finite length with convection at tip** | Q = √(hPkA_c)×(T_b-T∞)× [tanh(mL+h/mk)]÷[1+h/mk×tanh(mL)] |

### Fin Efficiency and Effectiveness:

> ### 📐 **η_fin = Q_fin / Q_max = Q_fin / [hA_fin(T_b - T∞)]**

> ### 📐 **ε_fin = Q_with_fin / Q_without_fin = Q_fin / [hA_c(T_b - T∞)]**

> For insulated tip: **η_fin = tanh(mL) / (mL)**

> 📝 **When are fins effective?**
> - Fin material has HIGH thermal conductivity (k)
> - Convective coefficient (h) is LOW (i.e., in gases, not liquids)
> - **ε_fin > 2** is generally considered worthwhile

---


## ✏️ Solved Examples - Unit III

### Example 1: Composite Wall

**Problem:** A furnace wall consists of 3 layers:
- Layer 1: Fire brick, k₁ = 1.0 W/mK, L₁ = 25 cm
- Layer 2: Insulation, k₂ = 0.05 W/mK, L₂ = 5 cm
- Layer 3: Steel, k₃ = 50 W/mK, L₃ = 1 cm

Inner surface: 900°C, Outer surface: 40°C. Area = 1 m².
Find: (a) Heat flow rate (b) Interface temperatures.

**Solution:**
```
Step 1: Calculate thermal resistances
  R₁ = L₁/(k₁A) = 0.25/(1.0×1) = 0.25 K/W
  R₂ = L₂/(k₂A) = 0.05/(0.05×1) = 1.0 K/W
  R₃ = L₃/(k₃A) = 0.01/(50×1) = 0.0002 K/W
  R_total = 0.25 + 1.0 + 0.0002 = 1.2502 K/W

Step 2: Heat flow rate
  (a) Q = ΔT/R_total = (900-40)/1.2502 = 688 W ✅

Step 3: Interface temperatures
  (b) T₂ = T₁ - Q×R₁ = 900 - 688×0.25 = 728°C ✅
      T₃ = T₂ - Q×R₂ = 728 - 688×1.0 = 40°C ✅

Note: Almost all temperature drop occurs across insulation (highest R)!
```

---

### Example 2: Hollow Cylinder

**Problem:** A steam pipe (k=50 W/mK) has inner radius 5 cm and outer radius 6 cm. It is covered with 3 cm thick insulation (k=0.1 W/mK). Inner surface temperature = 300°C, outer insulation surface = 50°C. Find heat loss per meter length.

**Solution:**
```
Given: r₁=0.05m, r₂=0.06m, r₃=0.09m, L=1m

R_pipe = ln(r₂/r₁)/(2πk₁L) = ln(0.06/0.05)/(2π×50×1)
       = 0.1823/314.16 = 0.00058 K/W

R_insulation = ln(r₃/r₂)/(2πk₂L) = ln(0.09/0.06)/(2π×0.1×1)
             = 0.4055/0.6283 = 0.6453 K/W

R_total = 0.00058 + 0.6453 = 0.6459 K/W

Q = (300-50)/0.6459 = 387.1 W/m ✅

Note: Pipe resistance is negligible compared to insulation.
```

---

### Example 3: Heat Generation in Cylinder

**Problem:** An electric wire of 2 mm diameter and 0.5 m length has k = 20 W/mK. It generates heat at 5×10⁸ W/m³. Surface temperature is 150°C. Find the center temperature.

**Solution:**
```
Given: R = 0.001 m (radius), q_gen = 5×10⁸ W/m³

T_max = T_s + q_gen × R²/(4k)
T_max = 150 + (5×10⁸ × 0.001²)/(4×20)
T_max = 150 + (5×10⁸ × 10⁻⁶)/80
T_max = 150 + 500/80
T_max = 150 + 6.25 = 156.25°C ✅
```

---

## ❓ Possible Exam Questions - Unit III

1. State Fourier's Law of heat conduction. Explain the significance of thermal conductivity.
2. Derive the general heat conduction equation in Cartesian coordinates.
3. Derive the general heat conduction equation in cylindrical coordinates.
4. Derive the expression for temperature distribution and heat flow through a composite plane wall.
5. Derive the expression for heat flow through a hollow cylinder and composite cylinder.
6. Derive the expression for heat flow through a hollow sphere.
7. Explain the thermal resistance concept and electrical analogy.
8. Derive the temperature distribution in a plane wall with uniform heat generation.
9. A composite wall has 3 layers with given k, L values. Inner temp=800°C, outer temp=50°C. Find Q and interface temperatures.
10. Derive the governing differential equation for a fin. Solve for the infinitely long fin case.
11. Define fin efficiency and fin effectiveness. When are fins most effective?
12. A rod (k=100 W/mK, d=2cm, L=10cm) is attached to a wall at 200°C. Surrounding: 30°C, h=20 W/m²K. Find heat loss (insulated tip).
13. Derive the expression for critical radius of insulation for a cylinder. Explain its significance.

---
---


# UNIT IV: Convection

## 4.1 Introduction to Convection

Convection is the mode of heat transfer between a solid surface and adjacent fluid in motion. It involves both **conduction** (at the surface) and **bulk fluid motion** (away from the surface).

### 📐 Newton's Law of Cooling:

> ### **Q = hA(T_s - T∞)**

Where:
- **h** = Convective heat transfer coefficient (W/m²K)
- **A** = Surface area (m²)
- **T_s** = Surface temperature (K or °C)
- **T∞** = Free stream fluid temperature (K or °C)

### Types of Convection:

| Type | Driving Force | Examples | Typical h (W/m²K) |
|------|:---:|----------|:---:|
| **Forced Convection** | External force (pump, fan, wind) | Car radiator, AC duct, wind on building | Gas: 25-250, Liquid: 50-20000 |
| **Natural (Free) Convection** | Buoyancy force (density difference) | Hot plate in still air, radiator heating room | Gas: 5-25, Liquid: 20-1000 |

---

## 4.2 Boundary Layer Theory

When fluid flows over a surface, the fluid particles in contact with the surface have **zero velocity** (no-slip condition). A thin region develops near the surface where velocity varies from zero to the free-stream velocity. This is the **boundary layer**.

### Hydrodynamic (Velocity) Boundary Layer:
- Region where velocity varies from 0 (at wall) to 0.99U∞
- Thickness δ increases along the plate: **δ ∝ √x** (laminar)
- Transition from laminar to turbulent at **Re_x ≈ 5 × 10⁵**

### Thermal Boundary Layer:
- Region where temperature varies from T_s (at wall) to 0.99T∞
- Relationship: **δ/δ_t = Pr^(1/3)** (for Pr ≥ 0.6)

### Diagram: Boundary Layer on Flat Plate

```
    U∞, T∞ (Free stream)  →→→→→→→→→→→→→→→→→→→→→→→
    ─────────────────────────────────────────────────
    ╲                                              ╲  ← Velocity B.L. (δ)
     ╲    LAMINAR    │   TRANSITION   │  TURBULENT  ╲
      ╲              │                │              ╲
    ═══╪═════════════╪════════════════╪═══════════════╪═══ FLAT PLATE (Ts)
        x = 0                Re_x = 5×10⁵

    Velocity Profile:         Temperature Profile:
    ─── → → → →               T∞ ─ ─ ─ ─ ─
    ── → → →                  │ gradient
    ─ → →                     │
    ═══ (wall, V=0)           ═══ (wall, T = Ts)
```

---


## 4.3 Dimensional Analysis - Key Dimensionless Numbers

| Number | Formula | Physical Meaning | Significance |
|--------|---------|:---:|-------------|
| **Reynolds (Re)** | Re = ρVL/μ = VL/ν | Inertia / Viscous force | Laminar or turbulent? |
| **Prandtl (Pr)** | Pr = μCp/k = ν/α | Momentum / Thermal diffusivity | Relates velocity & thermal B.L. |
| **Nusselt (Nu)** | Nu = hL/k_f | Convection / Conduction | Dimensionless h (what we solve for) |
| **Grashof (Gr)** | Gr = gβΔTL³/ν² | Buoyancy / Viscous force | Like Re for natural convection |
| **Rayleigh (Ra)** | Ra = Gr × Pr | Buoyancy × thermal effects | Determines natural conv. regime |
| **Stanton (St)** | St = Nu/(Re×Pr) = h/(ρVCp) | Heat transferred / Thermal capacity | Used in pipe flow |

> 📝 **Key Definitions to Remember:**
> - **ν** = kinematic viscosity = μ/ρ (m²/s)
> - **α** = thermal diffusivity = k/(ρCp) (m²/s)
> - **β** = volumetric expansion coefficient = 1/T (for ideal gas, T in K)
> - **k_f** = thermal conductivity of FLUID (not solid)

---

## 4.4 Forced Convection - Flow Over a Flat Plate

### Laminar Flow (Re_x < 5×10⁵):

> **Local:** Nu_x = 0.332 × Re_x^(1/2) × Pr^(1/3)

> ### 📐 **Average: Nu_L = 0.664 × Re_L^(1/2) × Pr^(1/3)**

> Boundary layer thickness: **δ = 5x / √(Re_x)**

### Turbulent Flow (Re_x > 5×10⁵):

> **Local:** Nu_x = 0.0296 × Re_x^(4/5) × Pr^(1/3)

> ### 📐 **Average (mixed): Nu_L = (0.037 Re_L^(4/5) - 871) × Pr^(1/3)**

---

## 4.5 Forced Convection - Flow Over Cylinders and Spheres

### Cylinder (Churchill-Bernstein):

> ### 📐 **Nu_D = 0.3 + [0.62 Re_D^(1/2) Pr^(1/3)] / [1+(0.4/Pr)^(2/3)]^(1/4) × [1+(Re_D/282000)^(5/8)]^(4/5)**

Valid for Re×Pr > 0.2. Properties at film temperature T_f = (T_s + T∞)/2

### Sphere:

> ### 📐 **Nu_D = 2 + 0.6 Re_D^(1/2) × Pr^(1/3)** (for 1 < Re < 70000)

---

## 4.6 Forced Convection - Tube Bank

For flow across a bank of tubes (as in heat exchangers):

> ### 📐 **Nu_D = C × Re_D,max^m × Pr^(1/3) × (Pr/Pr_s)^(1/4)**

Where C and m are constants from tables depending on arrangement (inline/staggered).

**Maximum velocity:** V_max = V∞ × S_T/(S_T - D) for inline arrangement.

---


## 4.7 Forced Convection - Internal Flow Through Pipes

Critical Reynolds number for transition: **Re_D = 2300**

> ### 📐 **Re_D = ρVD/μ = VD/ν**

### Laminar Flow (Re < 2300):
- Constant wall temperature: **Nu_D = 3.66**
- Constant wall heat flux: **Nu_D = 4.36**
- Entry region (Sieder-Tate): Nu_D = 1.86(Re×Pr×D/L)^(1/3) × (μ/μ_w)^(0.14)

### Turbulent Flow (Re > 10000):

> ### 📐 **Dittus-Boelter: Nu_D = 0.023 × Re_D^(0.8) × Pr^n**

Where:
- **n = 0.4** (heating of fluid)
- **n = 0.3** (cooling of fluid)
- Valid for: 0.6 ≤ Pr ≤ 160, Re > 10000, L/D > 10

### For non-circular cross-sections:

> ### 📐 **Hydraulic diameter: D_h = 4A_c / P**

(A_c = cross-section area, P = wetted perimeter)

---

## 4.8 Natural (Free) Convection

In natural convection, fluid motion is caused by **buoyancy forces** arising from density differences due to temperature variations.

### Diagram: Natural Convection on Vertical Plate

```
    │                T∞ (cool surroundings)
    │  ↗  ↗  ↗       
    │ ↗  ↗           Rising warm air
    │↗  ↗            (buoyancy-driven)
    │ ↗
    │↗   ← Thermal Boundary Layer
    │
    │  HOT PLATE (Ts > T∞)
    │
```

### General Correlation:

> ### 📐 **Nu = C × (Gr × Pr)^n = C × Ra^n**

### Vertical Plate:

| Range of Ra_L | C | n | Flow Regime |
|:---:|:---:|:---:|:---:|
| 10⁴ to 10⁹ | 0.59 | 1/4 | Laminar |
| 10⁹ to 10¹³ | 0.10 | 1/3 | Turbulent |

### Horizontal Plate:
- **Hot surface facing UP** (or cold facing down):
  - Nu = 0.54 Ra^(1/4) for 10⁴ < Ra < 10⁷
  - Nu = 0.15 Ra^(1/3) for 10⁷ < Ra < 10¹¹
- **Hot surface facing DOWN** (or cold facing up):
  - Nu = 0.27 Ra^(1/4) for 10⁵ < Ra < 10¹¹

### Inclined Plate:
For inclined plates at angle θ from vertical, replace g with **g×cos(θ)** in Grashof number:
> Gr_θ = g×cos(θ)×β×ΔT×L³/ν² (valid for θ < 60° from vertical)

> 📝 **Important:** In natural convection, properties are evaluated at **film temperature: T_f = (T_s + T∞)/2**

---


## ✏️ Solved Examples - Unit IV

### Example 1: Forced Convection - Flat Plate

**Problem:** Air at 20°C flows over a flat plate at 60°C with velocity 3 m/s. Plate length = 0.5 m. Find the average heat transfer coefficient.
Properties of air at T_f = 40°C: ν = 16.96×10⁻⁶ m²/s, k = 0.0271 W/mK, Pr = 0.711

**Solution:**
```
Step 1: Reynolds number
  Re_L = VL/ν = (3 × 0.5)/(16.96×10⁻⁶) = 88,443
  Since Re_L < 5×10⁵ → Laminar flow ✓

Step 2: Nusselt number
  Nu_L = 0.664 × Re_L^(1/2) × Pr^(1/3)
  Nu_L = 0.664 × (88443)^(0.5) × (0.711)^(1/3)
  Nu_L = 0.664 × 297.4 × 0.893
  Nu_L = 176.4

Step 3: Heat transfer coefficient
  h = Nu_L × k / L = 176.4 × 0.0271 / 0.5
  h = 9.56 W/m²K ✅
```

---

### Example 2: Internal Flow - Pipe (Turbulent)

**Problem:** Water at 60°C flows through a 2.5 cm diameter pipe at 2 m/s. Pipe wall = 100°C. Find h using Dittus-Boelter equation.
Properties at 60°C: ρ=983 kg/m³, μ=4.67×10⁻⁴ Pa.s, k=0.654 W/mK, Pr=2.99

**Solution:**
```
Step 1: Reynolds number
  Re = ρVD/μ = (983 × 2 × 0.025)/(4.67×10⁻⁴) = 105,139
  Since Re > 10000 → Turbulent flow ✓

Step 2: Nusselt number (heating: n = 0.4)
  Nu = 0.023 × Re^(0.8) × Pr^(0.4)
  Nu = 0.023 × (105139)^(0.8) × (2.99)^(0.4)
  Nu = 0.023 × 13116 × 1.516
  Nu = 457.3

Step 3: Heat transfer coefficient
  h = Nu × k / D = 457.3 × 0.654 / 0.025
  h = 11,959 W/m²K ✅
```

---

### Example 3: Natural Convection - Vertical Plate

**Problem:** A vertical plate (0.3 m high) is at 80°C in still air at 20°C. Find average h.
Properties at T_f=50°C: ν=17.95×10⁻⁶ m²/s, k=0.0283 W/mK, Pr=0.698, β=1/323 K⁻¹

**Solution:**
```
Step 1: Grashof number
  Gr = gβΔTL³/ν² = (9.81 × (1/323) × 60 × 0.3³)/(17.95×10⁻⁶)²
  Gr = (9.81 × 0.003096 × 60 × 0.027)/(3.222×10⁻¹⁰)
  Gr = 0.04917 / (3.222×10⁻¹⁰) = 1.526×10⁸

Step 2: Rayleigh number
  Ra = Gr × Pr = 1.526×10⁸ × 0.698 = 1.065×10⁸
  Since 10⁴ < Ra < 10⁹ → Laminar, use C=0.59, n=1/4

Step 3: Nusselt number
  Nu = 0.59 × Ra^(1/4) = 0.59 × (1.065×10⁸)^(0.25)
  Nu = 0.59 × 101.6 = 59.9

Step 4: Heat transfer coefficient
  h = Nu×k/L = 59.9×0.0283/0.3 = 5.65 W/m²K ✅
```

---

## ❓ Possible Exam Questions - Unit IV

1. Explain boundary layer concept. Distinguish between hydrodynamic and thermal boundary layers.
2. Define and explain the physical significance of Re, Pr, Nu, Gr, Ra numbers.
3. Explain dimensional analysis in convection. What is Buckingham Pi theorem?
4. Derive the expression for heat transfer for laminar flow over a flat plate.
5. Air at 30°C flows over a 1m flat plate at 100°C with velocity 5 m/s. Find average h and total heat transfer.
6. Explain flow over cylinders. What is the effect of separation?
7. Derive the Dittus-Boelter equation for turbulent flow in pipes. State assumptions and limitations.
8. Water flows at 3 m/s through a 5 cm pipe at 80°C. Wall at 120°C. Find h and heat transfer for 2m length.
9. Explain the mechanism of natural convection. What role does buoyancy play?
10. Derive the governing equations for natural convection on a vertical plate.
11. A vertical plate (0.5m × 0.5m) at 120°C is in still air at 30°C. Find total heat loss.
12. Explain natural convection on horizontal and inclined surfaces with correlations.
13. Compare forced and natural convection. When is mixed convection important?

---
---


# UNIT V: Radiation

## 5.1 Radiation Heat Transfer - Introduction

**Thermal radiation** is electromagnetic energy emitted by a body due to its temperature. Unlike conduction and convection, radiation does **NOT require any medium** — it can travel through vacuum. All bodies above absolute zero (0 K) emit radiation.

Key facts:
- Radiation travels at the speed of light (3×10⁸ m/s)
- Thermal radiation wavelength range: **0.1 to 100 μm**
- Visible light: 0.4 to 0.76 μm (subset of thermal radiation)
- Relationship: **c = λν** (speed = wavelength × frequency)

---

## 5.2 Laws of Radiation

### A) Stefan-Boltzmann Law:

> The total emissive power of a black body is proportional to the fourth power of its absolute temperature.

> ### 📐 **E_b = σT⁴**

Where:
- **E_b** = Emissive power of black body (W/m²)
- **σ** = Stefan-Boltzmann constant = **5.67 × 10⁻⁸ W/m²K⁴**
- **T** = Absolute temperature (K)

### B) Planck's Law:

Gives the spectral distribution of black body radiation:

> ### 📐 **E_bλ = C₁ / [λ⁵(e^(C₂/λT) - 1)]**

Where C₁ = 3.742×10⁸ W.μm⁴/m², C₂ = 1.439×10⁴ μm.K

### C) Wien's Displacement Law:

> The wavelength at which maximum emission occurs is inversely proportional to temperature.

> ### 📐 **λ_max × T = 2898 μm.K**

Example: Sun (T≈5800K) → λ_max = 2898/5800 = 0.5 μm (visible, yellow-green!)

### D) Kirchhoff's Law:

> At thermal equilibrium, emissivity equals absorptivity at the same temperature and wavelength.

> ### 📐 **ε = α** (at thermal equilibrium)

---

## 5.3 Black Body Concept

A **black body** is an ideal body that:
- Absorbs **ALL** incident radiation (absorptivity α = 1)
- Emits **maximum** radiation at any given temperature
- Emits radiation uniformly in all directions (diffuse emitter)

No real body is a perfect black body, but it serves as a reference standard.

### Radiation Properties of Real Surfaces:

> ### 📐 **α + ρ + τ = 1**

Where:
- **α** = Absorptivity (fraction absorbed)
- **ρ** = Reflectivity (fraction reflected)
- **τ** = Transmissivity (fraction transmitted)

For **opaque bodies** (most solids): τ = 0, so **α + ρ = 1**

---


## 5.4 Gray Body and Emissive Power

A **gray body** has constant emissivity (ε) independent of wavelength. Most engineering calculations assume gray body behavior.

> ### 📐 **Emissivity: ε = E / E_b = E / (σT⁴)**
> ### **E = εσT⁴** (Emissive power of a real/gray body)

### Typical Emissivity Values:

| Surface | ε | Surface | ε |
|---------|:---:|---------|:---:|
| Black body | 1.0 | Polished copper | 0.03 |
| White paint | 0.9-0.95 | Polished aluminum | 0.05 |
| Oxidized steel | 0.8 | Polished silver | 0.02 |
| Brick/Concrete | 0.9 | Water | 0.96 |
| Human skin | 0.95 | Glass | 0.9 |

---

## 5.5 Radiation Shape Factor (View Factor)

The **shape factor (F₁₂)** is the fraction of radiation leaving surface 1 that reaches surface 2. It depends only on geometry.

> ### 📐 **F₁₂ = (Radiation from 1 reaching 2) / (Total radiation from 1)**

### Properties of Shape Factor:

- **Reciprocity:** A₁F₁₂ = A₂F₂₁
- **Summation rule:** ΣF_ij = 1 (for an enclosure, j=1 to N)
- **Convex or flat surface:** F_ii = 0 (cannot see itself)
- **Concave surface:** F_ii > 0

### Common Shape Factors:

| Configuration | Shape Factor |
|--------------|:---:|
| Two parallel infinite plates | F₁₂ = 1 |
| Small body (1) inside large enclosure (2) | F₁₂ = 1 |
| Two equal parallel discs (far apart) | F₁₂ = (D/2S)² |
| Perpendicular surfaces sharing edge | Use charts/tables |

---

## 5.6 Radiation Heat Exchange Between Surfaces

### Between Two Black Bodies:

> ### 📐 **Q₁₂ = A₁ F₁₂ σ (T₁⁴ - T₂⁴)**

### Between Two Gray Bodies (Radiosity Method):

> ### 📐 **Q₁₂ = σ(T₁⁴ - T₂⁴) / [(1-ε₁)/(ε₁A₁) + 1/(A₁F₁₂) + (1-ε₂)/(ε₂A₂)]**

Where:
- **(1-ε₁)/(ε₁A₁)** = Surface resistance of body 1
- **1/(A₁F₁₂)** = Space resistance (geometric)
- **(1-ε₂)/(ε₂A₂)** = Surface resistance of body 2

### Special Case: Two Infinite Parallel Plates (A₁=A₂=A, F₁₂=1):

> ### 📐 **Q₁₂ = Aσ(T₁⁴ - T₂⁴) / (1/ε₁ + 1/ε₂ - 1)**

### Special Case: Small Body (1) in Large Enclosure (2):
F₁₂ = 1, A₁ << A₂

> ### 📐 **Q₁₂ = ε₁ A₁ σ (T₁⁴ - T₂⁴)**

### Diagram: Radiation Exchange

```
    ┌─────────────┐                     ┌─────────────┐
    │  Surface 1  │   ~~~~~~~~~~~~~~~>  │  Surface 2  │
    │  T₁, ε₁    │   Q₁→₂ (radiation) │  T₂, ε₂    │
    │  A₁        │   <~~~~~~~~~~~~~~~  │  A₂        │
    │             │   Q₂→₁              │             │
    └─────────────┘                     └─────────────┘
    
    Electrical Analogy (Resistance Network):
    
    E_b1 ──┤(1-ε₁)/ε₁A₁├──┤1/(A₁F₁₂)├──┤(1-ε₂)/ε₂A₂├── E_b2
           Surface R₁       Space R        Surface R₂
```

---


## 5.7 Radiation Shields

Radiation shields are thin, highly reflective surfaces placed between two bodies to **reduce radiation heat exchange**. They work by adding extra resistance to the radiation network.

### Without Shield:

> **Q = Aσ(T₁⁴-T₂⁴) / (1/ε₁ + 1/ε₂ - 1)**

### With One Shield (ε₃):

> ### 📐 **Q = Aσ(T₁⁴-T₂⁴) / [(1/ε₁ + 1/ε₃ - 1) + (1/ε₃ + 1/ε₂ - 1)]**

### N Shields (all same ε_s) between plates of same ε:

> ### 📐 **Q_with_shields / Q_without_shields = 1/(N+1)**

**N shields reduce heat transfer to 1/(N+1) of the original value!**

### Diagram: Radiation Shield

```
    ┌─────┐                ║ ║                ┌─────┐
    │     │                ║ ║                │     │
    │  T₁ │  ──→ Q₁→s ──→ ║ ║ ──→ Q_s→₂ ──→ │ T₂  │
    │  ε₁ │                ║ ║                │  ε₂ │
    │     │                ║ ║                │     │
    └─────┘                ║ ║                └─────┘
    Plate 1            Shield (ε₃)            Plate 2
                    (low ε, high ρ)
```

> 📝 **Note:** Radiation shields are effective because they have LOW emissivity (high reflectivity).
> - Common materials: Polished aluminum (ε≈0.05), Gold foil (ε≈0.02)
> - Applications: Thermos flask, spacecraft insulation, furnace walls

---

## ✏️ Solved Examples - Unit V

### Example 1: Stefan-Boltzmann Law

**Problem:** A black body has surface area 0.1 m² and temperature 800 K. Find: (a) Total emissive power (b) Wavelength of maximum emission (c) Total energy emitted per hour.

**Solution:**
```
(a) E_b = σT⁴ = 5.67×10⁻⁸ × 800⁴
    E_b = 5.67×10⁻⁸ × 4.096×10¹¹ = 23,224 W/m² ✅

(b) λ_max = 2898/T = 2898/800 = 3.62 μm (infrared region) ✅

(c) Q_total = E_b × A × time = 23224 × 0.1 × 3600
    Q_total = 8,360,640 J = 8360.6 kJ/hr ✅
```

---

### Example 2: Radiation Between Parallel Plates

**Problem:** Two large parallel plates: Plate 1: T₁=800K, ε₁=0.8. Plate 2: T₂=400K, ε₂=0.6. Find net radiation heat exchange per unit area.

**Solution:**
```
For infinite parallel plates: F₁₂ = 1, A₁ = A₂ = A

Q/A = σ(T₁⁴-T₂⁴) / (1/ε₁ + 1/ε₂ - 1)
Q/A = 5.67×10⁻⁸ × (800⁴ - 400⁴) / (1/0.8 + 1/0.6 - 1)
Q/A = 5.67×10⁻⁸ × (4.096×10¹¹ - 2.56×10¹⁰) / (1.25 + 1.667 - 1)
Q/A = 5.67×10⁻⁸ × (3.84×10¹¹) / (1.917)
Q/A = 21,773 / 1.917
Q/A = 11,358 W/m² ✅
```

---

### Example 3: Radiation Shield

**Problem:** In the above problem, a radiation shield with ε₃=0.05 on both sides is placed between the plates. Find the new heat exchange and percentage reduction.

**Solution:**
```
With shield:
Q/A = σ(T₁⁴-T₂⁴) / [(1/ε₁ + 1/ε₃ - 1) + (1/ε₃ + 1/ε₂ - 1)]
Q/A = 21,773 / [(1/0.8 + 1/0.05 - 1) + (1/0.05 + 1/0.6 - 1)]
Q/A = 21,773 / [(1.25 + 20 - 1) + (20 + 1.667 - 1)]
Q/A = 21,773 / [20.25 + 20.667]
Q/A = 21,773 / 40.917
Q/A = 532 W/m² ✅

Percentage reduction = (11358 - 532)/11358 × 100 = 95.3% ✅

The shield reduced radiation by over 95%! 🔥
```

---

### Example 4: Small Body in Enclosure (Radiation Error)

**Problem:** A thermocouple (ε=0.6, d=3mm) reads 500°C in a large duct with walls at 350°C. h=120 W/m²K. Find the actual gas temperature.

**Solution:**
```
At steady state: heat gained by convection = heat lost by radiation
h(T_gas - T_tc) = εσ(T_tc⁴ - T_wall⁴)

T_tc = 500 + 273 = 773 K, T_wall = 350 + 273 = 623 K

120(T_gas - 773) = 0.6 × 5.67×10⁻⁸ × (773⁴ - 623⁴)
120(T_gas - 773) = 3.402×10⁻⁸ × (3.57×10¹¹ - 1.51×10¹¹)
120(T_gas - 773) = 3.402×10⁻⁸ × 2.06×10¹¹
120(T_gas - 773) = 7008
T_gas - 773 = 58.4
T_gas = 831.4 K = 558.4°C ✅

The actual gas temperature is 58°C HIGHER than the thermocouple reading
due to radiation error!
```

---


## ❓ Possible Exam Questions - Unit V

1. Define thermal radiation. Explain how it differs from conduction and convection.
2. State and explain Stefan-Boltzmann Law, Planck's Law, and Wien's Displacement Law.
3. Define: emissivity, absorptivity, reflectivity, transmissivity. State Kirchhoff's Law.
4. What is a black body? Why is it important in radiation studies?
5. Explain the concept of gray body. How does emissivity vary for different surfaces?
6. Define radiation shape factor. State its properties (reciprocity, summation rule).
7. Derive the expression for radiation exchange between two gray bodies using the resistance network.
8. Derive the radiation exchange formula for two infinite parallel plates.
9. Two parallel plates (1m×1m): T₁=1000K, ε₁=0.8 and T₂=500K, ε₂=0.6. Find net heat exchange.
10. What are radiation shields? Derive the formula for heat transfer with N shields.
11. A shield (ε=0.04) is placed between two plates at 800K and 300K (both ε=0.5). Find % reduction.
12. Explain the radiation error in temperature measurement by a thermocouple.
13. A 50mm diameter sphere (ε=0.4) at 800K is inside a room at 300K. Find heat loss by radiation.
14. Derive and explain the electrical analogy for radiation heat transfer.

---
---

# 📊 Quick Formula Reference Sheet

## Unit I - First Law
| Formula | Description |
|---------|-------------|
| Q - W = ΔU | First Law (closed system) |
| Q - W = Δh + ΔKE + ΔPE | SFEE (open system) |
| W = P(V₂-V₁) | Isobaric work |
| W = P₁V₁ ln(V₂/V₁) | Isothermal work |
| W = (P₁V₁-P₂V₂)/(γ-1) | Adiabatic work |

## Unit II - Second Law
| Formula | Description |
|---------|-------------|
| η = 1 - T_L/T_H | Carnot efficiency |
| COP_R = T_L/(T_H-T_L) | COP Refrigerator |
| COP_HP = T_H/(T_H-T_L) | COP Heat Pump |
| dS = δQ/T | Entropy definition |
| ΔS_universe ≥ 0 | Entropy increase principle |

## Unit III - Conduction
| Formula | Description |
|---------|-------------|
| Q = -kA(dT/dx) | Fourier's Law |
| Q = kA(T₁-T₂)/L | Plane wall |
| Q = 2πkL(T₁-T₂)/ln(r₂/r₁) | Hollow cylinder |
| Q = 4πk(T₁-T₂)/(1/r₁-1/r₂) | Hollow sphere |
| T_max = T_s + qR²/(4k) | Cylinder with heat gen |
| Q_fin = √(hPkAc)×θ_b×tanh(mL) | Fin (insulated tip) |

## Unit IV - Convection
| Formula | Description |
|---------|-------------|
| Q = hA(Ts-T∞) | Newton's Law of Cooling |
| Nu = 0.664 Re^0.5 Pr^(1/3) | Flat plate (laminar, avg) |
| Nu = 0.023 Re^0.8 Pr^n | Dittus-Boelter (pipe, turb) |
| Nu = C × Ra^n | Natural convection |
| Ra = Gr × Pr | Rayleigh number |

## Unit V - Radiation
| Formula | Description |
|---------|-------------|
| E_b = σT⁴ | Stefan-Boltzmann |
| λ_max × T = 2898 | Wien's Law |
| ε = α | Kirchhoff's Law |
| Q = Aσ(T₁⁴-T₂⁴)/(1/ε₁+1/ε₂-1) | Parallel plates |
| Q = ε₁A₁σ(T₁⁴-T₂⁴) | Small body in enclosure |
| Q_shield/Q_no_shield = 1/(N+1) | N radiation shields |

---

> **📖 Study Tip:** Focus on understanding the concepts first, then memorize the formulas. Most problems follow a pattern: identify the geometry → choose the right formula → substitute values → solve. Always check units!

---
*End of Study Material*
