#!/bin/bash
# Returns when N more pages have been saved, or as soon as a site refuses or a page errors.
cd "$(dirname "$0")/price_cache"; s=$(wc -l < log.csv); n=${1:-15}
while :; do c=$(wc -l < log.csv); new=$(tail -n +$((s+1)) log.csv); [ $((c-s)) -ge "$n" ] && break; echo "$new" | grep -qE "REFUSED|,error," && break; [ -f lock ] || break; sleep 5; done
echo "$new" | cut -d, -f1,3-7
