#!/usr/bin/env bash
# Download the raw Census Bureau files used by the rebuild (no API key needed).
set -euo pipefail
OUT=${1:-raw}; mkdir -p "$OUT"; cd "$OUT"
B=https://www2.census.gov/programs-surveys
# Small Area Income and Poverty Estimates (poverty rate, median household income)
curl -sfo saipe2024.txt $B/saipe/datasets/2025/2025-state-and-county/est25all.txt   # 2025 estimates (scripts call it saipe2024.txt)
curl -sfo saipe2016.txt $B/saipe/datasets/2016/2016-state-and-county/est16all.txt
# American Community Survey 2020-2024 5-year, table-based summary file
for t in b01003 b17001 b19013 b20002 b25064 b25077; do
  curl -sfo $t.dat $B/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-$t.dat
done
# Rent history (B25064) for earlier 5-year releases
cp b25064.dat r2024.dat
for y in 2021 2022 2023; do curl -sfo r$y.dat $B/acs/summary_file/$y/table-based-SF/data/5YRData/acsdt5y$y-b25064.dat; done
for y in 2019 2020; do curl -sfo r$y.dat $B/acs/summary_file/$y/prototype/5YRData/acsdt5y$y-b25064.dat; done
# 2012-2016 release is sequence-based: B25064 is sequence 106, column 59, one zip per state
# (see rent.py for how it is read).
# Map shapes: 2024 cartographic boundary files, 1:20m
curl -sfo cb_county.zip https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_20m.zip
curl -sfo cb_state.zip https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_state_20m.zip
