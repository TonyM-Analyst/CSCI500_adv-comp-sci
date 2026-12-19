import random

def generate_dataset(
    size: int,
    min_value: int = 0,
    max_value: int = 10000,
    seed: int | None = None
) -> list[int]:
    """
    Generate a dataset of random integers.
    
    Args:
        size (int): The number of integers to generate.
        min_value (int): The minimum value for the random integers.
        max_value (int): The maximum value for the random integers.
        seed (int | None): The seed for the random number generator.
    
    Returns:
        list[int]: A list of random integers.
    
    Raises:
    ValueError: If size is negative or min_value is greater than max_value.
    """
    
    if size < 0:
        raise ValueError("Size must be a non-negative integer.")
    
    if min_value > max_value:
        raise ValueError("min_value must be less than max_value.")
    
    rng = random.Random(seed)
    
    
    numbers = [rng.randint(min_value, max_value) for _ in range(size)]
    
    return numbers
    