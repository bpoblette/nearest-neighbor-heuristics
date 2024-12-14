Read me:

Make sure you have pytest install in your environment. 
pip install pytest

The evaluation.py contains the evaluation between both algorithms. Running that file will prompt you how big you want the graphs to get. 
**I recommend you input 10, because perfomance begins to tank with anything higher.**
After the file is done compiling, you will be shown two graphs:
1. one that shows the calculated distance by each algorithm
2. one that shows the time it took for each algorithm to compute the distance

For testing:
You can run all the tests by typing **pytest** in the console
Alternatively:
You can run just the nearest neighbor tests with:
* pytest tests/nearest_neighbor_test.py
<div>
  To run the brute force (permutations) algorithm tests:
  * pytest tests/brute_force_test.py
</div>
My computer also maxes out with a graph size of 10 for brute force. Thus to test how much higher an input size I could use I created
**nearest_neighbor_analysis**
which does something similar to evaluations.py except only for nna. This was to see how time would change as N increased. Graph should look like
a F(n) = n^2 which makes sense as O(n) of nearest neighbor is n^2.
