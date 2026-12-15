use vstd::prelude::*;

mod build {
    pub mod opt_add;
}

use build::opt_add::add;

verus! {

fn main() {
    let x = add(1, 1);
}

} // verus!
