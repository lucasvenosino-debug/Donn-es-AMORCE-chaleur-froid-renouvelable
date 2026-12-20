import unittest
from src.calculations import *
class Tests(unittest.TestCase):
 def test_need(self): self.assertEqual(annual_need_from_ratio(80,100),8000)
 def test_dju(self): self.assertEqual(degree_day_adjustment(8000,2400,2000),9600)
 def test_boiler(self): self.assertAlmostEqual(generator_input_kwh(9000,.9),10000)
 def test_pac(self): self.assertEqual(heat_pump_input_kwh(10000,4),2500)
 def test_cost(self): self.assertEqual(annual_energy_cost(1000,.2,100),300)
 def test_capex(self): self.assertEqual(annualized_capex(10000,0,10),1000)
 def test_emissions(self): self.assertEqual(emissions_kgco2e(1000,.05),50)
 def test_bad_efficiency(self):
  with self.assertRaises(ValueError): generator_input_kwh(100,0)
if __name__=='__main__': unittest.main()
