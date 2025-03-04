import argparse
import numpy as np
import os
import csv
import pandas as pd
import matplotlib.pyplot as plt

# Global parameters
output_dir = 'output/'
bin_size = 10

def main():
    ## set up
    args = parse_args()
    csv_file = args.file
    layer = args.layer

    if ('filter' in csv_file):
        data_type = 'filter'
    elif ('ifmap' in csv_file):
        data_type = 'ifmap'
    elif ('ofmap' in csv_file):
        data_type = 'ofmap'

    if (args.output):
        output_file = output_dir + args.output
    else:
        output_file = output_dir + data_type + '_graphs.png'

    graphed_fig = graph(csv_file, layer)
    graphed_fig.savefig(output_file)

    return

# (expected csv_files order: ifmap, filter, ofmap)
def export_graph(csv_files, layer):
    return graph(csv_files, layer)

#######
# Purpose: parses lifetimes csv file and creates graphs, when called as a subfunction of main python script
# input: csv files, output name
# output: Figure object
#######
def graph(csv_files: list, layer: str):
    num_plots = len(csv_files)
    fig, ax = plt.subplots(num_plots, 1, figsize=(10, 5 * num_plots))

    for i in range(num_plots):
        ## setup data
        data_type = os.path.basename(csv_files[i]).partition('_')[0]
        data = []
        with open(csv_files[i]) as f:
            reader = csv.reader(f)
            for row in reader:
                data.append(row[1:])  # Skip the first column

        flat_data = [int(val) for sublist in data for val in sublist] # condensed flattening of 2d

        # create histogram
        ax[i].hist(flat_data, bins=np.arange(min(flat_data), max(flat_data) + bin_size, bin_size), edgecolor='black')
        ax[i].set_xlabel("Lifetime (cycles)")
        ax[i].set_ylabel("Frequency")
        ax[i].set_title(("Histogram of Data Lifetimes for scale_sim Simulation, " + layer + data_type))

    # plt.tight_layout()
    fig.subplots_adjust(hspace=0.5)

    print("# Graph produced")
    return fig

#######
# Purpose: parses command line arguments
# input:
# output: argparse object with parsed variables
#######
def parse_args():
    parser = argparse.ArgumentParser(prog='create_graphs.py')
    parser.add_argument('-f', '--file')
    parser.add_argument('-o', '--output')
    parser.add_argument('-l', '--layer')

    args = parser.parse_args()

    return args

if __name__ == '__main__':
    main()