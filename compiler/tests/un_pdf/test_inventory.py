"""A receipt binds the held inventory file and the exact row *and* source bytes."""
import hashlib
import json

import pytest

from compiler.frontends.un_pdf import adapter, run, shards


DATA = b'%PDF-held'
ID = 'unts-i-77'


def raw_record():
    return dict(id=ID, corpus_path='held.pdf', sha256=hashlib.sha256(DATA).hexdigest(),
                document_source=dict(url='https://example.invalid/volume', source_sha256='a' * 64,
                                     retrieved_date_utc='2026-12-01', pdf_page_from=44, pdf_page_to=45))


def inventory(root, row=None, n=1):
    path = root / 'metadata.jsonl'
    path.write_bytes(((json.dumps(row or raw_record()) + '\n') * n).encode())
    return path


def test_binds_file_size_digest_and_exact_row(tmp_path):
    path = inventory(tmp_path)
    man, digest = run.rows(path)
    assert digest == hashlib.sha256(path.read_bytes()).hexdigest()
    assert man[ID]['path'] == 'held.pdf'
    assert run.receipt(man, ID, DATA) == dict(file='metadata.jsonl', bytes=path.stat().st_size,
                                               sha256=digest, id=ID, path='held.pdf',
                                               source_sha256=hashlib.sha256(DATA).hexdigest())
    # A row detached from its input file, even with a claimed digest, proves no membership.
    detached = dict(man[ID], inventory=digest, release='held-inventory:sha256:' + digest)
    assert run.receipt({ID: detached}, ID, DATA) is None


@pytest.mark.parametrize('damage', ['id', 'path', 'corpus_path', 'sha256', 'locator', 'bytes', 'missing', 'new'])
def test_changed_or_unbound_row_cannot_carry_a_receipt(tmp_path, damage):
    man, _ = run.rows(inventory(tmp_path))
    if damage in ('id', 'path', 'corpus_path', 'sha256'):
        man[ID][damage] = 'changed'
    elif damage == 'missing':
        del man[ID]
    elif damage == 'locator':
        man[ID]['document_source']['url'] = 'https://example.invalid/elsewhere'
    elif damage == 'new':
        man['other'] = dict(man[ID], id='other')
    with pytest.raises(ValueError, match='inventory'):
        run.receipt(man, 'other' if damage == 'new' else ID, b'changed' if damage == 'bytes' else DATA)


def test_inventory_refuses_duplicate_pdf_id(tmp_path):
    with pytest.raises(ValueError, match='duplicate'):
        run.rows(inventory(tmp_path, n=2))


@pytest.mark.parametrize('builder', [run.build, shards.build])
def test_file_substitution_stops_build(tmp_path, monkeypatch, builder):
    man, _ = run.rows(inventory(tmp_path))
    monkeypatch.setattr(adapter, 'READ_ROOT', str(tmp_path))
    (tmp_path / 'held.pdf').write_bytes(DATA + b'new')
    monkeypatch.setattr(run, '_extract', lambda pair: (ID, None, 'no layer', 0.0))
    with pytest.raises(ValueError, match='inventory'):
        builder([ID], man, 'sample', **({'wdir': tmp_path / 'out'} if builder is shards.build else {}))


@pytest.mark.parametrize('bad', ['aliased', 'missing_digest', 'wrong_length', 'non_hex', 'parent'])
def test_malformed_or_ambiguous_inventory(tmp_path, bad):
    row = raw_record()
    if bad == 'missing_digest':
        del row['sha256']
    elif bad == 'wrong_length':
        row['sha256'] = 'a' * 63
    elif bad == 'non_hex':
        row['sha256'] = 'q' * 64
    elif bad == 'parent':
        row['corpus_path'] = '../held.pdf'
    path = inventory(tmp_path, row)
    if bad == 'aliased':
        with path.open('a') as f:
            print(json.dumps(dict(row, id='other')), file=f)
    with pytest.raises(ValueError, match='inventory'):
        run.rows(path)


@pytest.mark.parametrize('damage', ['id', 'digest', 'path', 'rows', 'dropped', 'duplicate', 'metadata', 'order'])
def test_shard_plan_checks_entire_frozen_inventory_before_writing(tmp_path, monkeypatch, damage):
    path = inventory(tmp_path)
    with path.open('a') as f:
        print(json.dumps(dict(raw_record(), id='z', corpus_path='z.pdf')), file=f)
    man, digest = run.rows(path)
    monkeypatch.setattr(run, 'rows', lambda: (man, digest))
    entries = [[k, v['path'], v['sha256']] for k, v in man.items()]
    metadata = dict(metadata=str(path), metadata_sha256=digest, rows=2, ids=entries)
    frozen = tmp_path / 'frozen.json'
    frozen.write_text(json.dumps(metadata))
    assert shards.plan(frozen, tmp_path / 'valid')['rows'] == 2
    if damage in ('id', 'digest', 'path'):
        entries[1][{'id': 0, 'digest': 2, 'path': 1}[damage]] = 'bad'
    elif damage == 'rows':
        metadata['rows'] = 0
    elif damage == 'dropped':
        entries.pop()
        metadata['rows'] = 1
    elif damage == 'duplicate':
        entries[1] = entries[0]
    elif damage == 'metadata':
        metadata['metadata_sha256'] = 'b' * 64
    elif damage == 'order':
        entries.reverse()
    frozen.write_text(json.dumps(metadata))
    with pytest.raises(ValueError, match='frozen'):
        shards.plan(frozen, tmp_path / 'invalid')
    assert not (tmp_path / 'invalid').exists()


@pytest.mark.parametrize('member', ['digest', 'file', 'size', 'originals'])
def test_inventory_evidence_cannot_be_reassigned(tmp_path, member):
    man, _ = run.rows(inventory(tmp_path))
    with pytest.raises(AttributeError):
        setattr(man, member, None)
    with pytest.raises(AttributeError):
        delattr(man, member)
    with pytest.raises(TypeError):
        man.originals[ID] = b'{}'


def test_recursive_duplicate_key_is_not_a_locator(tmp_path):
    path = inventory(tmp_path)
    path.write_bytes(path.read_bytes().replace(b'"url":', b'"url":"other", "url":'))
    with pytest.raises(ValueError, match='duplicate'):
        run.rows(path)


def test_ambiguous_frozen_count_cannot_be_silently_overwritten(tmp_path, monkeypatch):
    man, digest = run.rows(inventory(tmp_path))
    monkeypatch.setattr(run, 'rows', lambda: (man, digest))
    ids = [[ID, man[ID]['path'], man[ID]['sha256']]]
    path = tmp_path / 'frozen.json'
    fz = json.dumps(dict(rows=1, ids=ids, metadata='meta', metadata_sha256=digest))
    path.write_text('{"rows":42,' + fz[1:])
    with pytest.raises(ValueError, match='duplicate'):
        shards.plan(path, tmp_path / 'invalid')
