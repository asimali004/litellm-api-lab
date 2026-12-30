import unittest
from project import Request, quote, dispatch, demo_requests
class BudgetBridgeTests(unittest.TestCase):
    def test_bounded_fallback_and_structured(self):
        report=dispatch(demo_requests(),200)
        rows=report['events']
        self.assertEqual([r['state'] for r in rows],['accepted','accepted','accepted','denied'])
        self.assertEqual([r.get('selected') for r in rows],['economy','backup','structured',None])
        self.assertEqual([r.get('fallback') for r in rows],[False,True,False,None])
        self.assertEqual(report['reserved_microdollars'],156)
        self.assertEqual(report['remaining_microdollars'],44)
        self.assertEqual(report['native_adapter_fixture'],'adapter-local')
        self.assertEqual(report['real_charges'],0)
        self.assertEqual(report['network_attempts'],0)
    def test_budget_boundary(self):
        req=Request('x','summary',1,1)
        bound=quote('economy',req)+quote('backup',req)
        self.assertEqual(dispatch([req],bound-1,probe=False)['events'][0]['state'],'denied')
        self.assertEqual(dispatch([req],bound,probe=False)['remaining_microdollars'],0)
    def test_fallback_exhaustion_charges_once(self):
        req=Request('both unavailable','summary',1,1,True,True)
        bound=quote('economy',req)+quote('backup',req)
        result=dispatch([req,req],bound,probe=False)
        self.assertEqual([r['state'] for r in result['events']],['failed','denied'])
        self.assertEqual([r['charged'] for r in result['events']],[bound,0])
        self.assertEqual(result['reserved_microdollars'],bound)
        self.assertEqual(result['remaining_microdollars'],0)
    def test_no_double_count_and_deterministic(self):
        requests=demo_requests()
        first=dispatch(requests,200,probe=False)
        second=dispatch(requests,200,probe=False)
        self.assertEqual(first,second)
        self.assertEqual(sum(r['charged'] for r in first['events']),first['reserved_microdollars'])
        self.assertEqual(dispatch([],0,probe=False)['events'],[])
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):Request('x','unknown',1,1)
        with self.assertRaises(ValueError):Request('x','summary',0,1)
        with self.assertRaises(ValueError):dispatch([], -1)
if __name__=='__main__':unittest.main()
