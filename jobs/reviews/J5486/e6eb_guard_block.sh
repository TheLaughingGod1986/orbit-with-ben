# J5486 e6eb2811 guard (inactive until the Chief repair window): when the flag file
# "$(git rev-parse --git-dir)/J5486-guard-active" exists, refuse any pushed commit that
# contains e6eb2811 (the GitHub-API merge with personal author metadata, PR 1026).
J5486_BAD=e6eb281188315056d2652a3024e61239afb50233
if [ -f "$(git rev-parse --git-dir)/J5486-guard-active" ]; then
  for lsha in $(printf '%s\n' "$input" | awk '{print $2}'); do
    [ "$lsha" = "0000000000000000000000000000000000000000" ] && continue
    [ "$(git cat-file -t "$lsha" 2>/dev/null)" = "tag" ] && lsha=$(git rev-parse "$lsha^{commit}" 2>/dev/null)
    if [ "$lsha" = "$J5486_BAD" ] || git merge-base --is-ancestor "$J5486_BAD" "$lsha" 2>/dev/null; then
      printf >&2 "\nJ5486 guard: refusing to push %s: it contains e6eb2811 (replaced by 8a4e8bb3). Refresh from origin first.\n\n" "$lsha"
      bad=1
    fi
  done
fi
