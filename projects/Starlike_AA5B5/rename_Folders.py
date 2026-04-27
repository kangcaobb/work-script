from pathlib import Path
import logging
#--------logging--------
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def main() -> None:
    for i in range(1171, 1246+1, 5):
        for j in range(i-15, 0, -15):
            target_path = Path(f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/Starlike_AA5B5/chi_ab_dp.eq.60.0/FaiA.eq.2336over4096/Tau.eq.{i}over2336_P_INIT/02_Generation_of_Starting_Unstable_States/number_of_basis_functions.eq.502/02_Type_Zwei/FaiA.eq.{j:04d}over4096_CAAmBm/")
            new_name = f"FaiA.eq.{(2336-i)+j:04d}over4096_CAAmBm"
            target_path.rename(target_path.parent / new_name)
            # logger.info(f"Renamed {target_path.name} to {new_name}")

if __name__ == "__main__":
    main()
