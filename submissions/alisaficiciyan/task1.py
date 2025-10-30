# submissions/*/task1.py

"""
Copy this file to: submissions/<your-github-username>/task1.py
Then implement the functions. Do NOT import new modules, or change function names and signatures.
"""

def mean(values):
    """Return the arithmetic mean of a non-empty list of numbers."""
    # TODO 1: Replace the placeholder below with your code.
    # HINT: Use sum() and len().

    list_size = len(values)
    total_sum = sum(values)
    return (total_sum/list_size)

    #### End of TO-DO 1 ####

def moving_average(values, window):
    """
    Return a simple moving average list for the given window size.
    Example:
      values=[1,2,3,4], window=2 -> [1.5, 2.5, 3.5]
    """
    # TODO 2: Write your implementation here.
    # Remember: window must be positive and <= len(values).

    if window > 0 and window <= len(values):
        window_avg = []
        for num in range(len(values) - window + 1):
            temp_window = values[num : window + num]
            window_avg.append(mean(temp_window))
        return window_avg
    else:
        raise ValueError("window must be positive and <= len(values)")
    
    #### End of TO-DO 2 ####

def top_k(values, k):
    """
    Return the largest k values in descending order.
    Stable for ties relative to original order among equals.
    """
    # TODO 3: Write your implementation here.
    # TIP: Use sorted(..., reverse=True)

    sorted_vals = sorted(values, reverse=True)
    largest_k = [] + (sorted_vals[0 : k])
    return largest_k

    #### End of TO-DO 3 ####
