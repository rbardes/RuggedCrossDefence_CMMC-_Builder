#!/bin/bash
# Rugged Cross Defense LLC — CMMC Agent Suite
# Usage: ./scripts/orchestrate.sh <agent> "<prompt>"
# Example: ./scripts/orchestrate.sh scope "Analyze FMS Secure Solutions scope"

echo ""
echo "=============================================="
echo "  Rugged Cross Defense LLC - CMMC Agent Suite"
echo "=============================================="
echo ""

AGENT=$1
PROMPT=$2

case "$AGENT" in
  "scope")    echo "Activating: CMMC Scoping Advisor"    ;;
  "policy")   echo "Activating: Policy Writer"           ;;
  "evidence") echo "Activating: Evidence Reviewer"       ;;
  "gcchigh")  echo "Activating: GCC High Analyst"        ;;
  "proposal") echo "Activating: Proposal Generator"      ;;
  "challenge") echo "Activating: Assessor Simulator"     ;;
  *)
    echo "Available agents: scope | policy | evidence | gcchigh | proposal | challenge"
    echo "Usage: ./scripts/orchestrate.sh <agent> \"<prompt>\""
    exit 1
    ;;
esac

echo ""
echo "Open Claude Code in this repository and run:"
echo "  /$AGENT $PROMPT"
echo ""
