from pymol import cmd
import pymol
import os
import imageio_ffmpeg
import shutil

# Find FFmpeg
ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
ffmpeg_exe = os.path.join(os.path.dirname(ffmpeg_path), "ffmpeg.exe")

# Rename FFmpeg and add it to PATH
shutil.copy2(ffmpeg_path, ffmpeg_exe)
os.environ["PATH"] = os.path.dirname(ffmpeg_exe) + os.pathsep + os.environ["PATH"]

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
        cmd.load_traj(trajectory_mutation, "mutation", interval=10)
        cmd.load_traj(trajectory_wildtype, "wildtype", interval=10)

        # Align structures
        cmd.intra_fit("mutation")
        cmd.intra_fit("wildtype")
        cmd.align("mutation", "wildtype")

        # Show proteins
        cmd.hide("everything")
        cmd.show("cartoon", "mutation")
        cmd.show("cartoon", "wildtype")

        # Set colors
        cmd.color("red", "mutation")
        cmd.color("blue", "wildtype")

        # Adjust view
        cmd.orient("mutation or wildtype")
        cmd.zoom("mutation or wildtype", buffer=5)

        # Get and set camera view
        view = cmd.get_view()
        cmd.set_view(view)

        # Set background color
        cmd.bg_color("white")

        # Save image
        cmd.frame(1)
        cmd.ray(3000, 3000)
        cmd.png("protein_comparison.png", dpi=300)

        # Create movie
        number_of_frames = min(
            cmd.count_states("mutation"),
            cmd.count_states("wildtype")
        )

        cmd.mset(f"1 -{number_of_frames}")

        # Save movie as MP4
        cmd.movie.produce(
            "protein_comparison.mp4",
            quality=90,
            encoder="ffmpeg"
        )

    except FileNotFoundError as e:
        print(f"File not found: {e}")

    except Exception as e:
        print(f"Unexpected error: {e}")


def main():
    open_pymol_file()

if __name__ == "__main__":
    main()
