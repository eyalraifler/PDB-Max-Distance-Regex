import math
import re
import os

def extract_atom_coordinates(file_path):
    """
    Extracts x, y, z coordinates of atoms in chain A using Regular Expressions.
    """
    atom_positions = []
    pattern = re.compile(r'^ATOM\s+\d+\s+\S+\s+\S+\s+A\s+\d+\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)')
    
    try:
        with open(file_path, "r") as input_file:
            for line in input_file:
                match = pattern.match(line)
                if match:
                    x = float(match.group(1))
                    y = float(match.group(2))
                    z = float(match.group(3))
                    atom_positions.append((x, y, z))
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return []
        
    return atom_positions

def find_maximum_distance(atom_positions):
    """
    Finds the maximum distance between any two atoms in the list.
    """
    max_d2 = 0.0
    n = len(atom_positions)
    
    for i in range(n):
        for j in range(i + 1, n):
            p1 = atom_positions[i]
            p2 = atom_positions[j]
            
            d2 = (p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2
            if d2 > max_d2:
                max_d2 = d2
                
    return math.sqrt(max_d2)

def main():


    input_pdb = "Data/3W8W.pdb"
    print(f"Processing {input_pdb}...")

    coords = extract_atom_coordinates(input_pdb)
    
    if coords:
        max_dist = find_maximum_distance(coords)
        output_path = "Result/max_distance.txt"
        
        with open(output_path, "w") as result_file:
            result_file.write(f"The maximum distance between any two atoms in chain A of 3W8W is: {max_dist:.3f} Angstroms.\n")
        
        print(f"Success! Max distance: {max_dist:.2f} A. Result saved to {output_path}")
    else:
        print("No valid atoms found in chain A.")

if __name__ == "__main__":
    main()