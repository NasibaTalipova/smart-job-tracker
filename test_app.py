import os,tempfile,unittest
from fastapi.testclient import TestClient
from app import app
class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); os.environ["TRACKER_DB"]=self.tmp.name+"/database.sqlite"; self.c=TestClient(app)
    def tearDown(self): self.tmp.cleanup(); os.environ.pop("TRACKER_DB",None)
    def test_create_update_list(self):
        r=self.c.post("/jobs",json={"company":"Demo","role":"Engineer"}); self.assertEqual(r.status_code,201); i=r.json()["id"]
        self.assertEqual(self.c.patch(f"/jobs/{i}",json={"status":"interview"}).status_code,200)
        self.assertEqual(self.c.get("/jobs").json()[0]["status"],"interview")
    def test_bad_status(self): self.assertEqual(self.c.post("/jobs",json={"company":"X","role":"R","status":"no"}).status_code,422)
    def test_missing(self): self.assertEqual(self.c.patch("/jobs/99",json={"status":"closed"}).status_code,404)
    def test_ui(self): self.assertIn("Smart Job Tracker",self.c.get("/").text)
if __name__=="__main__": unittest.main()
