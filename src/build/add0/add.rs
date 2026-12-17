use vstd::prelude::*;

verus! {

pub fn add(a: u64, b: u64) -> (sum: u64)
    requires
        a + b <= u64::MAX,
    ensures
        sum == a + b,
{
    a + b
}

fn main() {

}

} // verus!
