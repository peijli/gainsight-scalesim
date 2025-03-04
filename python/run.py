import argparse
import numpy as np
import os
import csv
import pandas as pd
import matplotlib.pyplot as plt

import parse_lifetimes
import create_graphs

# Global parameters
trace_list = [  ['ifmap', 'IFMAP_SRAM_TRACE.csv', 'IFMAP_DRAM_TRACE.csv'],
                ['filter', 'FILTER_SRAM_TRACE.csv', 'FILTER_DRAM_TRACE.csv'],
                ['ofmap', 'OFMAP_DRAM_TRACE.csv', 'OFMAP_SRAM_TRACE.csv']]
width = os.get_terminal_size().columns 
ignore_list = []

def main():
    ## set up
    args = parse_args()
    src_dir = args.source
    
    if (args.output_dir):
        output_dir = args.output_dir
    else:
        output_dir = 'output/'

    project_name = os.path.basename(src_dir)

    ## parse all layers and write to lifetime csv files, then produce graphs
    for root, dirs, files in os.walk(src_dir):
        if (root == src_dir or 'layer' not in root):
            continue

        layer_name = os.path.basename(root)
        output_subdir = output_dir + project_name + '/' + layer_name + '/'
        csv_file = output_subdir + layer_name + '_lifetime_data.csv' # default from parse_lifetimes.py
        output_graph = output_subdir + 'graph.png'

        if os.path.exists(output_graph): # already generated
            continue

        if (layer_name in ignore_list): # FIXME: ignored layers which cause long runtimes
            continue

        print('=' * width)
        print('Working on', layer_name)

        if not os.path.exists(output_subdir):
            os.makedirs(output_subdir)

        ## PARSE
        freq_data = parse_lifetimes.parse_lifetimes(root, output_dir)

        ## AGGREGATE
        headers = ['subdivision','lifetime avg','lifetime median','lifetime 90th%','lifetime max','read freq','write freq']
        aggregate_data = get_aggregate(csv_file, freq_data)

        
        ## GRAPH
        # fig = create_graphs.export_graph(csv_files, layer_name)
        # fig.savefig(output_graph)

    return


#######
# Purpose: parses lifetimes in csv file and returns aggregate data, per data type (ifmap, ofmap, filter)
# input: path to csv file; frequencies from parse_lifetimes
# output: dictionary
#######
def get_aggregate(csv_file, freq_data):
    df = pd.read_csv(csv_file, header=None, names=["data_type", "addr", "lifetime"])
    stats = df.groupby("data_type")["lifetime"].agg(
        mean="mean",
        median="median",
        percentile_90=lambda x: x.quantile(0.9),
        max="max"
    )

    aggregate_data = {
        'ifmap': [],
        'filter': [],
        'ofmap': []
    }

    for key in aggregate_data:
        aggregate_data[key].append(stats['mean'][key])
        aggregate_data[key].append(stats['median'][key])
        aggregate_data[key].append(stats['percentile_90'][key])
        aggregate_data[key].append(stats['max'][key])
        aggregate_data[key].append(freq_data[key][0])
        aggregate_data[key].append(freq_data[key][1])

    return aggregate_data

#######
# Purpose: parses command line arguments
# input:
# output: argparse object with parsed variables
#######
def parse_args():
    parser = argparse.ArgumentParser(prog='run.py')
    parser.add_argument('-s', '--source',  required=True,
                    help="Path to folder with layer subdirs.",
                    type=os.path.abspath)
    parser.add_argument('-o', '--output_dir')

    args = parser.parse_args()

    return args

if __name__ == '__main__':
    main()
