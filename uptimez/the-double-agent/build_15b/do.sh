#!/bin/bash
# do.sh name file.py : run in the server, wait
rm -f /tmp/aud/job/$1.out; cp $2 /tmp/aud/job/$1.tmp; mv /tmp/aud/job/$1.tmp /tmp/aud/job/$1.py
for i in $(seq ${3:-560}); do sleep 1; grep -q JOBDONE /tmp/aud/job/$1.out 2>/dev/null && break; done; grep -v "note:" /tmp/aud/job/$1.out | tail -${4:-60} | cut -c1-220
