#!/bin/bash

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
BLUE='\033[0;34m'
RESET='\033[0m'

# Display a message in blue color
echo -e "${BLUE}Running main application...${RESET}"

# Run the Python application
python app.py

# Check if Python run was successful
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Application ran successfully!${RESET}"
else
    echo -e "${RED}❌ Application failed to run.${RESET}"
fi
