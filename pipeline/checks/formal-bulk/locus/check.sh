set -eu
cd /data/lint/work/formal-bulk/locus
exec 4>ingest.lock;flock 4
for cmd in 'receive.py --ledger' audit.py evidence.py; do bash ../panel/py.sh $cmd;done
