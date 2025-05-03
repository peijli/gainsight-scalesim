"""
create_graphs.py

Module for generating data lifetime distribution graphs from processed SCALE-Sim traces.
"""
import argparse
import numpy as np
import os
import csv
import pandas as pd
import matplotlib.pyplot as plt

# Global parameters
output_dir = 'output/'
bin_size = 10

def main() -> None:
    """Main entry point for generating graphs from lifetime CSV data.

    Parses command-line arguments and generates graphs for the specified layer's data lifetimes.

    Returns:
        None
    """
    ## set up
    args = parse_args()
    csv_file = args.file
    layer = args.layer

    if (args.output):
        output_file = output_dir + args.output
    else:
        output_file = output_dir + layer + '_graphs.png'

    graphed_fig = graph(csv_file, layer)
    graphed_fig.savefig(output_file)

    return

#######
# Purpose: parses lifetimes csv file and creates graphs, when called as a subfunction of main python script
# input: csv file, output name
# output: Figure object
#######
def graph(csv_file: str, layer: str, addt_title: str) -> plt.Figure:
    """Generate histogram plots of data lifetimes for each memory type in a layer.

    Args:
        csv_file (str): Path to the CSV file containing lifetime data.
        layer (str): Name of the layer being analyzed.
        addt_title (str): Additional title string for the plot.

    Returns:
        matplotlib.figure.Figure: The generated figure object.
    """
    plot_types = ['ifmap', 'filter', 'ofmap']  # change if less than 3 data buffers; default is ifmap, filter, ofmap
    fig, ax = plt.subplots(len(plot_types), 1, figsize=(10, 5 * len(plot_types)))

    ## setup data
    data = {}
    for data_type in plot_types:
        data[data_type] = []
    with open(csv_file) as f:
        reader = csv.reader(f)
        # load each lifetime into corresponding list
        for row in reader:
            data_type, lifetime = row[0], row[2]
            data[data_type].append(int(lifetime))

    ## create histogram
    for i in range(len(plot_types)):
        ax[i].set_yscale('log')
        ax[i].hist(data[plot_types[i]], bins=np.arange(min(data[plot_types[i]]), max(data[plot_types[i]]) + bin_size, bin_size), edgecolor='black')
        ax[i].set_xlabel("Lifetime (cycles)")
        ax[i].set_ylabel("Frequency")
        ax[i].set_title(("Data Lifetime Frequencies, " + layer + ", " + plot_types[i] + " [" + addt_title + "]"))

    # plt.tight_layout()
    fig.subplots_adjust(hspace=0.5)

    print("# Graph produced")
    return fig

#######
# Purpose: parses command line arguments
# input:
# output: argparse object with parsed variables
#######
def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the create_graphs.py script.

    Returns:
        argparse.Namespace: Parsed arguments with file, output, and layer attributes.
    """
    parser = argparse.ArgumentParser(prog='create_graphs.py')
    parser.add_argument('-f', '--file')
    parser.add_argument('-o', '--output')
    parser.add_argument('-l', '--layer')

    args = parser.parse_args()

    return args

if __name__ == '__main__':
    main()