#![feature(prelude_import)]



// checked at verify time, not at runtime
// println!("Hello world!!!");
#![allow(internal_features)]
#![allow(unused_features)]
#![feature(stmt_expr_attributes)]
#![feature(deref_patterns)]
#![feature(negative_impls)]
#![feature(rustc_attrs)]
#![feature(unboxed_closures)]
#![feature(register_tool)]
#![feature(tuple_trait)]
#![feature(custom_inner_attributes)]
#![feature(try_trait_v2)]
#![register_tool(verus)]
#![register_tool(verifier)]
#![register_tool(verusfmt)]
extern crate std;
#[prelude_import]
use std::prelude::rust_2021::*;
use vstd::prelude::*;
macro_rules! make_verified_add {
    ($($name:ident : $t:ident),* $(,)?) =>
    {
        verus!
        {
            $(pub fn $name(a: $t, b: $t) -> (r: $t) requires a + b <= $t::MAX,
            ensures r == a + b, { a + b })*
        }
    };
}
#[verus::internal(verus_macro)]
pub fn add_u32(a: u32, b: u32) -> u32 {
    ::vstd::prelude::requires([((a).spec_add(b)).spec_le(u32::MAX)]);
    ::vstd::prelude::ensures(|r|
            [::vstd::prelude::constrain_type(r, add_u32(a, b)),
                    ::vstd::prelude::spec_eq(r, (a).spec_add(b))]);
    a + b
}
#[verus::internal(verus_macro)]
pub fn add_u64(a: u64, b: u64) -> u64 {
    ::vstd::prelude::requires([((a).spec_add(b)).spec_le(u64::MAX)]);
    ::vstd::prelude::ensures(|r|
            [::vstd::prelude::constrain_type(r, add_u64(a, b)),
                    ::vstd::prelude::spec_eq(r, (a).spec_add(b))]);
    a + b
}
#[verus::internal(verus_macro)]
fn main() {
    let x = add_u32(2, 3);

    #[verifier::proof_block]
    {
        {
            ::vstd::prelude::assert_(::vstd::prelude::spec_eq(x,
                    ::vstd::prelude::spec_literal_nat("5")))
        };
    };
}
#![feature(prelude_import)]



// checked at verify time, not at runtime
// println!("Hello world!!!");
#![allow(internal_features)]
#![allow(unused_features)]
#![feature(stmt_expr_attributes)]
#![feature(deref_patterns)]
#![feature(negative_impls)]
#![feature(rustc_attrs)]
#![feature(unboxed_closures)]
#![feature(register_tool)]
#![feature(tuple_trait)]
#![feature(custom_inner_attributes)]
#![feature(try_trait_v2)]
#![register_tool(verus)]
#![register_tool(verifier)]
#![register_tool(verusfmt)]
extern crate std;
#[prelude_import]
use std::prelude::rust_2021::*;
use vstd::prelude::*;
macro_rules! make_verified_add {
    ($($name:ident : $t:ident),* $(,)?) =>
    {
        verus!
        {
            $(pub fn $name(a: $t, b: $t) -> (r: $t) requires a + b <= $t::MAX,
            ensures r == a + b, { a + b })*
        }
    };
}
pub fn add_u32(a: u32, b: u32) -> u32 { a + b }
pub fn add_u64(a: u64, b: u64) -> u64 { a + b }
fn main() { let x = add_u32(2, 3); {}; }
