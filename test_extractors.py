from pyflow.extractors import CSVExtractor, JSONExtractor
import os, csv, json

def _write_csv(path):
    rows = [{'name':'a','email':'a@example.com'},{'name':'b','email':'b@example.com'}]
    with open(path,'w', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['name','email'])
        w.writeheader()
        w.writerows(rows)

def _write_json(path):
    data = [{'x':1},{'x':2}]
    with open(path,'w', encoding='utf-8') as f:
        json.dump(data, f)

def test_csv_extractor(tmp_path):
    p = tmp_path / 't.csv'
    _write_csv(str(p))
    ext = CSVExtractor(str(p))
    rows = list(ext.extract())
    assert len(rows)==2
    assert rows[0]['name']=='a'

def test_json_extractor(tmp_path):
    p = tmp_path / 't.json'
    _write_json(str(p))
    ext = JSONExtractor(str(p))
    rows = list(ext.extract())
    assert len(rows)==2
