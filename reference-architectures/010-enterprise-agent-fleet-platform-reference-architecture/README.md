# Chapter 010 · Fleet admission lab

From this directory, using Python 3.10 or newer, run the following.

```bash
python src/fleet.py
python -m unittest discover -s tests -v
```

Compare the five decisions with evaluations/results.txt. Read examples/releases.json for the synthetic releases. Try reverting the active release after R2 admission. Confirm that R2 still uses v2. The tests cover this scenario. If imports fail, check the working directory. No external credentials, network, models or cloud services are used. Keep the lab files in your clone.

This model assumes trusted caller identity, approved immutable release objects and single-threaded access. Grants, stop signals and counters are local and immediately consistent. The simulation admits operations without dispatching them. It does not model provider records, distributed revocation, authentication or production resource isolation.
