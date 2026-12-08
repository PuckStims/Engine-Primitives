import unittest
from datetime import date,timedelta
from engine_primitives.core import Provenance
from engine_primitives.relations import cyclic_distance,relation_matches
from engine_primitives.temporal import TemporalSignal,build_series

# Independent assertions for periodic distance and centered moving-window arithmetic.
P=Provenance("synthetic","mathematical_contract","1.0","case")

class MathematicalContracts(unittest.TestCase):
    def test_cyclic_distance_and_tolerance(self):
        self.assertEqual(cyclic_distance(9.5,.5,10),1)
        self.assertEqual(cyclic_distance(1,6,10),5)
        self.assertTrue(relation_matches(9.5,.5,10,1,0))
        self.assertFalse(relation_matches(9.5,.5,10,2,0))
    def test_centered_series_and_residual(self):
        start=date(2025,1,1)
        signal=TemporalSignal("impulse",start+timedelta(days=2),start+timedelta(days=2),"trigger",.9,.8,P)
        rows=build_series([signal],start,start+timedelta(days=4),3,5)
        self.assertEqual([round(x.raw,5) for x in rows],[0,0,.9,0,0])
        self.assertEqual([round(x.smooth,5) for x in rows],[0,.3,.3,.3,0])
        self.assertEqual([round(x.baseline,5) for x in rows],[.3,.225,.18,.225,.3])
        self.assertEqual([round(x.residual,5) for x in rows],[-.3,.075,.12,.075,-.3])
        self.assertEqual(rows[2].trigger,.9)
        self.assertEqual(rows[2].structural,0)

if __name__=="__main__":unittest.main()
