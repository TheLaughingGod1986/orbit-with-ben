"""Studio Git identity and outgoing-commit guards. Errors never echo identities."""
import pathlib
import re
import subprocess
import sys

ROLE = 'acct-1060171615b3' + '@' + 'example.invalid'
CLOUD = 'noreply' + '@' + 'anthropic.com'
PERSONAL = re.compile(r'@(gmail|googlemail|icloud|outlook|hotmail)\.', re.I)


def git(repo, *args):
    return subprocess.run(['git', '-C', str(repo), *args], capture_output=True, text=True, check=True).stdout.strip()


def require_identity(repo):
    for kind in ('AUTHOR', 'COMMITTER'):
        value = git(repo, 'var', 'GIT_' + kind + '_IDENT')
        email = value.rsplit('<', 1)[-1].split('>', 1)[0]
        if email not in (ROLE, CLOUD):
            raise RuntimeError('Git identity refused: configure the studio role identity')


def check_range(repo, revision, *, personal_only=False):
    for email in git(repo, 'log', '--format=%ae%n%ce', revision).splitlines():
        if PERSONAL.search(email) if personal_only else email not in (ROLE, CLOUD):
            raise RuntimeError('Outgoing commits refused: unapproved Git identity')


def pre_push(repo, lines):
    require_identity(repo)
    for line in lines:
        local_ref, local_sha, remote_ref, remote_sha = line.split()
        if set(local_sha) == {'0'}:
            continue
        if set(remote_sha) == {'0'}:
            # Existing remote history is outside this prevention job; inspect only unpublished commits.
            revision = git(repo, 'rev-list', local_sha, '--not', '--remotes').splitlines()
            for sha in revision:
                check_range(repo, sha + '^!', personal_only=True)
        else:
            check_range(repo, remote_sha + '..' + local_sha, personal_only=True)


if __name__ == '__main__':
    try:
        pre_push(pathlib.Path.cwd(), sys.stdin)
    except (RuntimeError, subprocess.SubprocessError, ValueError):
        sys.exit('Push refused by studio Git identity guard')
