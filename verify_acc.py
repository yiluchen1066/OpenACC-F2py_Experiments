import numpy as np
import acc_test
import sys

def run_test():
    print("--- Starting OpenACC Test ---")
    N = 1000000 
    
    # 1. Setup Data (float32)
    data = np.ones(N, dtype=np.float32) * 2.0
    
    # 2. Setup Integer (int32) - CRITICAL for f2py stability
    n_int32 = np.int32(N)
    
    print(f"Calling Fortran with N={N}...")
    
    # 3. Call the OpenACC wrapper
    try:
        acc_test.run_openacc(data, n_int32)
    except Exception as e:
        print(f"Error calling wrapper: {e}")
        sys.exit(1)

    # 4. Verification
    print(f"First 5 elements: {data[:5]}")
    
    if np.allclose(data, 4.0):
        print("SUCCESS: OpenACC squared the array!")
    else:
        print("FAILURE: Data was not modified.")

if __name__ == "__main__":
    run_test()