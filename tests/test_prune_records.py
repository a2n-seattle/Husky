import os
import sys
import tempfile
import unittest
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from apis.snippets.pruneRecords import pruneRecords


class PruneRecordsTest(unittest.TestCase):
    today = date(2026, 12, 29)

    def _createRecord(self, directory, filename):
        path = os.path.join(directory, filename)
        with open(path, "w", encoding = "utf-8") as file:
            file.write("v1.0")
        return path

    def testDeletesOldRecordWhenNewerRecordExists(self):
        with tempfile.TemporaryDirectory() as dataDir:
            oldPath = self._createRecord(dataDir, "20250101_Vocals 1_Alice.osc")
            newPath = self._createRecord(dataDir, "20261201_Vocals 1_Alice.osc")

            deleted = pruneRecords(dataDir, today = self.today)

            self.assertEqual(deleted, [oldPath])
            self.assertFalse(os.path.exists(oldPath))
            self.assertTrue(os.path.exists(newPath))

    def testKeepsOnlyRecordEvenWhenItIsOld(self):
        with tempfile.TemporaryDirectory() as dataDir:
            oldPath = self._createRecord(dataDir, "20200101_Vocals 1_Alice.osc")

            deleted = pruneRecords(dataDir, today = self.today)

            self.assertEqual(deleted, [])
            self.assertTrue(os.path.exists(oldPath))

    def testKeepsNewestRecordWhenAllRecordsAreOld(self):
        with tempfile.TemporaryDirectory() as dataDir:
            olderPath = self._createRecord(dataDir, "20240101_A_Bob.osc")
            newestPath = self._createRecord(dataDir, "20240201_A_Bob.osc")

            deleted = pruneRecords(dataDir, today = self.today)

            self.assertEqual(deleted, [olderPath])
            self.assertFalse(os.path.exists(olderPath))
            self.assertTrue(os.path.exists(newestPath))

    def testKeepsRecordExactlyAtAgeLimit(self):
        with tempfile.TemporaryDirectory() as dataDir:
            boundary = self.today - timedelta(days = 90)
            older = boundary - timedelta(days = 1)
            olderPath = self._createRecord(dataDir, older.strftime("%Y%m%d") + "_A_Bob.osc")
            boundaryPath = self._createRecord(dataDir, boundary.strftime("%Y%m%d") + "_A_Bob.osc")

            deleted = pruneRecords(dataDir, today = self.today)

            self.assertEqual(deleted, [olderPath])
            self.assertFalse(os.path.exists(olderPath))
            self.assertTrue(os.path.exists(boundaryPath))

    def testKeepsRecentRecords(self):
        with tempfile.TemporaryDirectory() as dataDir:
            firstPath = self._createRecord(dataDir, (self.today - timedelta(days = 30)).strftime("%Y%m%d") + "_A_Bob.osc")
            secondPath = self._createRecord(dataDir, (self.today - timedelta(days = 1)).strftime("%Y%m%d") + "_A_Bob.osc")

            deleted = pruneRecords(dataDir, today = self.today)

            self.assertEqual(deleted, [])
            self.assertTrue(os.path.exists(firstPath))
            self.assertTrue(os.path.exists(secondPath))

    def testPrunesGroupsIndependently(self):
        with tempfile.TemporaryDirectory() as dataDir:
            groupAOld = self._createRecord(dataDir, "20250101_A_Alice.osc")
            groupANew = self._createRecord(dataDir, "20260101_A_Alice.osc")
            groupBOld = self._createRecord(dataDir, "20200101_B_Bob.osc")
            groupCOld = self._createRecord(dataDir, "20250101_C_Carol.osc")
            groupCNew = self._createRecord(dataDir, "20260101_C_Carol.osc")

            deleted = pruneRecords(dataDir, today = self.today)

            self.assertEqual(set(deleted), {groupAOld, groupCOld})
            self.assertFalse(os.path.exists(groupAOld))
            self.assertTrue(os.path.exists(groupANew))
            self.assertTrue(os.path.exists(groupBOld))
            self.assertFalse(os.path.exists(groupCOld))
            self.assertTrue(os.path.exists(groupCNew))

    def testHandlesUnderscoresInNames(self):
        with tempfile.TemporaryDirectory() as dataDir:
            oldPath = self._createRecord(dataDir, "20200101_Vocals 1_John_Doe.osc")
            newPath = self._createRecord(dataDir, "20261201_Vocals 1_John_Doe.osc")

            deleted = pruneRecords(dataDir, today = self.today)

            self.assertEqual(deleted, [oldPath])
            self.assertTrue(os.path.exists(newPath))

    def testIgnoresUnrecognizedFiles(self):
        with tempfile.TemporaryDirectory() as dataDir:
            keptPaths = [
                self._createRecord(dataDir, "__init__.py"),
                self._createRecord(dataDir, "notes.txt"),
                self._createRecord(dataDir, "20200101_A_Bob.txt"),
                self._createRecord(dataDir, "20261399_A_Bob.osc"),
                self._createRecord(dataDir, "20200101_A_Bob.osc.bak"),
            ]
            os.mkdir(os.path.join(dataDir, "20200101_A_Directory.osc"))

            deleted = pruneRecords(dataDir, today = self.today)

            self.assertEqual(deleted, [])
            for path in keptPaths:
                self.assertTrue(os.path.exists(path))

    def testMissingDirectoryReturnsEmptyList(self):
        with tempfile.TemporaryDirectory() as parentDir:
            deleted = pruneRecords(os.path.join(parentDir, "missing"), today = self.today)
            self.assertEqual(deleted, [])


if __name__ == "__main__":
    unittest.main()
