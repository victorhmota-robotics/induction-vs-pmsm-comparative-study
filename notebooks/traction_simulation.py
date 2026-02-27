import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Parameters for typical EV motors (approximate for comparison)
# IM: Induction Motor
# PMSM: Permanent Magnet Synchronous Motor

# Rated Power (kW)
P_rated = 150 
# Max Speed (RPM)
n_max = 12000
# Torque (Nm)
T_max = 300

def efficiency_model(T, n, motor_type='PMSM'):
    """
    Simplified efficiency model based on common motor characteristics.
    T: Torque (Nm)
    n: Speed (RPM)
    """
    # Normalize torque and speed
    T_norm = T / T_max
    n_norm = n / n_max
    
    # Power (W)
    P_out = T * (n * 2 * np.pi / 60)
    
    if motor_type == 'PMSM':
        # PMSM: High efficiency, especially at partial loads
        # Losses: Copper (I^2*R), Iron (f^2), Mechanical (f^3)
        # PMSM has no rotor copper losses
        k_copper = 0.02 * P_rated * 1000
        k_iron = 0.01 * P_rated * 1000
        k_mech = 0.005 * P_rated * 1000
        
        losses = k_copper * T_norm**2 + k_iron * n_norm**1.5 + k_mech * n_norm**2
        eta = P_out / (P_out + losses + 500) # 500W base loss
    else:
        # IM: Lower efficiency, higher rotor losses
        k_copper_stator = 0.03 * P_rated * 1000
        k_copper_rotor = 0.02 * P_rated * 1000
        k_iron = 0.015 * P_rated * 1000
        k_mech = 0.005 * P_rated * 1000
        
        losses = (k_copper_stator + k_copper_rotor) * T_norm**2 + k_iron * n_norm**1.5 + k_mech * n_norm**2
        eta = P_out / (P_out + losses + 800) # 800W base loss
        
    return np.clip(eta, 0.1, 0.98)

# 1. Efficiency Map Simulation
speeds = np.linspace(500, n_max, 50)
torques = np.linspace(10, T_max, 50)
S, T = np.meshgrid(speeds, torques)

eff_pmsm = np.vectorize(lambda s, t: efficiency_model(t, s, 'PMSM'))(S, T)
eff_im = np.vectorize(lambda s, t: efficiency_model(t, s, 'IM'))(S, T)

# 2. Consumption in Different Speeds (WLTP-like analysis)
# Vehicle parameters
mass = 1800 # kg
Cd = 0.24 # Aerodynamic coefficient
A = 2.2 # Frontal area (m2)
rho = 1.225 # Air density (kg/m3)
Cr = 0.012 # Rolling resistance

def vehicle_power(v_kmh):
    v = v_kmh / 3.6
    F_roll = mass * 9.81 * Cr
    F_aero = 0.5 * rho * Cd * A * v**2
    P_req = (F_roll + F_aero) * v
    return P_req

v_list = np.array([40, 80, 120]) # km/h
results = []

for v in v_list:
    P_req = vehicle_power(v)
    # Assume gear ratio such that motor speed is proportional to v
    # 100 km/h -> 6000 RPM (typical)
    n_motor = (v / 100) * 6000
    T_motor = P_req / (n_motor * 2 * np.pi / 60)
    
    eta_pmsm = efficiency_model(T_motor, n_motor, 'PMSM')
    eta_im = efficiency_model(T_motor, n_motor, 'IM')
    
    results.append({
        'Speed (km/h)': v,
        'Power Req (kW)': P_req / 1000,
        'Efficiency PMSM': eta_pmsm,
        'Efficiency IM': eta_im,
        'Consumption PMSM (kWh/100km)': (P_req / eta_pmsm / (v/3.6)) * (100000 / 3600000),
        'Consumption IM (kWh/100km)': (P_req / eta_im / (v/3.6)) * (100000 / 3600000)
    })

df_cons = pd.DataFrame(results)
df_cons.to_csv('simulation_results.csv', index=False)

# 3. Thermal Analysis (Simplified)
# Heat generated = Losses
# Temperature rise dT = Q / (h * A)
# Let's simulate temperature rise over time at rated power
time = np.linspace(0, 3600, 100) # 1 hour
def thermal_sim(motor_type='PMSM'):
    # Loss at rated power
    P_loss = (1 - 0.96) * P_rated * 1000 if motor_type == 'PMSM' else (1 - 0.92) * P_rated * 1000
    C_thermal = 80000 # J/K (Simplified heat capacity)
    R_thermal = 0.02 # K/W (Thermal resistance to ambient)
    T_amb = 25
    
    # dT/dt = (P_loss - (T - T_amb)/R_thermal) / C_thermal
    T_motor = [T_amb]
    dt = time[1] - time[0]
    for _ in range(len(time)-1):
        dT = (P_loss - (T_motor[-1] - T_amb) / R_thermal) / C_thermal * dt
        T_motor.append(T_motor[-1] + dT)
    return T_motor

temp_pmsm = thermal_sim('PMSM')
temp_im = thermal_sim('IM')

# Plotting
plt.figure(figsize=(15, 10))

# Subplot 1: Efficiency Comparison
plt.subplot(2, 2, 1)
plt.contourf(S, T, eff_pmsm, levels=20, cmap='viridis')
plt.colorbar(label='Efficiency')
plt.title('PMSM Efficiency Map')
plt.xlabel('Speed (RPM)')
plt.ylabel('Torque (Nm)')

plt.subplot(2, 2, 2)
plt.contourf(S, T, eff_im, levels=20, cmap='plasma')
plt.colorbar(label='Efficiency')
plt.title('Induction Motor Efficiency Map')
plt.xlabel('Speed (RPM)')
plt.ylabel('Torque (Nm)')

# Subplot 3: Consumption
plt.subplot(2, 2, 3)
x = np.arange(len(v_list))
width = 0.35
plt.bar(x - width/2, df_cons['Consumption PMSM (kWh/100km)'], width, label='PMSM')
plt.bar(x + width/2, df_cons['Consumption IM (kWh/100km)'], width, label='IM')
plt.xticks(x, v_list)
plt.ylabel('Consumption (kWh/100km)')
plt.xlabel('Speed (km/h)')
plt.title('Energy Consumption Comparison')
plt.legend()

# Subplot 4: Thermal
plt.subplot(2, 2, 4)
plt.plot(time/60, temp_pmsm, label='PMSM')
plt.plot(time/60, temp_im, label='IM')
plt.xlabel('Time (min)')
plt.ylabel('Temperature (°C)')
plt.title('Motor Temperature Rise (Rated Power)')
plt.legend()

plt.tight_layout()
plt.savefig('simulation_plots.png')
print("Simulations complete. Results saved.")
