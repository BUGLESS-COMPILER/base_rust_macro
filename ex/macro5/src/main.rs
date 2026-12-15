use vstd::prelude::*;

mod build {
    pub mod opt_add1;
    pub mod opt_add2;
    pub mod opt_add3;
}

verus! {

fn main() {
    let x = build::opt_add1::add(0, 1);
    let x = build::opt_add2::add(1, 1);
    let x = build::opt_add3::add(3, 0);
}

} // verus!
