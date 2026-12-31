import math


def validate_model(data):
    def vector(row, size):
        return isinstance(row, list) and len(row) == size and all(
            type(x) in (int, float) and math.isfinite(x) for x in row
        )
    rows = data.get("weights")
    if (not vector(data.get("bias"), 10) or not isinstance(rows, list)
            or len(rows) != 10 or not all(vector(row, 64) for row in rows)):
        raise ValueError("Expected ten finite 64-feature weight rows and ten biases")
