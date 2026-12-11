#!/bin/bash

cd "$(dirname "$0")" || exit 1

echo "Starting UrbanMove Taxi Services..."

py -3.13 app.py