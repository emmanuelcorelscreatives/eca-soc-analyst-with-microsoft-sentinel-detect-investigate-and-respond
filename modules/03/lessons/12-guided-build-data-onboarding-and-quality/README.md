# 12. Guided build: Data onboarding and quality

[Course index](../../../../README.md)

## Learning objective

Load the controlled log dataset and reconcile its counts and timestamps with the supplied inventory.

## Materials

- [soc_fixture.py](resources/01-soc_fixture.py) — Create one recent controlled fixture, its inventory and scoped verification queries; upload the unchanged fixture through an existing lab ingestion route.
- [lab_commands.txt](resources/02-lab_commands.txt) — Keep the executable local steps and transformation together.
- [gap_record.txt](resources/03-gap_record.txt) — Record route, input, observed checks and unresolved collection gaps without inventing a successful load.

## Check your understanding

The dataset is loaded, checked and accompanied by a gap record.

## Next lesson

Next, diagnose a deliberately flawed data load.

## Run the offline exercise

Copy [soc_fixture.py](practice/soc_fixture.py) into a new empty scratch folder, open a terminal there, and run:

```sh
python3 soc_fixture.py --prepare
python3 soc_fixture.py --check
```

Expected: four unique events (`AUTH-001`, `AUTH-002`, `END-001`, `END-002`), two per source, matching timestamps and a matching SHA-256. `counts.kql` and `rows.kql` contain inline data; inspect them without connecting to a service. Preserve the generated fixture and inventory. Record mode `LOCAL`, workspace/route/upload `NOT RUN`, and your observed hash/row checks. In a separate scratch copy, alter one byte of fixture data and rerun `--check`: the original recorded digest must reject it. Do not revise the digest to hide the change. The downloaded resource named `soc_fixture.py` includes a prose wrapper around a different, cloud-ingestion script; it is not directly executable as downloaded. The offline file linked above is only a local exercise, not a replacement for that script or evidence of upload, schema or workspace verification. The hosted lab objective remains separate and requires suitable setup and authorization.
