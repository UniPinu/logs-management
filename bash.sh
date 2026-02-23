#!/usr/bin/env bash
set -euo pipefail #god script -e script terminater efter fail, STRICT MODE TOGGLE

mkdir -p SUCCESSFUL BAD #vi laver 2 folders, -p ensurer at den ikke fejler hvis folderen eksisterer allerede

for f in logs/*.txt; do #GLOB for loop, ligesom ls *.txt
 
  [[ -e "$f" ]] || continue  #siden * globben prøver alle mulige strings, er det ikke altid den matcher et filnavn og derfor skal den fortsætte selvom den ikke eksisterer.
 
  if grep -q "successful" "$f"; then 
    mv -- "$f" SUCCESSFUL/
  else
    mv -- "$f" BAD/
  fi
done