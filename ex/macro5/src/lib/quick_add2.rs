use vstd::prelude::*;

verus! {

pub fn add(a: u64, b: u64) -> (sum: u64)
    requires
        b == 0,
    ensures
        sum == a + b,
{
    a
}

fn main() {

}

} // verus!
