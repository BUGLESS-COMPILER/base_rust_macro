import subprocess

# Check to make sure we are in the directory we expect
# TODO: Make this better somehow
quick_check = subprocess.run(["ls"], text=True, check=True, capture_output=True).stdout
assert "compile.py" in quick_check, f'The check to make sure we are in the same directory as this file failed {quick_check}'

PASSES_DIR = "passes/"
BUILD_DIR = "build/"
ADD_PASS_FOLDER = "add"
PASSES_FOLDER = {ADD_PASS_FOLDER}

# Function to copy over pass
def copy_file(src: str, dst: str):
    subprocess.run(["cp", "-r", src, dst], text=True, check=True, capture_output=True)

# Each pass needs to be unique
#   This is a tracker to amke sure they are unique
PASS_DEDUPER: dict[str, set[int]] = dict()

# Generate a pass
def build_pass(pass_name: str, version: int):
    src = PASSES_DIR+pass_name
    dst = f'{BUILD_DIR}{pass_name}{version}'
    copy_file(src, dst)

if __name__ == '__main__':
    build_pass(ADD_PASS_FOLDER, 0)
