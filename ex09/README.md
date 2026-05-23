# ft_package

A sample test package built for the Python module 00.

## Installation

Build first, then install one of the produced artifacts:

```bash
python -m build
pip install ./dist/ft_package-0.0.1.tar.gz
# or
pip install ./dist/ft_package-0.0.1-py3-none-any.whl
```

## Usage

```python
from ft_package import count_in_list

print(count_in_list(["toto", "tata", "toto"], "toto"))  # 2
print(count_in_list(["toto", "tata", "toto"], "tutu"))  # 0
```

## API

### `count_in_list(lst, target) -> int`

Returns the number of times `target` appears in `lst`.
