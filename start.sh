#!/bin/bash

echo "Starting Late Show API..."
echo "Server running at http://localhost:5000"
echo ""
echo "Endpoints:"
echo "  GET  /episodes"
echo "  GET  /episodes/:id"
echo "  GET  /guests"
echo "  POST /appearances"
echo ""
echo "Use Ctrl+C to stop"
echo ""

python3 app.py