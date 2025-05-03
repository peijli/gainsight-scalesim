# SCALE-Sim Backend Python Scripts

The python scripts originally stored in this directory have been moved to the following locations:

- `run.py` has been moved to `$PROJECT_ROOT/backend/python-scripts/scale_sim.py`
- `parse_lifetimes.py` has been moved to `$PROJECT_ROOT/backend/python-scripts/scale_sim_parser.py`
- `create_graphs.py` has been moved to `$PROJECT_ROOT/backend/python-scripts/scale_sim_graphs.py`
- `scalesim_batch.sh` has been moved to `$PROJECT_ROOT/scripts/scalesim_batch.sh`

# Link run.py
ln -sf "$PROJECT_ROOT/backend/python-scripts/scale_sim.py" "$PROJECT_ROOT/backend/scalesim/python/run.py"

# Link parse_lifetimes.py
ln -sf "$PROJECT_ROOT/backend/python-scripts/scale_sim_parser.py" "$PROJECT_ROOT/backend/scalesim/python/parse_lifetimes.py"

# Link create_graphs.py
ln -sf "$PROJECT_ROOT/backend/python-scripts/scale_sim_graphs.py" "$PROJECT_ROOT/backend/scalesim/python/create_graphs.py"

# Link scalesim_batch.sh
ln -sf "$PROJECT_ROOT/scripts/scalesim_batch.sh" "$PROJECT_ROOT/backend/scalesim/python/scalesim_batch.sh"
