#!/usr/bin/env bash

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <test-file.json>" >&2
  exit 1
fi

if [ ! -f "$1" ] || [ ! -r "$1" ]; then
  echo "Cannot read test file: $1" >&2
  exit 1
fi

: "${API_KEY:?Set and export API_KEY before running this script}"
: "${APPS_SCRIPT_URL:?Set APPS_SCRIPT_URL to your Apps Script deployment URL}"

if [[ ! "$APPS_SCRIPT_URL" =~ ^https://script\.google\.com/(a/)?macros/([[:alnum:].-]+/)?s/[[:alnum:]_-]+/exec$ ]]; then
  echo "APPS_SCRIPT_URL must be an Apps Script HTTPS deployment URL ending in /exec" >&2
  exit 1
fi

payload=$(jq -c -e -s '
  if length == 1 and (.[0] | type == "array" and length > 0)
  then {api_key: $ENV.API_KEY, data: .[0]}
  else error("Expected one non-empty JSON array")
  end' -- "$1") || exit 1

response=$(printf '%s' "$payload" | curl --fail --silent --show-error --location \
  -H "Content-Type: application/json" --data-binary @- \
  "$APPS_SCRIPT_URL") || exit 1

printf '%s\n' "$response"
if ! jq -e '.status == "success"' >/dev/null <<< "$response"; then
  echo "Apps Script did not confirm the upload" >&2
  exit 1
fi