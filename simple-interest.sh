#!/usr/bin/env bash
# Simple interest calculator: SI = (P * R * T) / 100

export LC_ALL=C  # consistent decimal point

read -rp "Principal: " principal
read -rp "Rate of interest (% per year): " rate
read -rp "Time period (years): " time

num='^[0-9]+([.][0-9]+)?$'
for v in "$principal" "$rate" "$time"; do
  if ! [[ $v =~ $num ]]; then
    echo "Error: please enter non-negative numbers only." >&2
    exit 1
  fi
done

interest=$(awk -v p="$principal" -v r="$rate" -v t="$time" 'BEGIN { printf "%.2f", p * r * t / 100 }')
total=$(awk -v p="$principal" -v i="$interest" 'BEGIN { printf "%.2f", p + i }')

echo "Simple interest: $interest"
echo "Total amount:    $total"
