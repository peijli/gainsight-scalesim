#!/bin/bash

PARENT_DIR="/home/mathu/gainsight-scalesim/scale-sim-outputs"
OUTPUT_DIR="/data/mathu/gainsight-outputs/"

# Define the Python script
PYTHON_SCRIPT="/home/mathu/gainsight-scalesim/python/run.py"

# Iterate over all items in the parent directory
for folder in "$PARENT_DIR"/*; do
    if [[ -d "$folder" && "$(basename "$folder")" == *bert* ]]; then
        folder_name=$(basename "$folder")  # Extract just the folder name
        echo "Processing $folder_name"
        python3 $PYTHON_SCRIPT -s $PARENT_DIR/$folder_name -o $OUTPUT_DIR
    fi
done

echo "All folders processed!"
