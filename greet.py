from location import get_location
from time_utils import get_current_time

def greet():
    print(f"Hello, World from {get_location()} at {get_current_time()}!)")
