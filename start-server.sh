#!/bin/bash

# ZGC AGI Website Server Startup Script
# This script starts the Hugo development server on port 8000

# Load environment variables if .env file exists
if [ -f .env ]; then
    export $(cat .env | xargs)
fi

echo "Starting ZGC AGI Website on port 8000..."
echo "Local access: http://127.0.0.1:8000/"
echo "Press Ctrl+C to stop the server"
echo ""

# Start Hugo server with default local settings
hugo server --port 8000 --bind 127.0.0.1
