#!/bin/sh
# J5567 identity guard (12 Dec 2026; J5569 fail-closed): the canonical pre-push hook body for every studio checkout.
# Refuses pushed commits whose author or committer email is on a personal mail domain, and refuses the push when an
# outgoing object, the outgoing range or its fallback cannot be read. Prints hashes only, never an address.
# Install: copy to <git-dir>/hooks/pre-push (an existing hook is kept as pre-push.before-j5567 and chained).
J5567_STDIN=$(cat) || exit 1
J5567_ZERO=0000000000000000000000000000000000000000
j5567_bad=0
while read -r j5567_lref j5567_l j5567_rref j5567_r j5567_extra; do
  [ -z "$j5567_lref$j5567_l" ] && continue
  if [ -z "$j5567_r" ] || [ -n "$j5567_extra" ]; then
    printf >&2 "\nJ5567 identity guard: refusing to push: a pre-push line could not be read (fail closed).\n\n"
    j5567_bad=1; continue
  fi
  [ "$j5567_l" = "$J5567_ZERO" ] && continue
  if ! git cat-file -e "$j5567_l^{commit}" 2>/dev/null; then
    printf >&2 "\nJ5567 identity guard: refusing to push: an outgoing commit could not be read (fail closed).\n\n"
    j5567_bad=1; continue
  fi
  if [ "$j5567_r" != "$J5567_ZERO" ] && git cat-file -e "$j5567_r^{commit}" 2>/dev/null; then
    j5567_rows=$(git log --format='%H %ae %ce' "$j5567_r..$j5567_l" 2>/dev/null)
  else
    j5567_rows=$(git log --format='%H %ae %ce' "$j5567_l" --not --remotes 2>/dev/null)
  fi
  if [ $? -ne 0 ]; then
    printf >&2 "\nJ5567 identity guard: refusing to push: the outgoing commits could not be read (fail closed).\n\n"
    j5567_bad=1; continue
  fi
  j5567_hit=$(printf '%s\n' "$j5567_rows" | grep -Ei '@(gmail|googlemail|icloud|me|mac|outlook|hotmail|live|yahoo)\.[a-z.]+( |$)' | cut -c1-12 | head -1)
  if [ -n "$j5567_hit" ]; then
    printf >&2 "\nJ5567 identity guard: refusing to push: commit %s has a personal email as author or committer. Set user.email to the role identity and rebuild it.\n\n" "$j5567_hit"
    j5567_bad=1
  fi
done <<J5567_INPUT
$J5567_STDIN
J5567_INPUT
[ $j5567_bad -eq 0 ] || exit 1
if [ -x "$(dirname "$0")/pre-push.before-j5567" ]; then printf "%s\n" "$J5567_STDIN" | "$(dirname "$0")/pre-push.before-j5567" "$@"; exit $?; fi
exit 0
