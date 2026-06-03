import pandas as pd
import matplotlib.pyplot as plt

def plot_battery_data(file_path):
    try:
        # Load the Excel file
        xl = pd.ExcelFile(file_path)
        
        # --- Graph 1: Typical Charge Characteristics ---
        df_charge = xl.parse('Charge')
        fig, ax1 = plt.subplots(figsize=(8, 5))
        ax1.set_xlabel('Time (h)')
        ax1.set_ylabel('Voltage (V)', color='tab:red')
        ax1.plot(df_charge['Time (h)'], df_charge['Voltage (V)'], color='tab:red', label='Voltage')
        
        ax2 = ax1.twinx()
        ax2.set_ylabel('Current (mA) & Capacity (mAh)', color='tab:blue')
        ax2.plot(df_charge['Time (h)'], df_charge['Current (mA)'], color='tab:blue', linestyle='--', label='Current')
        ax2.plot(df_charge['Time (h)'], df_charge['Capacity (mAh)'], color='tab:green', label='Capacity')
        plt.title('LIR18650 Typical Charge Characteristics')
        plt.savefig('charge_characteristics.png')

        # --- Graph 2: Typical Discharge Characteristics ---
        df_discharge = xl.parse('Discharge')
        plt.figure(figsize=(8, 5))
        # Matches columns: 0.2C (V), 0.5C (V), 1C (V)
        for rate in ['0.2C (V)', '0.5C (V)', '1C (V)']:
            plt.plot(df_discharge['Capacity (%)'], df_discharge[rate], label=rate.split(' ')[0])
        plt.xlabel('Capacity (%)')
        plt.ylabel('Voltage (V)')
        plt.title('LIR18650 Typical Discharge Characteristics (25°C)')
        plt.legend()
        plt.grid(True)
        plt.savefig('discharge_characteristics.png')

        # --- Graph 3: Temperature Performance (CORRECTED) ---
        df_temp = xl.parse('Temperature')
        plt.figure(figsize=(8, 5))
        # Updated naming to match simple 'C' without degree symbol
        temps = ['-20C (V)', '-10C (V)', '0C (V)', '10C (V)', '55C (V)']
        for temp in temps:
            if temp in df_temp.columns:
                plt.plot(df_temp['Capacity (%)'], df_temp[temp], label=temp.replace(' (V)', ''))
            else:
                print(f"Warning: Column '{temp}' not found in Temperature sheet.")

        plt.xlabel('Capacity (%)')
        plt.ylabel('Voltage (V)')
        plt.title('LIR18650 Typical Discharge Characteristics At Different Temperatures')
        plt.legend()
        plt.grid(True)
        plt.savefig('temperature_characteristics.png')
        
        print("Success: All graphs generated and saved.")
        plt.show()

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    plot_battery_data('battery_data.xlsx')