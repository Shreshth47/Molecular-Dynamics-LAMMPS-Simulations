import os

def create_long_chain_xyz(input_data, output_xyz, repeats):
    atoms = []
    parsing_atoms = False
    
    # 1. Read the LAMMPS data file
    try:
        with open(input_data, 'r') as f:
            for line in f:
                # Identify the start of the Atoms section
                if line.startswith('Atoms'):
                    parsing_atoms = True
                    continue
                # Stop parsing if we hit the next section
                elif line.startswith('Velocities') or line.startswith('Bonds'):
                    parsing_atoms = False
                
                # Parse the atom lines (atom-ID mol-ID atom-type q x y z)
                if parsing_atoms and len(line.split()) >= 7:
                    parts = line.split()
                    atom_type = int(parts[2])
                    x, y, z = float(parts[4]), float(parts[5]), float(parts[6])
                    
                    # Map your LAMMPS types to actual elements
                    type_map = {1: 'C', 2: 'O', 3: 'H', 4: 'Na'}
                    element = type_map.get(atom_type, 'C')
                    
                    atoms.append((element, x, y, z))
    except FileNotFoundError:
        print(f"Error: Could not find '{input_data}'. Ensure the file is in the same directory.")
        return

    if not atoms:
        print("Error: Could not extract atoms. Check the formatting of your data file.")
        return

    # 2. Write the duplicated atoms to an XYZ file
    total_atoms = len(atoms) * repeats
    
    # Shift distance to prevent the duplicated chains from overlapping exactly
    # Based on your coordinates, a shift of 10 Angstroms along the X-axis is a safe start
    shift_distance = 10.0 

    with open(output_xyz, 'w') as f_out:
        # standard XYZ format requires the total atom count on the first line
        f_out.write(f"{total_atoms}\n")
        f_out.write(f"Generated long polymer chain from {input_data}\n")
        
        for i in range(repeats):
            x_shift = i * shift_distance
            for element, x, y, z in atoms:
                f_out.write(f"{element} {x + x_shift:.5f} {y:.5f} {z:.5f}\n")
    
    print(f"Success! Saved '{output_xyz}' with {total_atoms} atoms.")

# Run the function: input file, output file, number of repeats (51 * 39 = 1989 atoms)
create_long_chain_xyz('peo_final.data', 'single_chain_2000.xyz', 51)