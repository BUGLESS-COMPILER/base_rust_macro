#!/usr/bin/env bash

# Set what we are searching for the most generic so it works
./_init.sh 1
./_init.sh 2
./_init.sh 3

# Do a search from the fastest to the best optimization
./_search.sh 1
./_search.sh 2
./_search.sh 3
