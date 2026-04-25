#!/bin/bash
cd "$(dirname "$0")" || exit
docker compose down
docker compose up --build