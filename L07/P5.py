def P5_wer(ref, test):
    """
    Calculate Word Error Rate (WER) between reference and test strings.
    
    Args:
        ref (str): Reference word
        test (str): Test word
    
    Returns:
        tuple: (wer as float, minimum number of operations as int)
    """
    ref_len = len(ref)
    test_len = len(test)
    
    # Create DP table - dp[i][j] represents minimum operations needed
    # to transform ref[0:i] to test[0:j]
    dp = [[0 for _ in range(test_len + 1)] for _ in range(ref_len + 1)]
    
    # Initialize base cases
    # To transform empty string to test[0:j], we need j insertions
    for j in range(test_len + 1):
        dp[0][j] = j
    
    # To transform ref[0:i] to empty string, we need i deletions
    for i in range(ref_len + 1):
        dp[i][0] = i
    
    # Fill the DP table
    for i in range(1, ref_len + 1):
        for j in range(1, test_len + 1):
            if ref[i-1] == test[j-1]:
                # Characters match, no operation needed
                dp[i][j] = dp[i-1][j-1]
            else:
                # Characters don't match, choose minimum cost operation
                substitution = dp[i-1][j-1] + 1  # Replace ref[i-1] with test[j-1]
                deletion = dp[i-1][j] + 1        # Delete ref[i-1]
                insertion = dp[i][j-1] + 1       # Insert test[j-1]
                
                dp[i][j] = min(substitution, deletion, insertion)
    
    # The minimum number of operations is dp[ref_len][test_len]
    min_operations = dp[ref_len][test_len]
    
    # Calculate WER = (S + D + I) / N, where N is length of reference
    if ref_len == 0:
        wer = float('inf') if test_len > 0 else 0.0
    else:
        wer = min_operations / ref_len
    
    return (wer, min_operations)

def trace_operations(ref, test):
    """
    Helper function to trace back the actual operations (for debugging/understanding)
    """
    ref_len = len(ref)
    test_len = len(test)
    
    # Same DP table creation as above
    dp = [[0 for _ in range(test_len + 1)] for _ in range(ref_len + 1)]
    
    for j in range(test_len + 1):
        dp[0][j] = j
    for i in range(ref_len + 1):
        dp[i][0] = i
    
    for i in range(1, ref_len + 1):
        for j in range(1, test_len + 1):
            if ref[i-1] == test[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = min(dp[i-1][j-1] + 1, dp[i-1][j] + 1, dp[i][j-1] + 1)
    
    # Trace back the operations
    operations = []
    i, j = ref_len, test_len
    
    while i > 0 or j > 0:
        if i > 0 and j > 0 and ref[i-1] == test[j-1]:
            # Match
            operations.append(f"Match: {ref[i-1]}")
            i -= 1
            j -= 1
        elif i > 0 and j > 0 and dp[i][j] == dp[i-1][j-1] + 1:
            # Substitution
            operations.append(f"Substitute: {ref[i-1]} -> {test[j-1]}")
            i -= 1
            j -= 1
        elif i > 0 and dp[i][j] == dp[i-1][j] + 1:
            # Deletion
            operations.append(f"Delete: {ref[i-1]}")
            i -= 1
        elif j > 0 and dp[i][j] == dp[i][j-1] + 1:
            # Insertion
            operations.append(f"Insert: {test[j-1]}")
            j -= 1
    
    return operations[::-1]  # Reverse to get correct order

# Test the function
if __name__ == "__main__":
    # Test case 1: "grit" vs "greet"
    wer, n = P5_wer("grit", "greet")
    print(f"wer = {wer}, n = {n}")
    
    # Test case 2: "tenacity" vs "density"  
    wer2, n2 = P5_wer("tenacity", "density")
    print(f"wer = {wer2}, n = {n2}")
    
    # Show operations for understanding
    print("\nOperations for 'grit' -> 'greet':")
    ops1 = trace_operations("grit", "greet")
    for op in ops1:
        print(op)
    
    print("\nOperations for 'tenacity' -> 'density':")
    ops2 = trace_operations("tenacity", "density")
    for op in ops2:
        print(op)