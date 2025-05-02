#!/bin/bash
export TZ="Asia/Kuala_Lumpur"  # Set the timezone to Malaysia Time (GMT+8)

# Define the backup function
backup() {
  git add .
  git commit -m "Auto backup: $(date)"
  git push origin main
  echo "Backup performed at $(date)" >> /workspaces/Brilliant-Sport-Training-Centre/backup.log
}

# Run the backup function when the script is executed
backup

# Set trap to run backup when the terminal session is closed (exit)
trap backup EXIT

