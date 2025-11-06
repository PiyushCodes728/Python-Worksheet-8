#Q1
import math
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
def distance(A, B):
    return math.sqrt((B.x - A.x)**2 + (B.y - A.y)**2)

def midpoint(A, B):
    return Point((A.x + B.x)/2, (A.y + B.y)/2)

def line_equation(A, B):
    m = (B.y - A.y) / (B.x - A.x)
    c = A.y - m * A.x
    return m, c

def reflection_point(A, B, C):
    m, c = line_equation(A, B)
    d = (C.x + (C.y - c) * m) / (1 + m**2)
    x_ref = 2*d - C.x
    y_ref = 2*d*m - C.y + 2*c
    return Point(x_ref, y_ref)

A = Point(2, 3)
B = Point(5, 7)
C = Point(6, 4)

print("Distance =", round(distance(A, B), 2))
M = midpoint(A, B)
print(f"Midpoint = ({M.x}, {M.y})")
m, c = line_equation(A, B)
print(f"Line Equation: y = {m}x + {c}")
R = reflection_point(A, B, C)
print(f"Reflected Point = ({R.x}, {R.y})")

#Q2.
import math
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def add(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2)

    def dot(self, other):
        return self.x * other.x + self.y * other.y

    def angle(self, other):
        cos_theta = self.dot(other) / (self.magnitude() * other.magnitude())
        return math.degrees(math.acos(cos_theta))

    def projection(self, other):
        dot_val = self.dot(other)
        mag_sq = other.magnitude()**2
        factor = dot_val / mag_sq
        return Vector(factor * other.x, factor * other.y)

# Example
A = Vector(2, 3)
B = Vector(1, 5)
C = Vector(4, -2)

R = A.add(B).add(C)
print(f"Resultant Vector R = ({R.x}, {R.y})")
print(f"|A| = {A.magnitude()}, |B| = {B.magnitude()}, |C| = {C.magnitude()}")
print("Dot Products: A·B =", A.dot(B), ", A·C =", A.dot(C), ", B·C =", B.dot(C))
print("Angle A-B =", round(A.angle(B), 2))
print("Angle A-C =", round(A.angle(C), 2))
print("Angle B-C =", round(B.angle(C), 2))
P = A.projection(B)
print(f"Projection of A on B = ({P.x}, {P.y})")

#Q3.
import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def segment_length(S, E):
    return math.sqrt((E.x - S.x)**2 + (E.y - S.y)**2)

def closest_point_on_segment(S, E, P):
    SE_x, SE_y = E.x - S.x, E.y - S.y
    SP_x, SP_y = P.x - S.x, P.y - S.y
    t = (SP_x * SE_x + SP_y * SE_y) / (SE_x**2 + SE_y**2)
    t = max(0, min(1, t))
    x_closest = S.x + t * SE_x
    y_closest = S.y + t * SE_y
    return Point(x_closest, y_closest)

def distance_point_to_segment(S, E, P):
    Q = closest_point_on_segment(S, E, P)
    return math.sqrt((P.x - Q.x)**2 + (P.y - Q.y)**2), Q

S = Point(1, 2)
E = Point(5, 6)
P = Point(4, 3)

print("Segment Length =", segment_length(S, E))
dist, Q = distance_point_to_segment(S, E, P)
print(f"Closest Point on Segment = ({Q.x}, {Q.y})")
print(f"Distance from P to Segment = {dist}")

#Q4.
def line_intersection(a1, b1, c1, a2, b2, c2):
    det = a1*b2 - a2*b1
    if det == 0:
        print("Lines are parallel or coincident.")
    else:
        x = (c1*b2 - c2*b1) / det
        y = (a1*c2 - a2*c1) / det
        print(f"Intersection point: ({x}, {y})")

# Example
line_intersection(1, -1, 0, 2, -1, 3)



    

