#!/bin/sh
# J5567 identity guard (12 Dec 2026; J5569 fail-closed, destination-verified): the canonical pre-push hook body for
# every studio checkout. Refuses pushed commits whose author or committer is not an approved studio identity, and
# refuses the push when an outgoing object, the destination tip, the destination's refs or the outgoing range cannot
# be read. Only history verified to be at the push destination is skipped: the destination tip git reports for an
# update, or for a new branch the branch and tag tips `git ls-remote <url>` reports now (never local remote-tracking refs, which can
# be stale or name another remote). Prints hashes only, never an address.
# J7434 (30 Dec 2026): also refuses, in what the push adds, any commit adding over 100 new files (unless
# STUDIO_BULK_OK=J<id>) and, for orbit-with-ben / history-of-science, lines holding an email or private network address.
# J7436 (30 Dec 2026): merge resolutions read (remerge diff), binary/NUL text read or refused, hunk lines counted.
# Install: copy to <git-dir>/hooks/pre-push (an existing hook is kept as pre-push.before-j5567 and chained).
J5567_STDIN=$(cat) || exit 1
J5567_ZERO=0000000000000000000000000000000000000000
J5567_DEST=${2:-$1}
J7434_REMOTE=$1
J7434_URL=$2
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
  j5567_hit=$(printf '%s\n' "$j5567_rows" | awk '
    NF != 3 || ($2 != "acct-1060171615b3@example.invalid" && $2 != "noreply@anthropic.com") || ($3 != "acct-1060171615b3@example.invalid" && $3 != "noreply@anthropic.com") {print substr($1,1,12); exit}')
  if [ $? -ne 0 ]; then
    j5567_refuse "the outgoing commits could not be checked"; continue
  fi
  if [ -n "$j5567_hit" ]; then
    j5567_refuse "an outgoing commit has an unapproved identity"; continue
  fi
  # J7434/J7436: what the push adds. The same range as above (only what the destination lacks). Merge commits are read
  # as remerge diffs (only what the merge itself adds beyond re-merging its parents), so merging main in does not trip
  # it but content new in a merge resolution is read. Prints file names and counts only, never the matched text.
  if [ "$j5567_r" != "$J5567_ZERO" ]; then set -- "$j5567_r..$j5567_l"
  elif [ -n "$j5567_tips" ]; then
    # shellcheck disable=SC2086 # commit ids only, split on purpose
    set -- "$j5567_l" --not $j5567_tips
  else set -- "$j5567_l"; fi
  if ! j7434_octo=$(git rev-list --min-parents=3 "$@" 2>/dev/null </dev/null); then
    j5567_refuse "the outgoing commits could not be read"; continue
  fi
  if [ -n "$j7434_octo" ]; then
    j5567_refuse "an outgoing merge has more than two parents and cannot be checked"; continue
  fi
  if ! j7434_added=$(git -c core.quotepath=off log --root --diff-merges=remerge --no-ext-diff --no-textconv -M --format='@@C %H' --diff-filter=A --name-only "$@" 2>/dev/null </dev/null); then
    j5567_refuse "the outgoing file list could not be read"; continue
  fi
  j7434_bulk=$(printf '%s\n' "$j7434_added" | awk '
    /^@@C / {sha = substr($2, 1, 12); next}
    NF && sha != "" {n[sha]++}
    END {for (s in n) if (n[s] > 100) printf "commit %s adds %d new files (over 100)\n", s, n[s]}')
  if [ $? -ne 0 ]; then
    j5567_refuse "the outgoing file list could not be checked"; continue
  fi
  if [ -n "$j7434_bulk" ] && ! printf '%s' "${STUDIO_BULK_OK:-}" | grep -Eq '^J[0-9]+$'; then
    printf >&2 "\nJ7434 push guard: refusing to push:\n%s\nName the job with STUDIO_BULK_OK=J<id> if this is meant.\n\n" "$j7434_bulk"
    j5567_bad=1; continue
  fi
  printf '%s' "$J5567_DEST" | grep -Eiq '(^|[/:])(orbit-with-ben|history-of-science)(\.git)?/?$' || continue
  # J7458: scan added/copied/renamed destination paths from a NUL-delimited listing (unambiguous for empty files,
  # nested " b/" segments, quotes, spaces, and pure renames).
  if ! j7434_ptmp=$(mktemp "${TMPDIR:-/tmp}/j7434.XXXXXX" 2>/dev/null); then
    j5567_refuse "the outgoing file names could not be read"; continue
  fi
  if ! j7434_pclean=$(mktemp "${TMPDIR:-/tmp}/j7434.XXXXXX" 2>/dev/null); then
    rm -f "$j7434_ptmp"; j5567_refuse "the outgoing file names could not be read"; continue
  fi
  if ! git -c core.quotepath=off log --root --diff-merges=remerge --no-ext-diff --no-textconv -M --diff-filter=ACR --name-status -z --format='' "$@" >"$j7434_ptmp" 2>/dev/null </dev/null; then
    rm -f "$j7434_ptmp" "$j7434_pclean"; j5567_refuse "the outgoing file names could not be read"; continue
  fi
  if ! LC_ALL=C tr '\012\000' '\001\012' <"$j7434_ptmp" >"$j7434_pclean" 2>/dev/null; then
    rm -f "$j7434_ptmp" "$j7434_pclean"; j5567_refuse "the outgoing file names could not be read"; continue
  fi
  j7434_praw=$(LC_ALL=C awk '
    function okmail(m) {
      m = tolower(m)
      return m ~ /@([a-z0-9-]+\.)*example\.invalid$/ || m == "noreply@github.com" || m ~ /@users\.noreply\.github\.com$/ ||
             m == "noreply@anthropic.com" || m == "git@github.com"
    }
    function hasmail(t,   m) {
      while (match(t, /[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z][A-Za-z]+/)) {
        m = substr(t, RSTART, RLENGTH); t = substr(t, RSTART + RLENGTH)
        if (!okmail(m)) return 1
      }
      return 0
    }
    function hasnet(t,   pre, post, ip, oct, i, valid) {
      t = " " t " "
      while (match(t, /(10\.[0-9]+|192\.168|172\.(1[6-9]|2[0-9]|3[01])|169\.254|100\.(6[4-9]|[7-9][0-9]|1[01][0-9]|12[0-7]))\.[0-9]+\.[0-9]+/)) {
        pre = substr(t, RSTART - 1, 1); post = substr(t, RSTART + RLENGTH)
        ip = substr(t, RSTART, RLENGTH)
        t = substr(t, RSTART + RLENGTH)
        if (pre ~ /[0-9.]/) continue
        if (post ~ /^[0-9.]*[0-9]/) continue
        if (split(ip, oct, ".") != 4) continue
        valid = 1
        for (i = 1; i <= 4; i++) {
          if (oct[i] !~ /^(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])$/) { valid = 0; break }
        }
        if (!valid) continue
        return 1
      }
      return 0
    }
    function bad() { print "@@UNREADABLE"; failed = 1; exit }
    {
      if (state == 0) {
        if ($0 == "A") state = 1
        else if ($0 ~ /^[RC][0-9]*$/) state = 2
        else bad()
      } else if (state == 2) {
        state = 1
      } else {
        if (hasmail($0)) pmail++
        if (hasnet($0)) pnet++
        state = 0
      }
    }
    END {
      if (failed) exit
      if (state != 0) { print "@@UNREADABLE"; exit }
      if (pmail || pnet) {
        out = "(a file whose name holds an address):"
        if (pmail) out = out " " pmail " file name(s) with an email address"
        if (pnet) out = out (pmail ? "," : "") " " pnet " file name(s) with a private network address"
        print out
      }
      print "@@OK"
    }' <"$j7434_pclean")
  j7434_prc=$?
  rm -f "$j7434_ptmp" "$j7434_pclean"
  if [ $j7434_prc -ne 0 ] || printf '%s\n' "$j7434_praw" | grep -q '^@@UNREADABLE$' || ! printf '%s\n' "$j7434_praw" | grep -q '^@@OK$'; then
    j5567_refuse "the outgoing file names could not be read or parsed"; continue
  fi
  if ! j7434_phits=$(printf '%s\n' "$j7434_praw" | awk '!/^@@OK$/'); then
    j5567_refuse "the outgoing file names could not be read or parsed"; continue
  fi
  # The patch goes through a file, never a shell variable, so NUL bytes reach the scan (they are dropped there).
  if ! j7434_tmp=$(mktemp "${TMPDIR:-/tmp}/j7434.XXXXXX" 2>/dev/null); then
    j5567_refuse "the lines to be pushed could not be read"; continue
  fi
  if ! j7434_clean=$(mktemp "${TMPDIR:-/tmp}/j7434.XXXXXX" 2>/dev/null); then
    rm -f "$j7434_tmp"; j5567_refuse "the lines to be pushed could not be read"; continue
  fi
  if ! git -c core.quotepath=off log --root --diff-merges=remerge --no-color --no-ext-diff --no-textconv -M -p -U0 --text --src-prefix=a/ --dst-prefix=b/ --format='@@C %H' "$@" >"$j7434_tmp" 2>/dev/null </dev/null; then
    rm -f "$j7434_tmp" "$j7434_clean"; j5567_refuse "the lines to be pushed could not be read"; continue
  fi
  if ! LC_ALL=C tr -d '\000' <"$j7434_tmp" >"$j7434_clean" 2>/dev/null; then
    rm -f "$j7434_tmp" "$j7434_clean"; j5567_refuse "the lines to be pushed could not be read"; continue
  fi
  j7434_raw=$(LC_ALL=C awk '
    function okmail(m) {
      m = tolower(m)
      return m ~ /@([a-z0-9-]+\.)*example\.invalid$/ || m == "noreply@github.com" || m ~ /@users\.noreply\.github\.com$/ ||
             m == "noreply@anthropic.com" || m == "git@github.com"
    }
    function hasmail(t,   m) {
      while (match(t, /[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z][A-Za-z]+/)) {
        m = substr(t, RSTART, RLENGTH); t = substr(t, RSTART + RLENGTH)
        if (!okmail(m)) return 1
      }
      return 0
    }
    function hasnet(t,   pre, post, ip, oct, i, valid) {
      t = " " t " "
      while (match(t, /(10\.[0-9]+|192\.168|172\.(1[6-9]|2[0-9]|3[01])|169\.254|100\.(6[4-9]|[7-9][0-9]|1[01][0-9]|12[0-7]))\.[0-9]+\.[0-9]+/)) {
        pre = substr(t, RSTART - 1, 1); post = substr(t, RSTART + RLENGTH)
        ip = substr(t, RSTART, RLENGTH)
        t = substr(t, RSTART + RLENGTH)
        if (pre ~ /[0-9.]/) continue
        if (post ~ /^[0-9.]*[0-9]/) continue
        if (split(ip, oct, ".") != 4) continue
        valid = 1
        for (i = 1; i <= 4; i++) {
          if (oct[i] !~ /^(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])$/) { valid = 0; break }
        }
        if (!valid) continue
        return 1
      }
      return 0
    }
    function unquote(s,   out, i, n, c, nx) {
      if (substr(s, 1, 1) == "\"" && substr(s, length(s), 1) == "\"") {
        s = substr(s, 2, length(s) - 2)
        out = ""; n = length(s); i = 1
        while (i <= n) {
          c = substr(s, i, 1)
          if (c == "\\" && i < n) {
            nx = substr(s, i + 1, 1)
            if (nx == "\"" || nx == "\\") { out = out nx; i += 2; continue }
            if (nx ~ /[abfnrtv]/) { out = out "\001"; i += 2; continue }
            if (i + 3 <= n && substr(s, i + 1, 3) ~ /^[0-7][0-7][0-7]$/) { out = out "\001"; i += 4; continue }
          }
          out = out c; i++
        }
        s = out
      }
      if (s == "/dev/null") return ""
      if (substr(s, 1, 2) == "b/") return substr(s, 3)
      return s
    }
    function bad() { print "@@UNREADABLE"; failed = 1; exit }
    # Inside a hunk (counted from its @@ header) every line is content, even one that looks like a header.
    old > 0 || new > 0 {
      c = substr($0, 1, 1)
      if (c == "+" && new > 0) {
        new--; line = substr($0, 2); p = (path == "" ? "(unnamed file)" : path)
        if (hasmail(p) || hasnet(p)) p = "(a file whose name holds an address)"
        if (hasmail(line)) mail[p]++
        if (hasnet(line)) net[p]++
        if ((p in mail) || (p in net)) seen[p] = 1
      } else if (c == "-" && old > 0) old--
      else if (c == " " && old > 0 && new > 0) { old--; new-- }
      else if (c != "\\") bad()
      next
    }
    /^@@ / {
      if (!match($0, /^@@ -[0-9]+(,[0-9]+)? \+[0-9]+(,[0-9]+)? @@/)) bad()
      h = substr($0, 4, RLENGTH - 6); split(h, side, " ")
      o = substr(side[1], 2); nn = substr(side[2], 2)
      old = (index(o, ",") ? substr(o, index(o, ",") + 1) : 1) + 0
      new = (index(nn, ",") ? substr(nn, index(nn, ",") + 1) : 1) + 0
      next
    }
    /^@@/ && !/^@@C / {bad()}
    /^diff --git / || /^@@C / {path = ""; next}
    /^\+\+\+ / {path = substr($0, 5); sub(/\t$/, "", path); path = unquote(path); next}
    /^Binary files / || /^GIT binary patch/ {bad()}
    END {
      if (failed) exit
      if (old > 0 || new > 0) {print "@@UNREADABLE"; exit}
      for (p in seen) {
        out = p ":"
        if (mail[p]) out = out " " mail[p] " line(s) with an email address"
        if (net[p]) out = out (mail[p] ? "," : "") " " net[p] " line(s) with a private network address"
        print out
      }
      print "@@OK"
    }' <"$j7434_clean")
  j7434_rc=$?
  rm -f "$j7434_tmp" "$j7434_clean"
  if [ $j7434_rc -ne 0 ] || printf '%s\n' "$j7434_raw" | grep -q '^@@UNREADABLE$' || ! printf '%s\n' "$j7434_raw" | grep -q '^@@OK$'; then
    j5567_refuse "the lines to be pushed could not be read or parsed"; continue
  fi
  if ! j7434_hits=$(printf '%s\n' "$j7434_raw" | awk '!/^@@OK$/'); then
    j5567_refuse "the lines to be pushed could not be read or parsed"; continue
  fi
  if [ -n "$j7434_hits" ]; then
    if ! j7434_hits=$(printf '%s\n' "$j7434_hits" | LC_ALL=C sort); then
      j5567_refuse "the lines to be pushed could not be read or parsed"; continue
    fi
  fi
  if [ -n "$j7434_phits" ] && [ -n "$j7434_hits" ]; then
    j7434_all=$(printf '%s\n%s' "$j7434_phits" "$j7434_hits")
  else
    j7434_all="${j7434_phits}${j7434_hits}"
  fi
  if [ -n "$j7434_all" ]; then
    printf >&2 "\nJ7434 push guard: refusing to push (file names and counts only):\n%s\nRemove the address or network detail and rebuild the commits.\n\n" "$j7434_all"
    j5567_bad=1
  fi
done <<J5567_INPUT
$J5567_STDIN
J5567_INPUT
[ $j5567_bad -eq 0 ] || exit 1
if [ -x "$(dirname "$0")/pre-push.before-j5567" ]; then printf "%s\n" "$J5567_STDIN" | "$(dirname "$0")/pre-push.before-j5567" "$J7434_REMOTE" "$J7434_URL"; exit $?; fi
exit 0
