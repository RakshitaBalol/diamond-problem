from abc import ABC, abstractmethod

# -----------------------------
# Base Class A (Abstract)
# -----------------------------
class A(ABC):
    def __init__(self):
        # Shared state (must NOT be duplicated)
        self.state = "Shared A State"

    @abstractmethod
    def foo(self):
        pass


# -----------------------------
# Class B (uses A)
# -----------------------------
class B:
    def __init__(self, a: A):
        self.a = a  # reference to shared A

    def foo(self):
        return f"B implementation using {self.a.state}"


# -----------------------------
# Class C (uses A)
# -----------------------------
class C:
    def __init__(self, a: A):
        self.a = a  # reference to same shared A

    def foo(self):
        return f"C implementation using {self.a.state}"


# -----------------------------
# Class D (Diamond Resolver)
# -----------------------------
class D(A):
    def __init__(self):
        super().__init__()   # create ONE A object
        self.b = B(self)
        self.c = C(self)

    def foo(self):
        # Explicit ambiguity resolution
        b_result = self.b.foo()
        c_result = self.c.foo()
        return f"D combines -> [{b_result}] AND [{c_result}]"


# -----------------------------
# Runtime Polymorphism Test
# -----------------------------
if __name__ == "__main__":
    obj: A = D()    # Polymorphic reference
    print(obj.foo())
