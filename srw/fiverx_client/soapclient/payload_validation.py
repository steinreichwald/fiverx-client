
import importlib.resources
import re

from lxml import etree, objectify
from lxml.etree import XMLSchema

from ..lib import Result


__all__ = ['validate_payload']

def validate_payload(payload_string, *, version='01.08'):
    assert re.match(r'^01\.\d{2}', version), version
    version_suffix = version.replace('.', '_')
    xsd_fn = f'RZeRezept_{version_suffix}.xsd'
    parent_module = __name__.rsplit('.', 1)[0]
    xsd_path = importlib.resources.files(parent_module + '.static').joinpath(xsd_fn)
    xmlschema = XMLSchema(etree.fromstring(xsd_path.read_bytes()))
    parser = objectify.makeparser(schema=xmlschema)

    if isinstance(payload_string, str):
        payload_string = payload_string.encode('utf-8')
    try:
        validated_document = objectify.fromstring(payload_string.strip(), parser=parser)
    except etree.XMLSyntaxError as e:
        return Result(False, errors=[e])
    return Result(True, validated_document=validated_document, errors=None)

