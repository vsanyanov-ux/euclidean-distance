# Euclidean Distance Calculator

A simple Python implementation of Euclidean Distance calculation between two vectors.

## Overview

Euclidean Distance is a fundamental concept in mathematics and machine learning, used in:
- Clustering algorithms (K-Means, K-NN)
- Classification tasks
- Distance-based similarity metrics

The Euclidean distance between two vectors **v1** and **v2** of equal length is calculated as:

√(Σ(v1[i] - v2[i])²)

## Features

- Pure Python implementation (no external dependencies for core function)
- Supports vectors of arbitrary length
- Input validation (checks for equal vector lengths)
- Simple and readable code

## Installation

No external dependencies required! Just clone the repository:

```bash
git clone https://github.com/vsanyanov-ux/euclidean-distance.git
cd euclidean-distance
```

## Usage

```python
from distance_calculator import euclidean_distance

# Calculate distance between two vectors
v1 = [1, 2]
v2 = [4, 6]

distance = euclidean_distance(v1, v2)
print(distance)  # Output: 5.0
```

## Testing

Run the script directly:

```bash
python distance_calculator.py
```

Expected output:
```
Distance: 5.0
```

## Implementation Details

The function uses:
- `zip()` to iterate over paired coordinates
- `**` operator for squaring differences
- `math.sqrt()` for the square root
- Basic Python loops (no NumPy)

## Future Enhancements

- Add support for NumPy arrays
- Add other distance metrics (Manhattan, Chebyshev, Cosine)
- Add unit tests with pytest
- Performance benchmarks

## License

MIT
