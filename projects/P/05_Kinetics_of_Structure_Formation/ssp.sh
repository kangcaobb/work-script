#!/bin/bash -x
#SBATCH --account=memm
#SBATCH --partition=booster
#SBATCH --time=03:00:00
#SBATCH --gres=gpu:1
srun ./AB_SCFT_RK2_256