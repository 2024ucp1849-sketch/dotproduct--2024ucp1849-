import numpy as np


vector1 = list(map(int, input("Enter the elements of the first vector (space-separated): ").split()))
vector2 = list(map(int, input("Enter the elements of the second vector (space-separated): ").split()))

v1 = np.array(vector1)
v2 = np.array(vector2)


dot_product = np.dot(v1, v2)


print(f"The dot hhf product of the two vectors is: {dot_product}")

