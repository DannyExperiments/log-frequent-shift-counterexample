"""Finite integer replay of the exponent geometry and orbit-error bounds."""
from fractions import Fraction


def time(level):
    return 3 << (level + 8)


def canonical(index):
    return 2 * ((1 << index) - 1)


def centers(level):
    end = time(level)
    return [end, *(end - time(earlier) for earlier in range(1, level))]


def contribution(index, level, center):
    return level - max(0, center - index, index - center - level)


def replay():
    for level in range(1, 129):
        scale = 1 << (level + 8)
        assert scale // 4 > 2 * level + 4
        for center in centers(level):
            below = 1 << (center.bit_length() - 1)
            assert min(center - below, 2 * below - center) >= scale // 4
            assert contribution(center, level, center) == level
            assert contribution(center + level, level, center) == level
            assert contribution(center - level, level, center) == 0
            for offset in range(-4, 5):
                assert contribution(canonical(level) + offset, level, center) <= 0
        assert canonical(level + 1) - canonical(1) == (1 << (level + 2)) - 4
    print("PASS: dyadic separation, plateau height and canonical arithmetic through level 128.")
    for index in range(1, 4097):
        lower_bit = index & -index
        kind = lower_bit.bit_length()
        assert kind <= index and 2 ** kind <= 2 * index
        assert index % (1 << kind) == 1 << (kind - 1)
    for p in (1, 2, 3, 5):
        # At j=3, the actual hitting time and its differences all give the
        # same third-level reciprocal-product upper bound.
        for center in centers(3):
            assert Fraction(1, 2 ** contribution(center, 3, center)) ** p <= Fraction(1, 8 ** p)
    print("PASS: exact type assignments and worked-example reciprocal products.")
    print("Finite replay only. The proof supplies the infinite estimates.")


if __name__ == "__main__":
    replay()
