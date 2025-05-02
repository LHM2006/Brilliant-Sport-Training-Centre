#!/bin/bash
export TZ="Asia/Kuala_Lumpur"  # Set the timezone to Malaysia Time (GMT+8)

git add .
git commit -m "Auto backup: $(date)"
git push origin main
echo "Backup performed at $(date)" >> /workspaces/Brilliant-Sport-Training-Centre/backup.log
