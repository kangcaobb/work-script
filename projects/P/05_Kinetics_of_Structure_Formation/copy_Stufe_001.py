import os
import shutil
#
#current_path = os.path.abspath(__file__)
#pwd = os.path.dirname(current_path)
#
def main():
    for i in range(63,64):
        for j in [32]:
            source_path = f"/media/kcao/5c71f109-e48e-45db-aecd-ae8f66cce0ce/Alchemistische_Transformation/Nonequilibrium_Self_Assembly/LineareAB/chi_ab_dp.eq.23.0/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/Stufe_001"
            pwd = "/home/kcao/桌面"
            target_path = os.path.join(pwd, f"chi_ab_dp.eq.23.0/FaiA.eq.0{i}over128_P_INIT/05_Kinetics_of_Structure_Formation/Ns.eq.128_RK2_Method/FaiA.eq.0{j}over128_ACB/Stufe_001")
            if not os.path.exists(target_path):
                os.makedirs(target_path)
            for root, dir, files in os.walk(source_path):
                for file in files:
                    source_file = os.path.join(source_path, file)
                    target_file = os.path.join(target_path, file)
                    shutil.copy2(source_file, target_file)
            print(f"Done------i={i}-j={j}")

if __name__ == "__main__":
    main()