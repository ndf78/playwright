#!/bin/bash

while true; do
  echo "⚙️ Génération du rapport Allure..."
  npx allure generate --report-dir ./reports/ --clean --single-file ./outputs/allureResults/
  sleep 5
done