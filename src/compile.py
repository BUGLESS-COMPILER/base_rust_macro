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
    src = f'{PASSES_DIR}{pass_name}/.'
    dst = f'{BUILD_DIR}{pass_name}{version}/'
    copy_file(src, dst)

BUILD_RUST_PASS = "BUILD_RUST_PASS"

# Metadata for the build that needs to occur
class BuildPass:
    def __init__(self, pass_name: str, version: int) -> None:
        self.pass_name = pass_name
        self.version = version

    def __str__(self) -> str:
        return f'{self.pass_name}->{self.version}'

def canBuildPass(data: str) -> bool:
    return BUILD_RUST_PASS in data

def buildBuildPass(data: str) -> BuildPass:
    assert canBuildPass(data), f'Needs to have this string in line'

    # Remove everything before BUILD_RUST_PASS
    data = data[(data.index(BUILD_RUST_PASS) + len(BUILD_RUST_PASS)):]

    # Drop whitespace
    data = data.replace(" ", "")

    arguements = data.split("->")
    assert len(arguements) == 2, f'{arguements=} needs len 2'
    pass_name, version = arguements

    return BuildPass(pass_name, int(version))

# Scan rust files to know what to build
#   Returns a list of the builds
def scan_file(file_path: str):
    output: list[BuildPass] = []

    with open(file_path) as data:
        for line in data.read().split('\n'):
            if canBuildPass(line):
                output.append(buildBuildPass(line))

    return output

if __name__ == '__main__':
    passes = scan_file("main.rs")

    for passy in passes:
        build_pass(passy.pass_name, passy.version)
