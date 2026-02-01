
import json
import base64
import zlib
import struct

MAP_FILE = "maps/map2_level_2.json"

# GIDs for Level 2
GID_PLANET_MID = 97    # Surface
GID_PLANET_DEEP = 81   # Deep ground
GID_CRATE = 22         # Wall
GID_LAVA_TOP = 73      # Surface Lava
GID_LAVA_DEEP = 72     # Deep Lava
GID_COIN = 1          # Gold Coin (Checking map2_level_2: coinGold id 1 -> GID 2)
# Wait, let's verify coin GID quickly. map2_level_2 has firstgid 1. 
# coinBronze id 0 -> GID 1. coinGold id 1 -> GID 2.
GID_COIN_GOLD = 2

def decode_layer(data_str):
    if not data_str: return []
    compressed_data = base64.b64decode(data_str)
    bytes_data = zlib.decompress(compressed_data)
    return list(struct.unpack(f'<{len(bytes_data)//4}I', bytes_data))

def encode_layer(data_list):
    bytes_data = struct.pack(f'<{len(data_list)}I', *data_list)
    compressed_data = zlib.compress(bytes_data)
    return base64.b64encode(compressed_data).decode('utf-8')

def main():
    with open(MAP_FILE, 'r') as f:
        map_data = json.load(f)

    # 40x15
    width = 40
    height = 15
    
    # helper to get index
    def idx(x, y):
        return y * width + x

    # --- 1. Platforms Layer ---
    platforms_data = [0] * (width * height)
    
    # Zone 1: Enemy Patrol (0-15)
    for x in range(16):
        platforms_data[idx(x, 14)] = GID_PLANET_DEEP
        platforms_data[idx(x, 13)] = GID_PLANET_MID
    
    # Walls for enemies (Enemies spawn at ~7 and ~12)
    # Place walls at 4 and 15 (on top of surface i.e. Row 12)
    platforms_data[idx(4, 12)] = GID_CRATE
    platforms_data[idx(15, 12)] = GID_CRATE

    # Zone 2: Gaps & Floating Platforms
    # Platform 1 (19-21)
    for x in range(19, 22):
        platforms_data[idx(x, 10)] = GID_PLANET_MID
        
    # Zone 3: Lava Pit Platforms (25-35)
    # Step 1 (24-26) - Lower
    for x in range(24, 27):
        platforms_data[idx(x, 11)] = GID_PLANET_MID
        
    # Step 2 (29-31) - Higher
    for x in range(29, 32):
        platforms_data[idx(x, 9)] = GID_PLANET_MID
        
    # Step 3 (33-35) - Lower
    for x in range(33, 36):
        platforms_data[idx(x, 11)] = GID_PLANET_MID

    # Zone 4: Exit (36-39)
    for x in range(36, 40):
        platforms_data[idx(x, 14)] = GID_PLANET_DEEP
        platforms_data[idx(x, 13)] = GID_PLANET_MID

    # --- 2. Don't Touch Layer (Lava) ---
    dont_touch_data = [0] * (width * height)
    
    # Lava under gap and section (starts at 16, goes to 35)
    for x in range(16, 36):
        dont_touch_data[idx(x, 14)] = GID_LAVA_TOP
        
    # --- 3. Coins ---
    coins_data = [0] * (width * height)
    coins_data[idx(20, 8)] = GID_COIN_GOLD
    coins_data[idx(25, 9)] = GID_COIN_GOLD
    coins_data[idx(30, 7)] = GID_COIN_GOLD
    coins_data[idx(34, 9)] = GID_COIN_GOLD

    # Apply updates
    for layer in map_data['layers']:
        if layer['name'] == "Platforms":
            layer['data'] = encode_layer(platforms_data)
        elif layer['name'] == "Don't Touch":
            layer['data'] = encode_layer(dont_touch_data)
            layer['visible'] = True # Ensure visible
        elif layer['name'] == "Coins":
            layer['data'] = encode_layer(coins_data)

    with open(MAP_FILE, 'w') as f:
        json.dump(map_data, f, indent=1)

    print(f"Propagated Redesign to {MAP_FILE}")

if __name__ == "__main__":
    main()
