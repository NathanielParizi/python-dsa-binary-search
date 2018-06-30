# Binary search in Python

Find the first index with value at least target in a sorted sequence.

## Worked test case

```python
import unittest
from solution import lower_bound

class Example(unittest.TestCase):
    def test_example(self):
        self.assertEqual(lower_bound([1, 3, 3, 7], 3), 1)
```

## Big O complexity

O(log n) time and O(1) space for a random-access sequence.

## Run the tests

```sh
python3 -m unittest -v
```
