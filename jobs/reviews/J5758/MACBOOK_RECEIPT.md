# J5758 — MacBook deployment blocked, 13 Dec 2026

The registered MacBook peer was online. A BatchMode SSH connection with an
8-second connect timeout returned exit 255: port 22 connection refused.
No remote configuration was changed and neither slot is claimed protected.

Both slots share user CLI settings, but each slot's launcher must also contain
the reviewed PATH integration. Chief should dispatch this same job's installation
on the MacBook through its worker lane, or provide an existing approved access
route. No login, remote-access setting or device permission was changed.

On the MacBook, from the reviewed engine checkout:

```sh
python3 scripts/install_agent_merge_guard.py --apply
python3 -m unittest discover -s scripts -p test_agent_gh_guard.py
```

Then verify each slot's launched PATH resolves `gh` to the guard, both merge
forms return 64, and a read-only pull-request API returns its number. Record
slot-specific receipts before closing J5758. Chief merges the review branch;
this worker grants no protected approval.
