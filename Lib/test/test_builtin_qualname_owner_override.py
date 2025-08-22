import types
import unittest
from _testcapi import builtin_method_qualname_owner_override_make_cfunction as make_cfunction

class TestBuiltinQualnameOwnerOverride(unittest.TestCase):
    def test_free_function_owner_none(self):
        holder = object()
        # attach __objclass__ = None to the holder (needs a user-defined object)
        class H: pass
        h = H()
        h.__objclass__ = None
        f = make_cfunction(h)   # m_self = h, module = None
        self.assertEqual(f.__qualname__, "f")  # no prefix

    def test_owner_is_type(self):
        class Owner: pass
        class H: pass
        h = H()
        h.__objclass__ = Owner
        f = make_cfunction(h)
        self.assertEqual(f.__qualname__, f"{Owner.__qualname__}.f")

    def test_owner_is_module(self):
        import types as _types
        mod = types.ModuleType("mymod")
        class H: pass
        h = H()
        h.__objclass__ = mod
        f = make_cfunction(h)
        self.assertEqual(f.__qualname__, "f")  # module → bare name

    def test_owner_other_falls_back(self):
        class Holder: pass
        h = Holder()
        h.__objclass__ = 123  # ignored
        f = make_cfunction(h)
        # Falls back to type(m_self).__qualname__ + ".f"
        self.assertEqual(f.__qualname__, f"{type(h).__qualname__}.f")

if __name__ == "__main__":
    unittest.main()
