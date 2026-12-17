use vstd::prelude::*;

verus! {

pub fn add(a: u64, b: u64) -> (sum: u64)
    requires
        a == 0,
    ensures
        sum == a + b,
{
    b
}

fn main() {

}

} // verus!
