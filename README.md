This is a setup for a baseline search for optimizer that uses verus to run provable optimizations.

___

The flow is as follows,

1. Define verus proved functions in the passes folder

2. Define the ranking of the verus proof in `order.txt`

3. Run `python3 compile.py` from the src folder

4. There is an automated script to check the best pass (top of the order function) to the worst pass until verus is able to prove the pass works
