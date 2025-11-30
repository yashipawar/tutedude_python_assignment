from pyflow.transformers import transform_records
def test_transform_records():
    rows = [{'Name':'X','email':'x@x.com '},{'Name':'Y','email':'bad'}]
    out = list(transform_records(rows))
    assert out[0]['name']=='X'
    assert out[0]['email_valid'] is True
    assert out[1]['email_valid'] is False
