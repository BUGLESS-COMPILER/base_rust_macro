use vstd::prelude::*;

use crate::build::add0::add::add as add0; // BUILD_RUST_PASS add->0
use crate::build::add1::add::add as add1; // BUILD_RUST_PASS add->1
use crate::build::add2::add::add as add2; // BUILD_RUST_PASS add->2

mod build;

verus! {

fn main() {
    let x = add0(1, 3);
    let y = add1(2, 0);
    let z = add2(0, 10);
}

} // verus!
