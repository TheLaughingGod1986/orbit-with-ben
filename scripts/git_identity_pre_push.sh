#!/bin/sh
# J5567 identity guard (12 Dec 2026; J5569 fail-closed, destination-verified): the canonical pre-push hook body for
# every studio checkout. Refuses pushed commits whose author or committer email is on a personal mail domain, and
# refuses the push when an outgoing object, the destination tip, the destination's refs or the outgoing range cannot
# be read. Only history verified to be at the push destination is skipped: the destination tip git reports for an
# update, or for a new branch the branch and tag tips `git ls-remote <url>` reports now (never local remote-tracking refs, which can
# be stale or name another remote). Prints hashes only, never an address.
# Install: copy to <git-dir>/hooks/pre-push (an existing hook is kept as pre-push.before-j5567 and chained).
J5567_STDIN=$(cat) || exit 1
J5567_ZERO=0000000000000000000000000000000000000000
J5567_DEST=${2:-$1}
j5567_bad=0
j5567_tips=
j5567_tips_read=0
j5567_refuse() {
  printf >&2 "\nJ5567 identity guard: refusing to push: %s (fail closed).\n\n" "$1"
  j5567_bad=1
}
while read -r j5567_lref j5567_l j5567_rref j5567_r j5567_extra; do
  [ -z "$j5567_lref$j5567_l" ] && continue
  if [ -z "$j5567_r" ] || [ -n "$j5567_extra" ]; then
    j5567_refuse "a pre-push line could not be read"; continue
  fi
  [ "$j5567_l" = "$J5567_ZERO" ] && continue
  if ! git cat-file -e "$j5567_l^{commit}" 2>/dev/null </dev/null; then
    j5567_refuse "an outgoing commit could not be read"; continue
  fi
  if [ "$j5567_r" != "$J5567_ZERO" ]; then
    if ! git cat-file -e "$j5567_r^{commit}" 2>/dev/null </dev/null; then
      j5567_refuse "the destination tip is not in this clone (fetch first)"; continue
    fi
    j5567_rows=$(git log --format='%H %ae %ce' "$j5567_r..$j5567_l" 2>/dev/null </dev/null)
    j5567_rc=$?
  else
    if [ $j5567_tips_read -eq 0 ]; then
      if [ -z "$J5567_DEST" ]; then
        j5567_refuse "the push destination is unknown, so its history could not be verified"; continue
      fi
      if ! j5567_refs=$(git ls-remote --heads --tags -- "$J5567_DEST" 2>/dev/null </dev/null); then
        j5567_refuse "the push destination's refs could not be read"; continue
      fi
      # destination branch and tag tips this clone has as commits (one batched object read)
      j5567_ids=$(printf '%s\n' "$j5567_refs" | cut -f1 | grep -E '^[0-9a-f]{40}$' | sort -u)
      if ! j5567_objects=$(printf '%s\n' "$j5567_ids" | git cat-file --batch-check='%(objectname) %(objecttype)' 2>/dev/null); then
        j5567_refuse "the destination objects could not be read"; continue
      fi
      j5567_tips=$(printf '%s\n' "$j5567_objects" | awk '$2 == "commit" {print $1}')
      j5567_tips_read=1
    fi
    if [ -n "$j5567_tips" ]; then
      # shellcheck disable=SC2086 # commit ids only, split on purpose
      j5567_rows=$(git log --format='%H %ae %ce' "$j5567_l" --not $j5567_tips 2>/dev/null </dev/null)
    else
      j5567_rows=$(git log --format='%H %ae %ce' "$j5567_l" 2>/dev/null </dev/null)
    fi
    j5567_rc=$?
  fi
  if [ $j5567_rc -ne 0 ]; then
    j5567_refuse "the outgoing commits could not be read"; continue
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
