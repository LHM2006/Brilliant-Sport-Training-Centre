#!/bin/bash
git add .
git commit -m "Auto backup: $(date)"
git push origin main
