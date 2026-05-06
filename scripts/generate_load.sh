#!/bin/bash

echo "Generating load..."

while true
do
  curl -s http://localhost:3000/order > /dev/null
  sleep 0.2
done