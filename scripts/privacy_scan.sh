#!/usr/bin/env bash
# Run before every push. Fails if any private term appears anywhere in the repo.
# The terms live in .privacy-terms (one per line, git-ignored), so the list of
# names to hide is itself never published.
set -euo pipefail
cd "$(dirname "$0")/.."
TERMS=.privacy-terms
# contact details that are meant to be public
ALLOW='arifur\.swe@gmail\.com|@example\.com|users\.noreply\.github\.com'
[[ -f $TERMS ]] || { echo "Create $TERMS first (see .privacy-terms.example)"; exit 2; }

found=0
while IFS= read -r term; do
  [[ -z $term || $term == \#* ]] && continue
  if grep -rniF --exclude-dir=.git --exclude-dir=.venv --exclude="$TERMS" -- "$term" . >/dev/null; then
    echo "FOUND private term (line $(grep -n -xF -- "$term" "$TERMS" | cut -d: -f1) of $TERMS) in:"
    grep -rliF --exclude-dir=.git --exclude-dir=.venv --exclude="$TERMS" -- "$term" . | sed 's/^/   /'
    found=1
  fi
done < "$TERMS"

# things that look like real contact data or secrets
if grep -rnEI --exclude-dir=.git --exclude-dir=.venv --exclude="$TERMS" \
     '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(com|net|org|io|bd)|docs\.google\.com|AKIA[0-9A-Z]{16}|sk_live_' . \
     | grep -vE "$ALLOW|\[A-Za-z0-9" ; then
  echo "FOUND an email, document link or key above"; found=1
fi

[[ $found == 0 ]] && echo "Privacy scan clean." || { echo "Fix the lines above before pushing."; exit 1; }
