use vstd::prelude::*;

use crate::build::add0::add::add; // BUILD_RUST_PASS add->0

mod build;

verus! {

fn main() {
    let x = add(0, 1);
    println!("{}", x);
}

} // verus!
