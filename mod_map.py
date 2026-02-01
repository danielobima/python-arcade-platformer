
import json
import base64
import zlib
import struct

MAP_FILE = "maps/map2_level_2.json"

def decode_layer(data_str):
    # Decode base64
    compressed_data = base64.b64decode(data_str)
    # Decompress zlib
    bytes_data = zlib.decompress(compressed_data)
    # Unpack bytes to integers (little-endian unsigned int)
    # Layer is width * height integers
    return list(struct.unpack(f'<{len(bytes_data)//4}I', bytes_data))

def encode_layer(data_list):
    # Pack integers to bytes
    bytes_data = struct.pack(f'<{len(data_list)}I', *data_list)
    # Compress zlib
    compressed_data = zlib.compress(bytes_data)
    # Encode base64
    return base64.b64encode(compressed_data).decode('utf-8')

def print_grid(width, height, data):
    print(f"Map Size: {width}x{height}")
    for y in range(height):
        row_str = ""
        for x in range(width):
            gid = data[y * width + x]
            if gid == 0:
                row_str += "."
            else:
                row_str += "#"
        print(f"{y:02d}: {row_str}")

def main():
    with open(MAP_FILE, 'r') as f:
        map_data = json.load(f)

    layer = next(l for l in map_data['layers'] if l['name'] == "Platforms")
    width = layer['width']
    height = layer['height']
    data = decode_layer(layer['data'])

    print("--- Current Map Layout ---")
    print_grid(width, height, data)
    
    # Modify: Add walls at (x=4, y=13) and (x=16, y=13)
    # Row 13 is one tile above the floor at Row 14
    wall_gid = 1 # boxCrate
    
    # Ensure we don't overwrite if not empty, though forcing is fine here
    data[13 * width + 4] = wall_gid
    data[13 * width + 16] = wall_gid
    
    print("\n--- Modified Map Layout ---")
    print_grid(width, height, data)
    
    # Save
    layer['data'] = encode_layer(data)
    with open(MAP_FILE, 'w') as f:
        json.dump(map_data, f, indent=1) # Minimal indentation to verify
        
    print(f"\nSaved modified map to {MAP_FILE}")

if __name__ == "__main__":
    main()
