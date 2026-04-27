#!/bin/bash -x
#SBATCH --account=memm
#SBATCH --partition=booster
#SBATCH --time=06:00:00
#SBATCH --gres=gpu:1
srun ./AB_NC_DSCFT_RK2_256