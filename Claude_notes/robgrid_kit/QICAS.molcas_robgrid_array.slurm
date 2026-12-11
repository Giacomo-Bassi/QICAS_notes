#!/bin/bash
#SBATCH --job-name=robgrid
#SBATCH --output=robgrid_%A_%a.slurmout
#SBATCH --error=robgrid_%A_%a.slurmerr
#SBATCH --clusters=httc
#SBATCH --partition=httc_std
#SBATCH --mail-user=g.bassi@tum.de
#SBATCH --mail-type=FAIL
#SBATCH --cpus-per-task=16
#SBATCH --time=0-23:55:00
#SBATCH --mem=50000
#SBATCH --qos=httc_light
#SBATCH --export=ALL
# Robustness grid (Claude_notes/09_robustness_showcase_design.md), one input per array task:
#   line (SLURM_ARRAY_TASK_ID + 1) of <TREE>/prep_dir/joblist_<FAMILY>.txt -> <TREE>/prep_dir/<line>.inp
# The inputs and job lists are written by make_robgrid_inputs.py. Each system has its own tree,
# so the O2 and CopperOx sorters never see these runs and their (m, conv_thresh) keys cannot collide.
#
# O2 (50 GB, as the O2 scans):
#   sbatch --array=0-5     --export=ALL,TREE=O2_robgrid,FAMILY=o2_anchor QICAS.molcas_robgrid_array.slurm
#   sbatch --array=0-179%10 --export=ALL,TREE=O2_robgrid,FAMILY=o2_grid  QICAS.molcas_robgrid_array.slurm
#   sbatch --array=0-59%10  --export=ALL,TREE=O2_robgrid,FAMILY=o2_rnd   QICAS.molcas_robgrid_array.slurm
# Cu2O2 36o (the 2-RDM needs ~173 GB at any m, findings §30; one job per 240 GB node):
#   sbatch --array=0-41%6 --mem=230000 --export=ALL,TREE=CopperOx_robgrid,FAMILY=cu2o2_36o \
#          QICAS.molcas_robgrid_array.slurm
# (command-line --mem/--partition/--qos override the #SBATCH lines above)

source /dss/dsshome1/03/go67sec2/.bashrc
source /dss/dsshome1/03/go67sec2/code/bashScripts/run_molcas_slurm.sh
load_molcas_22_gcc
echo "Modules loaded"

PATH_MOLCAS=/dss/dsshome1/03/go67sec2/code/OpenMolcas-QICAS_dev/build
export MOLCAS_TRAP=YES

MAIN_DIR=/dss/dsshome1/03/go67sec2/Projects/QICAS/Implementation_data/${TREE}
JOBLIST=${MAIN_DIR}/prep_dir/joblist_${FAMILY}.txt
JOB_NAME=$(sed -n "$((SLURM_ARRAY_TASK_ID + 1))p" "$JOBLIST" 2>/dev/null)

if [ -z "$TREE" ] || [ -z "$FAMILY" ] || [ -z "$JOB_NAME" ] || [ ! -f "${MAIN_DIR}/prep_dir/${JOB_NAME}.inp" ]; then
    echo "Error: no input for TREE='${TREE}' FAMILY='${FAMILY}' array task ${SLURM_ARRAY_TASK_ID} (${JOB_NAME})." \
        >> "/dss/dsshome1/03/go67sec2/Projects/QICAS/Implementation_data/Slurm_sbatch.log"
    exit 1
fi

run_calc_slurm -j "$JOB_NAME" -d "$MAIN_DIR" -p "$PATH_MOLCAS" -t molcas
