import numpy as np # type: ignore

def solve(data, part):
   arr = np.array([int(v) for v in data])

   values, counts = np.unique(arr, return_counts=True)
   top_indices = np.argsort(-counts if part==1 else counts)[:3]
   top_values = values[top_indices]

   return np.prod(top_values)