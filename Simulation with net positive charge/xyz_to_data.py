import os

def convert_to_data(original_data_file, xyz_file, output_file):
    # 1. Parse the original topology and charges
    original_atoms = []
    original_bonds = []
    original_angles = []
    
    section = None
    with open(original_data_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line: continue
            
            if line == 'Atoms # full': section = 'Atoms'
            elif line == 'Bonds': section = 'Bonds'
            elif line == 'Angles': section = 'Angles'
            elif line in ['Masses', 'Pair Coeffs # lj/cut/coul/cut', 'Bond Coeffs # harmonic', 'Angle Coeffs # harmonic', 'Velocities']: 
                section = None
            elif section == 'Atoms':
                parts = line.split()
                if len(parts) >= 7:
                    # id, mol, type, q, x, y, z
                    original_atoms.append({
                        'id': int(parts[0]), 'mol': int(parts[1]), 'type': int(parts[2]), 'q': float(parts[3])
                    })
            elif section == 'Bonds':
                parts = line.split()
                if len(parts) >= 4:
                    original_bonds.append([int(x) for x in parts])
            elif section == 'Angles':
                parts = line.split()
                if len(parts) >= 5:
                    original_angles.append([int(x) for x in parts])

    # Sort atoms by ID to ensure correct mapping
    original_atoms = sorted(original_atoms, key=lambda k: k['id'])
    num_atoms_per_monomer = len(original_atoms)
    num_bonds_per_monomer = len(original_bonds)
    num_angles_per_monomer = len(original_angles)

    # 2. Read the new packed coordinates
    new_coords = []
    with open(xyz_file, 'r') as f:
        lines = f.readlines()[2:] # Skip the first two header lines of XYZ
        for line in lines:
            parts = line.split()
            if len(parts) >= 4:
                new_coords.append((float(parts[1]), float(parts[2]), float(parts[3])))

    total_atoms = len(new_coords)
    num_monomers = total_atoms // num_atoms_per_monomer
    
    if total_atoms % num_atoms_per_monomer != 0:
        print("Error: The XYZ atom count does not perfectly divide by your monomer atom count.")
        return

    # 3. Write the new LAMMPS data file
    with open(output_file, 'w') as f:
        f.write("LAMMPS dense melt data file generated from Packmol XYZ\n\n")
        f.write(f"{total_atoms} atoms\n")
        f.write(f"{num_monomers * num_bonds_per_monomer} bonds\n")
        f.write(f"{num_monomers * num_angles_per_monomer} angles\n\n")
        
        f.write("4 atom types\n3 bond types\n6 angle types\n\n")
        
        # NOTE: Box size matches the 600 Angstrom box we used in Packmol to fit the chains!
        f.write("-300.0 300.0 xlo xhi\n-300.0 300.0 ylo yhi\n-300.0 300.0 zlo zhi\n\n")
        
        f.write("Masses\n\n1 12.011\n2 15.999\n3 1.008\n4 22.99\n\n")
        
        # Write Atoms
        f.write("Atoms # full\n\n")
        for i in range(num_monomers):
            for j, orig in enumerate(original_atoms):
                global_idx = i * num_atoms_per_monomer + j
                x, y, z = new_coords[global_idx]
                f.write(f"{global_idx + 1} {i + 1} {orig['type']} {orig['q']} {x:.5f} {y:.5f} {z:.5f}\n")
        
        # Write Bonds
        f.write("\nBonds\n\n")
        bond_id = 1
        for i in range(num_monomers):
            offset = i * num_atoms_per_monomer
            for b in original_bonds:
                f.write(f"{bond_id} {b[1]} {b[2] + offset} {b[3] + offset}\n")
                bond_id += 1
                
        # Write Angles
        f.write("\nAngles\n\n")
        angle_id = 1
        for i in range(num_monomers):
            offset = i * num_atoms_per_monomer
            for a in original_angles:
                f.write(f"{angle_id} {a[1]} {a[2] + offset} {a[3] + offset} {a[4] + offset}\n")
                angle_id += 1

    print(f"Success! Generated '{output_file}' with {total_atoms} atoms, preserving all OPLS charges.")

# Execute the conversion
convert_to_data('peo_final.data', 'dense_melt.xyz', 'dense_melt.data')