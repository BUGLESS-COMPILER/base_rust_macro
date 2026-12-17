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
    subprocess.run(["cp", src, dst], text=True, check=True, capture_output=True)

# Function to make file
def make_file(dst: str, contents: str):
    with open(dst, 'w') as file:
        file.write(contents)

# List the files
def ls(src: str) -> list[str]:
    assert len(src) > 0, f'cannot ls empty directoy'
    files = subprocess.run(["ls", src], text=True, check=True, capture_output=True).stdout
    return files.split()

# Each pass needs to be unique
#   This is a tracker to amke sure they are unique
PASS_DEDUPER: dict[str, set[int]] = dict()

def _get_directory_pass(pass_name: str) -> str:
    return f'{PASSES_DIR}{pass_name}/'

def _get_directory_build(pass_name: str, version: int) -> str:
    return f'{BUILD_DIR}{pass_name}{version}'

ORDER_FILE_NAME = "order.txt"
def _get_ordered_passes(pass_name: str) -> list[str]:
    with open(f'{_get_directory_pass(pass_name)}{ORDER_FILE_NAME}') as order_of_passes:
        return [value for value in order_of_passes.read().split('\n') if len(value) > 0]

# Generate a pass
def build_pass(pass_name: str, version: int, order_count: int):
    src = f'{_get_directory_pass(pass_name)}{_get_ordered_passes(pass_name)[order_count]}'
    dst = f'{BUILD_DIR}{pass_name}{version}/{pass_name}.rs'
    copy_file(src, dst)

BUILD_RUST_PASS = "BUILD_RUST_PASS"

# Metadata for the build that needs to occur
class BuildPass:
    def __init__(self, pass_name: str, version: int) -> None:
        self.pass_name = pass_name
        self.version = version

    def __str__(self) -> str:
        return f'{self.pass_name}->{self.version}'

    def get_len_order_count(self) -> int:
        return len(_get_ordered_passes(self.pass_name))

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

def _drop_file_extension(file_name: str) -> str:
    assert '.' in file_name
    output = file_name[:file_name.index('.')]
    assert '.' not in output
    return output

# Generate the mod file for everything to import
def build_mod(dst: str, build_passes: list[BuildPass], version: int):

    # Get the passes so we know what to import
    option_functions: list[str] = []
    for build_pass in build_passes:
        option_functions.extend(ls(_get_directory_build(build_pass.pass_name, version)))

        option_functions = [_drop_file_extension(value) for value in option_functions]

    # String to format the rust mod file
    output = """
    pub mod add0 {

    """
    for option_function in option_functions:
        output += f'pub mod {option_function};\n'
    output += '\n}'

    make_file(dst, output)

# Run the verus command to check if compilation works
def can_compile(rust_file_with_extension: str) -> bool:
    try:
        subprocess.run(["verus", rust_file_with_extension], check=True)
        return True
    except:
        return False

# This is the loop to run optimizations
def optimize(file_name: str):

    # Grab the passes that are signaled in the file
    # TODO: Add in display for the retrieved display
    passes = scan_file(file_name)

    # Initialize everything so it should compile
    for passy in passes:
        build_pass(passy.pass_name, passy.version, passy.get_len_order_count()-1)

    # Make sure it compiles in the loosest case
    assert can_compile(file_name), f'Should be able co compile when loosest'

    # TODO: Add this to be a recursive structure instead
    for passy in passes:

        for order_count in range(passy.get_len_order_count()):

            build_pass(passy.pass_name, passy.version, order_count)

            # If we can compile then quit searching
            if can_compile(file_name):
                break

        # NOTE: Add this back in if we decide to refactor
        # build_mod(f'{BUILD_DIR}mod.rs', passes, order_count)

    print(f'{can_compile("main.rs")}')

if __name__ == '__main__':
    optimize("main.rs")

