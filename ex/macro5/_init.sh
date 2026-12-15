#!/usr/bin/env bash

cp src/lib/add.rs src/build/opt_add$1.rs
verus src/main.rs
