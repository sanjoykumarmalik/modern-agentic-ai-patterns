# Chapter 007 · Selection worksheet

Run in this directory with Python 3.10 or newer. No external packages or services are needed.

```bash
python src/select_design.py
python -m unittest discover -s tests -v
```

The examples/options.json rows are fictional measurement inputs for a workshop. Quality is a percentage, p95 is milliseconds, cost is USD per verified outcome, owners counts independently operated components and false is an observed count. Eligible indicates approval to process this data. Scores are calculated, not model benchmarks. Compare evaluations/results.txt with your output.

Try changing workflow quality from 96 to 95. Restore the original data for regression testing. Keep option names unique and supply numbers in the stated units. A tie requires manual review. Empty results mean no viable option. Run from the directory containing src if imports fail. Keep the lab files in your clone.
