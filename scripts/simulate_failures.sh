#!/bin/bash

echo "Simulating failures..."

while true
do
  curl -s http://localhost:3000/order
  sleep 0.1
done