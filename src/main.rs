use vstd::prelude::*;

use crate::build::add0::add::add;

mod build;

verus! {

fn main() {
    let x = add(0, 1);
    println!("{}", x);
}

} // verus!
