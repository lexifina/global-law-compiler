"""A small reader for the row schemas under compiler/schema/identity/v1 (JSON Schema, draft 2020-12).

It implements only the keywords those schemas use and refuses a schema that uses any other, so no rule is ever
skipped silently. A number with a fraction never fits: the rows hold whole numbers only. A pattern is written
^...$ without alternation and is matched against the whole string, which is what the draft's dialect of regular
expressions means by it. `fits(name, value)` returns the reasons a value does not fit (empty: it fits)."""
import functools
import json
import pathlib
import re

FOLDER = pathlib.Path(__file__).resolve().parents[2] / "schema" / "identity" / "v1"
NOTES = ("$schema", "$id", "$defs", "title", "description", "$comment")
TYPES = {"object": dict, "array": list, "string": str, "integer": int, "boolean": bool, "null": type(None)}
ANY = "[\\s\\S]"


class SchemaError(Exception):
    """The schema uses something this reader does not implement, or points at nothing."""


@functools.lru_cache(maxsize=None)
def load(name):
    return json.loads((FOLDER / name).read_text(encoding="utf-8"))


@functools.lru_cache(maxsize=None)
def pattern(p):
    body = p[1:-1]
    rest = body.replace(ANY, "").replace("[^", "[")
    if p[:1] != "^" or p[-1:] != "$" or any(c in rest for c in "^$|.\\"):
        raise SchemaError("pattern outside the supported form: " + p)
    return re.compile(body)


def target(ref, doc):
    """The schema a reference names and the document it lives in."""
    name, _, part = ref.partition("#")
    home = load(name) if name else doc
    if not part.startswith("/$defs/") or part[7:] not in home.get("$defs", {}):
        raise SchemaError("reference not found: " + ref)
    return home["$defs"][part[7:]], home


def _same(a, b):
    return type(a) is type(b) and a == b


def _count(subs, v, doc, path):
    return sum(not errors(s, v, doc, path) for s in subs)


def _type(arg, v, doc, path, schema):
    names = arg if type(arg) is list else [arg]
    if not names or any(n not in TYPES for n in names):
        raise SchemaError("type not implemented: " + repr(arg))
    return [] if any(type(v) is TYPES[n] for n in names) else [path + ": is not " + " or ".join(names)]


def _ref(arg, v, doc, path, schema):
    sub, home = target(arg, doc)
    return errors(sub, v, home, path)


def _properties(arg, v, doc, path, schema):
    if type(v) is not dict:
        return []
    return [e for k, s in arg.items() if k in v for e in errors(s, v[k], doc, path + "." + k)]


def _additional(arg, v, doc, path, schema):
    if arg is not False:
        raise SchemaError("additionalProperties is only ever false here")
    extra = sorted(set(v) - set(schema.get("properties", {}))) if type(v) is dict else []
    return [path + ": field not in the schema: " + k for k in extra]


def _required(arg, v, doc, path, schema):
    return [path + ": field missing: " + k for k in arg if k not in v] if type(v) is dict else []


def _items(arg, v, doc, path, schema):
    if type(v) is not list:
        return []
    return [e for i, x in enumerate(v) for e in errors(arg, x, doc, path + "[%d]" % i)]


def _unique(arg, v, doc, path, schema):
    if arg is not True:
        raise SchemaError("uniqueItems is only ever true here")
    seen = [json.dumps(x, sort_keys=True) for x in v] if type(v) is list else []
    return [] if len(set(seen)) == len(seen) else [path + ": an item is listed twice"]


def _sized(name, kind, low):
    def rule(arg, v, doc, path, schema):
        if type(arg) is not int:
            raise SchemaError(name + " is a whole number")
        if type(v) is not kind or (len(v) >= arg if low else len(v) <= arg):
            return []
        return [path + ": %s %d not met (%d)" % (name, arg, len(v))]
    return rule


