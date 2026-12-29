---
id: REF_PYTHON
title: "Python API"
category: reference
summary: "Compile and read a project from Python: read_project, load and the result object."
aliases: [python, python api, api, jupyter, notebook, pandas, dataframe, load, read_project]
see_also: [ECO_SYNESIS, REF_JSON, REF_DIAGNOSTICS, GUIDE_FILES]
source: authored
order: 60
---

# Python API

## A project on disk

```python
from synesis import read_project

result = read_project("project.synp").load()

if result.success:
    data = result.to_json_dict()
    print(len(data["corpus"]), "items")
else:
    print(result.get_diagnostics())
```

`read_project` finds the files as `synesis compile` does; `load()` compiles
them in memory and writes nothing.

- `read_project` raises `FileNotFoundError` when the `.synp` does not exist
  and `SynesisSyntaxError` when it does not parse. Errors in the other files
  come in the result.
- With errors, `to_json_dict()` returns an empty dictionary: test `success`
  first.

## The result

| Member | Gives |
|---|---|
| `success`, `has_errors()`, `has_warnings()` | the outcome |
| `get_diagnostics()` | every message, as text for people |
| `validation_result.errors`, `.warnings` | the objects: `CODE`, `location`, `to_cli_line()` |
| `to_json_dict()` | the same content as the JSON export (`REF_JSON`) |
| `to_csv_tables()` | the tables, in memory |
| `to_dataframe(name)`, `to_dataframes()` | pandas tables (`pip install pandas`) |
| `linked_project`, `template`, `bibliography` | the compiled objects |

## Text in memory

`synesis.load()` receives the **content** of the files, not their paths, and
does not read the disk: an `INCLUDE` in the project text is not followed.

```python
import synesis

result = synesis.load(
    project_content=synp_text,
    template_content=synt_text,
    annotation_contents={"data.syn": syn_text},
    ontology_contents={"concepts.syno": syno_text},
    bibliography_content=bib_text,
)
```

`synesis.SynesisCompiler(path).compile()` is what the command line uses.

## See also

`ECO_SYNESIS`, `REF_JSON`, `REF_DIAGNOSTICS`
