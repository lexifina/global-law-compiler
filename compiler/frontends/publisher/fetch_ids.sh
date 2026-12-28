#!/bin/bash
# Make the identity core (compiler/ids) available at this family's pinned commit, without deleting anything:
# does nothing when compiler/ids is tracked (it has been on main since the core landed). Usage: fetch_ids.sh [commit]
exec bash "$(dirname "$0")/../repo_prov/fetch_ids.sh" "${1:-9499c8f977519c4ae0bcb4434e87d58f23015093}"
