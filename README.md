# retention-dips

Find the steepest observed audience losses in a CSV with seconds and retention percentages. Use evenly spaced samples for comparisons. Replays above 100% are supported. Results show up to five drops in percentage points.

## Try it offline

Use Python 3.10+ with no dependencies. Save your input as UTF-8 and replace example.txt with its path.

~~~sh
python main.py example.txt
~~~

### Sample input

~~~
second,retention
0,108
2,94
4,96
6,75
~~~

### Expected JSON

~~~json
[
  {
    "start": 4.0,
    "end": 6.0,
    "loss_pp": 21.0
  },
  {
    "start": 0.0,
    "end": 2.0,
    "loss_pp": 14.0
  }
]
~~~

Import `analyze(text)` from main.py to use the same logic in a pipeline. Invalid input exits with status 2.

## Contributing

Run `python -m unittest -v`. Include a small anonymized failing example and a regression test with fixes. Keep private exports out of commits.

Released under CC0 1.0. See LICENSE.
