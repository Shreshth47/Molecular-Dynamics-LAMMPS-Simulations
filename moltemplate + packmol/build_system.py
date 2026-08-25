# build_system.py
# Generates a bulletproof system.lt file with explicit bond definitions

# Added encoding="utf-8" to fix the Windows character map error
with open("system.lt", "w", encoding="utf-8") as f:
    f.write('# system.lt\n')
    f.write('import "peo.lt"\n\n')
    
    # 1. Define the simulation box
    f.write('write_once("Data Boundary") {\n')
    f.write('  -300.0 300.0 xlo xhi\n')
    f.write('  -300.0 300.0 ylo yhi\n')
    f.write('  -300.0 300.0 zlo zhi\n')
    f.write('}\n\n')

    # 2. Build 5 chains and explicitly link every single monomer
    for chain_id in range(1, 6):
        x_shift = (chain_id - 1) * 50.0  # Space chains 50 Angstroms apart
        
        f.write(f'# --- CHAIN {chain_id} ---\n')
        f.write(f'chain{chain_id} = new PEO [50].move(0, 0, 3.5)\n')
        
        if x_shift > 0:
            f.write(f'chain{chain_id}[*].move({x_shift}, 0, 0)\n')

        # Write the 49 explicit bonds for this chain
        f.write('write("Data Bonds") {\n')
        for i in range(49):
            f.write(f'  $bond:link{chain_id}_{i} @bond:PEO/2 $atom:chain{chain_id}[{i}]/O3 $atom:chain{chain_id}[{i+1}]/C1\n')
        f.write('}\n\n')

print("Success! Generated a flat, foolproof system.lt file.")