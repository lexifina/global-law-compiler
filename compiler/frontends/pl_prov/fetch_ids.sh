#!/bin/bash
# Make the identity core (compiler/ids) available at this family's pinned commit, without deleting anything:
# does nothing when compiler/ids is tracked (it has been on main since the core landed). Usage: fetch_ids.sh [commit]
exec bash "$(dirname "$0")/../repo_prov/fetch_ids.sh" "${1:-6675c9d3df66487db15295d4ee920ee578570330}"
