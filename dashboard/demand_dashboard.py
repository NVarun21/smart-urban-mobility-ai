import pandas as pd
import matplotlib.pyplot as plt

def plot_demand(csv='data/demand_sample.csv'):
    df = pd.read_csv(csv)
    grouped = df.groupby(['time_slot'])['expected_demand'].sum()
    grouped.plot(kind='line', marker='o', title='Total Demand by Time Slot')
    plt.xlabel('Time Slot'); plt.ylabel('Expected Demand')
    plt.tight_layout()
    plt.savefig('data/demand_plot.png')
    return 'data/demand_plot.png'

if __name__ == '__main__':
    print(plot_demand())