def _bound(name, low):
    def rule(arg, v, doc, path, schema):
        if type(arg) is not int:
            raise SchemaError(name + " is a whole number")
        if type(v) is not int or (v >= arg if low else v <= arg):
            return []
        return [path + ": %s %d not met" % (name, arg)]
    return rule


def _pattern(arg, v, doc, path, schema):
    wrong = type(v) is str and pattern(arg).fullmatch(v) is None
    return [path + ": is not written in the required form"] if wrong else []


def _scalars(values):
    if any(type(x) in (list, dict, float) for x in values):
        raise SchemaError("enum and const hold strings, whole numbers, true, false or null")
    return values


def _enum(arg, v, doc, path, schema):
    return [] if any(_same(v, x) for x in _scalars(arg)) else [path + ": is not in the closed list"]


def _const(arg, v, doc, path, schema):
    return [] if _same(v, _scalars([arg])[0]) else [path + ": is not " + json.dumps(arg)]


def _one_of(arg, v, doc, path, schema):
    n = _count(arg, v, doc, path)
    return [] if n == 1 else [path + ": fits %d of the alternatives, not exactly one" % n]


def _any_of(arg, v, doc, path, schema):
    return [] if _count(arg, v, doc, path) else [path + ": fits none of the alternatives"]


def _all_of(arg, v, doc, path, schema):
    return [e for s in arg for e in errors(s, v, doc, path)]


def _not(arg, v, doc, path, schema):
    return [] if errors(arg, v, doc, path) else [path + ": fits what it must not"]


def _if(arg, v, doc, path, schema):
    branch = schema.get("else" if errors(arg, v, doc, path) else "then")
    return [] if branch is None else errors(branch, v, doc, path)


def _branch(arg, v, doc, path, schema):
    if "if" not in schema:
        raise SchemaError("then and else need an if")
    return []


KEYWORDS = {
    "type": _type, "$ref": _ref, "properties": _properties, "additionalProperties": _additional,
    "required": _required, "items": _items, "uniqueItems": _unique,
    "minItems": _sized("minItems", list, True), "maxItems": _sized("maxItems", list, False),
    "minLength": _sized("minLength", str, True), "maxLength": _sized("maxLength", str, False),
    "minimum": _bound("minimum", True), "maximum": _bound("maximum", False),
    "pattern": _pattern, "enum": _enum, "const": _const, "oneOf": _one_of, "anyOf": _any_of,
    "allOf": _all_of, "not": _not, "if": _if, "then": _branch, "else": _branch}
ONE = ("items", "not", "if", "then", "else")
MANY = ("oneOf", "anyOf", "allOf")
NAMED = ("properties", "$defs")


def _known(schema):
    if type(schema) is not dict:
        raise SchemaError("a schema is an object")
    unknown = sorted(set(schema) - set(KEYWORDS) - set(NOTES))
    if unknown:
        raise SchemaError("keyword not implemented: " + ", ".join(unknown))


def errors(schema, value, doc, path="row"):
    """Why `value` does not fit `schema` (a part of the document `doc`); empty when it fits."""
    _known(schema)
    return [e for k in sorted(schema) if k in KEYWORDS for e in KEYWORDS[k](schema[k], value, doc, path, schema)]


def fits(name, value):
    """Why `value` does not fit compiler/schema/identity/v1/<name>.schema.json; empty when it fits."""
    doc = load(name + ".schema.json")
    return errors(doc, value, doc)


def audit(name):
    """Read a whole schema file, the parts no row reaches included: every keyword is implemented, every
    reference is found, every pattern is in the supported form. Returns the number of schemas read."""
    doc, seen = load(name + ".schema.json"), 0
    todo = [doc]
    while todo:
        s = todo.pop()
        _known(s)
        seen += 1
        if "$ref" in s:
            target(s["$ref"], doc)
        if "pattern" in s:
            pattern(s["pattern"])
        todo += [s[k] for k in ONE if k in s]
        todo += [x for k in MANY for x in s.get(k, [])]
        todo += [x for k in NAMED for x in s.get(k, {}).values()]
    return seen
