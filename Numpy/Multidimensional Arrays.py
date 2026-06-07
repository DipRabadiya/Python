import numpy as np

''' 2D array = np.array([['A','B','C'],
                  ['D','E','F'],
                  ['G','H','I']]) '''

array = np.array([[['A','B','C'], ['D','E','F'], ['G','H','I']],
                  [['J','K','L'], ['M','N','O'], ['P','Q','R']],
                  [['S','T','U'], ['V','W','X'], ['Y','Z','Ä']]])

print(array[0][0][0]) # chain indexing
print(array[0,0,1]) #multidimensional indexing
print(array.ndim)
print(array.shape)

word = array[0,0,0] + array[2,0,0] + array[2,0,0]
print(word)