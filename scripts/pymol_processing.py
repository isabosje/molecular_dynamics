
import sys
from pymol import cmd
import pymol

def open_pymol_file():

    try:
        # Start PyMOL
        pymol.finish_launching(['pymol', '-qc'])

        # File paths
        file_path_mutation = r"C:\Users\isaro\Documents\bioinformatica_jaar_3\modelleren_kanker\mutatie-MD.gro"
        file_path_wildtype = r"C:\Users\isaro\Documents\bioinformatica_jaar_3\modelleren_kanker\normaal-MD.gro"

        trajectory_mutation = r"C:\Users\isaro\Documents\bioinformatica_jaar_3\modelleren_kanker\mutatie-MD.xtc"
        trajectory_wildtype = r"C:\Users\isaro\Documents\bioinformatica_jaar_3\modelleren_kanker\normaal-MD.xtc"

        # Load structures
        cmd.load(file_path_mutation, "mutation")
        cmd.load(file_path_wildtype, "wildtype")

        # Load trajectories
        cmd.load_traj(trajectory_mutation, "mutation")
        cmd.load_traj(trajectory_wildtype, "wildtype")

        # Show proteins
        cmd.hide("everything")
        cmd.show("cartoon")

        # Set colors
        cmd.color("red", "mutation")
        cmd.color("blue", "wildtype")

        # Adjust view
        cmd.orient()
        cmd.zoom()

        # Save image
        cmd.ray(2000, 2000)
        cmd.png("protein_comparison.png", dpi=300)

    except FileNotFoundError as e:
        print(f"Error: {e}")

    except Exception as e:
        print(f"Unexpected error: {e}")


def main():
    open_pymol_file()

if __name__ == "__main__":
    main()
