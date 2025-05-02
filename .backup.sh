#!/bin/bash
export TZ="Asia/Kuala_Lumpur"  # Set the timezone to Malaysia Time (GMT+8)

# Define the backup function
backup() {
  git add .
  git commit -m "Auto backup: $(date)"
  git push origin main
  echo "Backup performed at $(date)" >> /workspaces/Brilliant-Sport-Training-Centre/backup.log
}

# Set the trap to ensure backup runs on exit (when script exits or terminal is closed)
trap 'backup; exit' EXIT

# Run the backup function immediately
backup

# This ensures the script exits after running the backup
exit


