import json
import pathlib
import tempfile
import unittest
from unittest.mock import patch
from rea_video.flow_workflow import load_manifest, command, generate, Scene, main

class FlowWorkflowTests(unittest.TestCase):
    def test_plan_cli(self):
        self.assertEqual(main(['plan','examples/saas-bahu.json']),0)
    def test_examples(self):
        for name, duration in [('smoke-test',4),('saas-bahu',60),('aloo-patties',146)]:
            scenes=load_manifest(f'examples/{name}.json')
            self.assertEqual(sum(s.duration for s in scenes),duration)
    def test_dry_run_never_invokes_tools(self):
        with tempfile.TemporaryDirectory() as t, patch('rea_video.flow_workflow.subprocess.run') as run:
            generate([Scene(4,'example',4)],pathlib.Path(t)/'out','360p',None,None,False)
            run.assert_not_called()
            self.assertFalse((pathlib.Path(t)/'out').exists())
    def test_budget_required(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(ValueError): generate([Scene(4,'example',4)],pathlib.Path(t),'360p',None,3,True)
    def test_caps_and_no_shell(self):
        args=command(Scene(4,'test ; echo not executed',5),pathlib.Path('job'),'360p')
        self.assertEqual(args[:4],['gflow','video','t2v','test ; echo not executed'])
        self.assertEqual(args[args.index('--max-credits')+1],'5')
        self.assertEqual(args[args.index('--count')+1],'1')
    def test_pending_prevents_retry(self):
        with tempfile.TemporaryDirectory() as t, patch('rea_video.flow_workflow.check_tool'), patch('rea_video.flow_workflow.subprocess.run') as run:
            root=pathlib.Path(t); (root/'pending_01').touch()
            with self.assertRaises(RuntimeError): generate([Scene(4,'example',4)],root,'360p',None,4,True)
            run.assert_not_called()
    def test_resume_completed(self):
        with tempfile.TemporaryDirectory() as t, patch('rea_video.flow_workflow.check_tool'), patch('rea_video.flow_workflow.probe'), patch('rea_video.flow_workflow.subprocess.run') as run:
            root=pathlib.Path(t); (root/'scene_01.mp4').touch()
            generate([Scene(4,'example',4)],root,'360p',None,4,True)
            run.assert_not_called()
    def test_validation(self):
        with tempfile.TemporaryDirectory() as t:
            p=pathlib.Path(t)/'bad.json'; p.write_text(json.dumps({'scenes':[{'duration':60,'prompt':'x','max_credits':60}]}))
            with self.assertRaises(ValueError): load_manifest(p)

if __name__=='__main__': unittest.main()
