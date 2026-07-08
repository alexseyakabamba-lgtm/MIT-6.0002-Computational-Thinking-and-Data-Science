###########################
# 6.0002 Problem Set 1a: Space Cows
# Name:
# Collaborators:
# Time:

import json
from ps1_partition import get_partitions
import time
import copy
# ================================
# Part A: Transporting Space Cows
# ================================

# Problem 1


def load_cows(filename):
    """
    Read the contents of the given file.  Assumes the file contents contain
    data in the form of comma-separated cow name, weight pairs, and return a
    dictionary containing cow names as keys and corresponding weights as values.

    Parameters:
    filename - the name of the data file as a string

    Returns:
    a dictionary of cow name (string), weight (int) pairs
    """
    # TODO: Your code here
    with open(filename) as infile:
        cow_dict = {}
        for line in infile:
            L = line.strip().split(",")
            cow_dict[L[0]] = int(L[1])
    return cow_dict


# Problem 2


def greedy_cow_transport(cows, limit=10):
    """
    Uses a greedy heuristic to determine an allocation of cows that attempts to
    minimize the number of spaceship trips needed to transport all the cows. The
    returned allocation of cows may or may not be optimal.
    The greedy heuristic should follow the following method:

    1. As long as the current trip can fit another cow, add the largest cow that will fit
        to the trip
    2. Once the trip is full, begin a new trip to transport the remaining cows

    Does not mutate the given dictionary of cows.

    Parameters:
    cows - a dictionary of name (string), weight (int) pairs
    limit - weight limit of the spaceship (an int)

    Returns:
    A list of lists, with each inner list containing the names of cows
    transported on a particular trip and the overall list containing all the
    trips
    """
    # Sort cow names by descending weight (heaviest first)
    sorted_cows_names = sorted(cows, key=lambda x: cows[x], reverse=True)

    # This will hold all trips (each trip is a list of cow names)
    all_trips_list = []

    # Keep making trips until all cows are transported
    while sorted_cows_names:
        total_weight = 0          # reset weight for the new trip
        trip = []        # cows assigned to this trip

        # Iterate over a copy of the current list of remaining cows
        for cow_name in sorted_cows_names[:]:
            # Check if adding this cow keeps the trip within the weight limit
            if total_weight + cows[cow_name] <= limit:
                trip.append(cow_name)       # put cow on this trip
                # remove from remaining cows
                sorted_cows_names.remove(cow_name)
                total_weight += cows[cow_name]       # update trip weight

        # After filling this trip, add it to the list of trips
        all_trips_list.append(trip)

    # Return the full allocation of trips
    return all_trips_list

# Problem 3


def brute_force_cow_transport(cows, limit=10):
    """
    Finds the allocation of cows that minimizes the number of spaceship trips
    via brute force.  The brute force algorithm should follow the following method:

    1. Enumerate all possible ways that the cows can be divided into separate trips 
        Use the given get_partitions function in ps1_partition.py to help you!
    2. Select the allocation that minimizes the number of trips without making any trip
        that does not obey the weight limitation

    Does not mutate the given dictionary of cows.

    Parameters:
    cows - a dictionary of name (string), weight (int) pairs
    limit - weight limit of the spaceship (an int)

    Returns:
    A list of lists, with each inner list containing the names of cows
    transported on a particular trip and the overall list containing all the
    trips
    """
    # TODO: Your code here

    all_trips_list = []
    # Quick check: if all cows together fit in one trip, return them directly
    if sum(cows.values()) <= limit:
        for cow in cows:
            all_trips_list.append(cow)
        return [all_trips_list]
    else:
        # Step 1: Extract cow names into a list
        cows_names = list(cows.keys())

        # Step 2: Generate all possible partitions of cow names
        partitions_lst = list(get_partitions(cows_names))

        # Track the best (fewest trips) valid partition
        best_partition = None

        # Step 3: Check each partition
        for partition in partitions_lst:
            flag = True  # assume partition is valid until proven otherwise

            # Step 4: Check each trip in this partition
            for trip in partition:
                cows_weight_lst = []
                # Collect weights of cows in this trip
                for cow in trip:
                    cows_weight_lst.append(cows[cow])

                # If this trip exceeds the limit, partition is invalid
                if sum(cows_weight_lst) > limit:
                    flag = False
                    break  # stop checking further trips in this partition

            # Step 5: If partition is valid, compare with best so far
            if flag:
                if best_partition is None or len(partition) < len(best_partition):
                    best_partition = partition

    # Step 6: Return the best valid partition found
    return best_partition

# Problem 4


def compare_cow_transport_algorithms():
    """
    Using the data from ps1_cow_data.txt and the specified weight limit, run your
    greedy_cow_transport and brute_force_cow_transport functions here. Use the
    default weight limits of 10 for both greedy_cow_transport and
    brute_force_cow_transport.

    Print out the number of trips returned by each method, and how long each
    method takes to run in seconds.

    Returns:
    Does not return anything.
    """
    # TODO: Your code here
    cows = load_cows("ps1_cow_data.txt")
    start = time.time()
    print(
        f"\nThe greeddy algorithm returned: {len(greedy_cow_transport(cows, 10))} trips")
    end = time.time()
    print(f"\nThe greedy algorithm took {end-start} seconds to execute")

    start = time.time()
    print(
        f"\nThe brute force algorithm returned : {len(brute_force_cow_transport(cows, 10))} trips")
    end = time.time()
    print(f"\nThe brute force algorithm took {end-start} seconds to execute\n")


compare_cow_transport_algorithms()
