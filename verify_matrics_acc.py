import numpy as np 
import acc_2d_matrix 
import sys 

def run_test():

    n_rows = 2000
    n_cols = 1000

    data = np.ones((n_rows, n_cols), dtype=np.float32, order="F")

    try: 
        acc_2d_matrix.solve_matrix(data, n_rows, n_cols) 
    except Exception as e: 
        print(f"Error: {e}")
        sys.exit(1)

    print(f"Output mean: {data.mean()}")

    if np.allclose(data, 11.0): 
        print("SUCCESS: Matrix updated correctly on GPU!")
    else: 
        print("FAILURE: MATRIX logic inccorrect.")

if __name__ == "__main__": 
    run_test()
