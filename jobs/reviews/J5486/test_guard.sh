#!/bin/sh
# offline test of the J5486 guard block: runs the hook with pre-push stdin inside a throwaway clone of the private repo
T=$(mktemp -d); SRC=$HOME/_desk/J5485/hos-repair.git
git clone -q --bare --filter=blob:none --no-local "$SRC" "$T/w.git" 2>/dev/null || git clone -q --bare "$SRC" "$T/w.git"
cd "$T/w.git"; git fetch -q "$SRC" 'refs/private/*:refs/private/*'
H="$T/hook"; { printf '#!/bin/sh\ninput=$(cat)\nbad=0\n'; cat "$HOME/_desk/J5486/e6eb_guard_block.sh"; printf '[ $bad -eq 0 ] || exit 1\nexit 0\n'; } > "$H"; chmod +x "$H"
OLD=e6eb281188315056d2652a3024e61239afb50233; NEW=8a4e8bb31c3e5e01b0ec16f957c88ce531ff28af
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
CHILD=$(git commit-tree -p $OLD -m child "$(git rev-parse $OLD^{tree})")
NCHILD=$(git commit-tree -p $NEW -m child "$(git rev-parse $NEW^{tree})")
P=$(git rev-parse $OLD^1)
r(){ if printf 'refs/heads/x %s refs/heads/main %s\n' "$1" "$P" | "$H" origin x 2>/dev/null; then echo "$2 allowed"; else echo "$2 REFUSED"; fi; }
r $CHILD "inactive, descendant of e6eb2811:"
touch "$(git rev-parse --git-dir)/J5486-guard-active"
r $OLD "active, e6eb2811 itself:"
r $CHILD "active, descendant of e6eb2811:"
r $NEW "active, 8a4e8bb3:"
r $NCHILD "active, child of 8a4e8bb3:"
r $P "active, pre-merge parent 170afffd:"
cd /; rm -rf "$T"
