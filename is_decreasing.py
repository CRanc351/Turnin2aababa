# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 11-03-2025
# Description: A checker using recursion to see if a list of data is decreasing progressively.
def is_decreasing(data, index=0):
    """
    We use Recursion to check if a list of some given data is decreasing.

    Args:
        data (list): A list of numbers
        index (int): The index to check

    Returns:
        bool: True if the items are decreasing, False if not.
    """
    # This is our base case, which we put at the second to last element since this is the last comparison we can make.
    # If the check for the second to last element against the last element has succeeded (meaning the recursion
    # is true), we stop and return True. The list is strictly decreasing up to this point, since it has to pass the
    # comparison checks technically to pass the base check.
    if index >= len(data) - 1:
        return True

    # We also need some way to check if the recursion or decreasing steps are valid.
    # Strictly decreasing means data[index] mustbb be greater than data[index + 1]. Or.. The prior values in the list
    # need to be greater than that of the succeeding values i.e the definition of decreasing. If this condition is met
    # it keeps going down the list, until this condition is false or the base case is reached.
    if data[index] > data[index + 1]:
        # If the current pair is in decreasing order, keep going further down the list.
        return is_decreasing(data, index + 1)
    else:
        # If the current pair is not decreasing, return false and that the list has failed our condition check.
        return False