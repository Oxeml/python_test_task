### some sources to the problem
https://algo.monster/liteproblems/462
https://en.wikipedia.org/wiki/Geometric_median
https://medium.com/@himanshu.sharma.for.work/optimal-geometric-location-using-the-weiszfeld-algorithm-d7fd6229da7c

### Solution steps:
- sort the array
- find the median
- choose the value for calculations
- calculate the minimum moves: ```sum(abs(element_value - choosen_number) for element in list)```