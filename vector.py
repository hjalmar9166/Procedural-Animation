import math

def add(u, v):
    """
    Add two 2D tuple vectors.
    :u tuple: First vector.
    :v tuple: Second vector.
    """
    return (u[0] + v[0], u[1] + v[1])

def sub(u, v):
    """
    Subtract a 2D tuple vectors from another.
    :u tuple: First vector.
    :v tuple: Second vector.
    """
    return (u[0] - v[0], u[1] - v[1])

def norm(v):
    """
    Get the norm of a 2D tuple vector.
    :v tuple: Vector.
    """
    return math.sqrt((v[0] ** 2) + (v[1] ** 2))

def normalise(v):
    """
    Normalise a 2D tuple vector.
    :v tuple: Vector.
    """
    return (v[0]/norm(v), v[1]/norm(v))

def mul(t, v):
    """
    Multiply 2D tuple vector by a scalar.
    :t float: Scalar value.
    :v tuple: Vector.
    """
    return (t * v[0], t * v[1])

def dot(u, v):
    """
    Calculate the dot product of two 2D tuple vectors.
    :u tuple: First vector.
    :v tuple: Second vector.
    :return float: The value of the dot product.
    """
    return u[0]*v[0] + u[1]*v[1]

def rotate(angle, v):
    """
    Rotate the 2D tupel vector by given angle.
    :angle float: Angle of rotation.
    :v tuple: Vector.
    :return tuple: Vector resulting from the rotation.
    """
    sn = math.sin(angle)
    cs = math.cos(angle)
    x = v[0]*cs - v[1]*sn
    y = v[0]*sn + v[1]*cs
    return (x, y)

def angle(u, v):
    """
    Finds the angle between two 2D tuple vectors.
    :u tuple: First vector.
    :v tuple: Second vector.
    :return float: The internal angle between the vetors.
    """
    return math.acos(dot(u, v) / (norm(u) * norm(v)))
