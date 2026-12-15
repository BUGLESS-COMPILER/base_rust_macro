#!/usr/bin/env bash

cp src/lib/quick_add.rs src/build/opt_add$1.rs
verus src/main.rs && exit 0

cp src/lib/quick_add2.rs src/build/opt_add$1.rs
verus src/main.rs && exit 0

cp src/lib/add.rs src/build/opt_add$1.rs
verus src/main.rs && exit 0
