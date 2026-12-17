This is a setup for a baseline search for optimizer that uses verus to run provable optimizations.

___

The flow is as follows,

1. Define verus proved functions in the passes folder

2. Define the ranking of the verus proof in `order.txt`

3. Run `python3 compile.py` from the src folder

4. There is an automated script to check the best pass (top of the order function) to the worst pass until verus is able to prove the pass works

___

TODO:

I want to add multilevel search (a pass that generates another diff path).

Need to prevent loops.

I want to be able to prove something at one level and keep that proof while traversing down to lower levels so the traversal makes sense
(For this setup it would make more sense to capture metadata in structs).
