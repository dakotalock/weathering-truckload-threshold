import itertools
import random
import unittest
from fractions import Fraction as F
from math import ceil
from haul import optimize


class Tests(unittest.TestCase):
    def test_pooling(self):
        self.assertEqual(optimize([(6,15)],20,120).gain,0)
        both=optimize([(6,15),(6,15)],20,120)
        self.assertEqual((both.gain,both.trips,both.tonnes),(60,1,12))

    def test_tie_and_second_trip(self):
        self.assertEqual(optimize([(8,15)],20,120).trips,0)
        self.assertEqual(optimize([(27,15)],20,120).tonnes,20)
        self.assertEqual(optimize([(29,15)],20,120).tonnes,29)

    def test_heterogeneous_and_cap(self):
        x=optimize([(8,5),(4,15),(3,-10)],5,12,7)
        self.assertEqual((x.gain,x.allocation),(53,(1,4,0)))

    def test_fractional(self):
        x=optimize([("2.75","4.5")],"2.5",2)
        self.assertEqual(x.tonnes,F("2.5"))
        self.assertEqual(x.gain,F("9.25"))

    def test_invalid(self):
        for args in [([(1,2)],0,1),([(1,2)],1,-1),([(-1,2)],1,1),([(1,2)],1,1,-1)]:
            with self.assertRaises(ValueError):
                optimize(*args)

    def test_350_small_integer_plans(self):
        rng=random.Random(84)
        for _ in range(350):
            rows=[(rng.randint(0,5),rng.randint(-4,9)) for __ in range(rng.randint(1,4))]
            Q,B,H=rng.randint(1,6),rng.randint(0,15),rng.randint(0,16)
            choices=[x for x in itertools.product(*(range(s+1) for s,m in rows)) if sum(x)<=H]
            best=max(sum(xi*m for xi,(s,m) in zip(x,rows))-B*ceil(F(sum(x),Q)) for x in choices)
            got=optimize(rows,Q,B,H)
            self.assertEqual(got.gain,best)
            self.assertIn(got.allocation,choices)
            self.assertEqual(sum(xi*m for xi,(s,m) in zip(got.allocation,rows))-B*got.trips,best)


if __name__=="__main__":
    unittest.main()
