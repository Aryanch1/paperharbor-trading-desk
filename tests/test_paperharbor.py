import importlib.util, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(folder,file):
    spec=importlib.util.spec_from_file_location(file,ROOT/folder/file); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class PaperHarborTests(unittest.TestCase):
    def test_scan_finds_breakout_and_quiet_day(self):
        m=load("paperharbor-scan","scan.py")
        r=m.scan("DEMO",[100+i*0.4 for i in range(24)]+[112])
        self.assertEqual(r["status"],"setup_found")
        self.assertIn("breakout",[s["strategy"] for s in r["setups"]])
        quiet=m.scan("DEMO",[100.0]*30)
        self.assertEqual(quiet["status"],"no_setup_today")
    def test_strategy_shelf_has_five_rules(self):
        m=load("paperharbor-strategies","strategies.py")
        self.assertEqual(len(m.shelf()["strategies"]),5)
        self.assertTrue(m.shelf("breakout")["paper_only"])
        with self.assertRaises(ValueError): m.shelf("moonshot")
    def test_backtest_reports_and_warns(self):
        m=load("paperharbor-backtest","backtest.py")
        r=m.backtest([100+((i*7)%13)-6+i*0.3 for i in range(120)])
        self.assertIn("flatter",r["warning"]); self.assertLessEqual(r["worst_drawdown_pct"],0)
    def test_simulate_is_deterministic(self):
        m=load("paperharbor-simulate","simulate.py")
        a=m.simulate(runs=1000); b=m.simulate(runs=1000)
        self.assertEqual(a,b); self.assertIn("not a prediction",a["warning"])
    def test_risk_limits_refuse(self):
        m=load("paperharbor-risk","risk.py")
        r=m.size_trade(100,95,110); self.assertEqual(r["shares"],20); self.assertTrue(r["paper_only"])
        with self.assertRaises(PermissionError): m.size_trade(100,95,risk_pct=2)
        with self.assertRaises(PermissionError): m.size_trade(100,95,open_positions=5)
        with self.assertRaises(ValueError): m.size_trade(100,105)
    def test_approval_seal_and_typed_symbol(self):
        m=load("paperharbor-approve","approve.py")
        packet=m.make_order("DEMO",20,100,95,110)
        self.assertEqual(m.approve(packet,"DEMO")["status"],"approved_for_paper_ledger")
        with self.assertRaises(PermissionError): m.approve(packet,"OTHER")
        packet["order"]["shares"]=999
        with self.assertRaises(PermissionError): m.approve(packet,"DEMO")
    def test_every_skill_has_help_entry(self):
        help_text=(ROOT/"paperharbor-help"/"SKILL.md").read_text()
        for folder in ROOT.glob("paperharbor-*"):
            if folder.name!="paperharbor-help": self.assertIn(folder.name,help_text)
if __name__=="__main__": unittest.main()
