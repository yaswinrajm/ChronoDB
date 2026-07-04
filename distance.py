import numpy as np
def cosine_similarity(vector_a, vector_b):

    '''we find the cosine similarity by finding the dot product of two vector and
                                                divide it by magnitude of each vector'''
    dot_product = np.dot(vector_a, vector_b)
    norm_vector_a= np.linalg.norm(vector_a)
    norm_vector_b = np.linalg.norm(vector_b)
    if norm_vector_a == 0 or norm_vector_b== 0:
        return 0
    else:
        return dot_product/norm_vector_a*norm_vector_b

