use vstd::prelude::*;

mod build {
    pub mod opt_add1;
}

verus! {

fn main() {
    let x = build::opt_add1::add(0, 1);
}

} // verus!
