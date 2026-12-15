use vstd::prelude::*;

macro_rules! make_verified_add {
    ($($name:ident : $t:ident),* $(,)?) => {
        verus! {
            $(
                pub fn $name(a: $t, b: $t) -> (r: $t)
                    requires a + b <= $t::MAX,
                    ensures r == a + b,
                {
                    a + b
                }
            )*
        }
    };
}

make_verified_add!(add_u32: u32, add_u64: u64);

verus! {
fn main() {
    let x = add_u32(2, 3);
    assert(x == 5);   // checked at verify time, not at runtime
    // println!("Hello world!!!");
}
}
