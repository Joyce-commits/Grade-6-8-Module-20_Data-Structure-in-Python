# Define two example sets
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

# Using the symmetric_difference() method ---
# This finds elements present in either set, but not in their intersection.
symmetric_diff_method = set_a.symmetric_difference(set_b)
print(f"Symmetric difference using method: {symmetric_diff_method}")

