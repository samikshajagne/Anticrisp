import os
import sys
import importlib.util

# 1. Setup paths
current_dir = os.path.dirname(os.path.abspath(__file__))
inner_dir = os.path.join(current_dir, "anticrisp")
inner_main_path = os.path.join(inner_dir, "main.py")

if not os.path.exists(inner_main_path):
    print(f"Error: Could not find inner main.py at '{inner_main_path}'")
    sys.exit(1)

# 2. Change working directory to inner directory
# Crucial for relative imports and file access within the app
os.chdir(inner_dir)

# 3. Add inner directory to sys.path
if inner_dir not in sys.path:
    # Use insert(1) instead of 0 to avoid current directory confusion, 
    # though with importlib it matters less.
    sys.path.insert(0, inner_dir)

# 4. Import the module using importlib to avoid name collision with self
# We name the module 'anticrisp_app' instead of 'main' to avoid circular import
spec = importlib.util.spec_from_file_location("anticrisp_app", inner_main_path)
module = importlib.util.module_from_spec(spec)
sys.modules["anticrisp_app"] = module
spec.loader.exec_module(module)

# 5. Expose the app object
app = module.app
