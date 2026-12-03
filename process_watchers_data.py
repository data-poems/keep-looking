"""Generate synthetic artwork particles from aggregate UFO statistics."""

import argparse
import json
import random
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent

def process_data(input_dir, output_path, seed):
    rng = random.Random(seed)
    print("Loading aggregates...")
    with open(input_dir / "ufo_by_year.json", 'r') as f:
        years_data = json.load(f)
    with open(input_dir / "ufo_shapes.json", 'r') as f:
        shapes_data = json.load(f)
        
    # Create Shape Probability Distribution
    shape_pool = []
    total_shapes = 0
    for item in shapes_data:
        # item is {Shape: "Light", count: 27494}
        s = item['Shape']
        c = int(item['count'])
        total_shapes += c
        shape_pool.append((s, c))
        
    print(f"Total Shapes Count: {total_shapes}")

    # Load Size Data
    with open(input_dir / "ufo_size_state.json", 'r') as f:
        size_data = json.load(f)
    size_pool = []
    total_sizes = 0
    for item in size_data:
        s = item['size']
        c = int(item['count'])
        total_sizes += c
        size_pool.append((s, c))
    
    # Load Speed Data
    with open(input_dir / "ufo_speed_state.json", 'r') as f:
        speed_data = json.load(f)
    speed_pool = []
    total_speeds = 0
    for item in speed_data:
        s = item['speed']
        c = int(item['count'])
        total_speeds += c
        speed_pool.append((s, c))

    # Load State Data
    with open(input_dir / "ufo_by_state.json", 'r') as f:
        state_data = json.load(f)
    state_pool = []
    total_states = 0
    for item in state_data:
        s = item['state']
        c = int(item['count'])
        total_states += c
        state_pool.append((s, c))

    print(f"Total Sizes: {total_sizes}, Total Speeds: {total_speeds}, Total States: {total_states}")
    
    # Sort years
    years_data.sort(key=lambda x: x['year'])
    
    total_sightings = 0
    
    for y_item in years_data:
        count = int(y_item['count'])
        total_sightings += count
    
    print(f"Total Sightings in Year Data: {total_sightings}")
    
    scale_factor = 1.0
    if total_sightings > 60000:
        scale_factor = 60000 / total_sightings
        print(f"Scaling down by {scale_factor:.2f} to fit ~60k particles.")
        
    final_particles = []
    
    for y_item in years_data:
        year = int(y_item['year'])
        raw_count = int(y_item['count'])
        count = int(raw_count * scale_factor)
        
        # Ensure at least 1 if raw_count > 0
        if raw_count > 0 and count == 0: count = 1
        
        for _ in range(count):
            # Pick a shape
            r = rng.uniform(0, total_shapes)
            upto = 0
            selected_shape = "Unknown"
            for s, sc in shape_pool:
                if r <= upto + sc:
                    selected_shape = s
                    break
                upto += sc

            # Pick a size
            r = rng.uniform(0, total_sizes)
            upto = 0
            selected_size = "Medium"
            for s, sc in size_pool:
                if r <= upto + sc:
                    selected_size = s
                    break
                upto += sc

            # Pick a speed
            r = rng.uniform(0, total_speeds)
            upto = 0
            selected_speed = "Medium"
            for s, sc in speed_pool:
                if r <= upto + sc:
                    selected_speed = s
                    break
                upto += sc

            # Pick a state
            r = rng.uniform(0, total_states)
            upto = 0
            selected_state = "Unknown"
            for s, sc in state_pool:
                if r <= upto + sc:
                    selected_state = s
                    break
                upto += sc
            
            # Invent a date for visual texture, not a report timestamp.
            month = rng.randint(1, 12)
            # Simple day cap
            if month in [4, 6, 9, 11]: max_d = 30
            elif month == 2: max_d = 28
            else: max_d = 31
            day = rng.randint(1, max_d)
            date_str = f"{month:02d}-{day:02d}"

            # Invent a uniformly sampled time (HH:MM).
            h = rng.randint(0, 23)
            m = rng.randint(0, 59)
            time_str = f"{h:02d}:{m:02d}"

            final_particles.append({
                "y": year,
                "dt": date_str,
                "tm": time_str,
                "s": selected_shape,
                "sz": selected_size,
                "sp": selected_speed,
                "loc": selected_state
            })
            
    print(f"Generated {len(final_particles)} particles.")
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(final_particles, f)
    print("Done.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input-dir', type=Path, default=REPO_DIR / 'data' / 'aggregates',
                        help='Directory containing the five aggregate JSON inputs')
    parser.add_argument('--output', type=Path, default=REPO_DIR / 'data' / 'watchers_data.json',
                        help='Destination for synthetic particle JSON')
    parser.add_argument('--seed', type=int, default=0,
                        help='Random seed for repeatable generation (default: 0)')
    args = parser.parse_args()
    process_data(args.input_dir, args.output, args.seed)
