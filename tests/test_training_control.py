import json
import tempfile
import unittest
from pathlib import Path

from training_control import load_config, set_training, training_is_allowed
from training_dataset import load_dataset, dataset_report


class TrainingControlTests(unittest.TestCase):
    def make_config(self, directory):
        path = Path(directory) / "training.json"
        path.write_text(json.dumps({
            "schema_version": 1,
            "master_enabled": False,
            "modes": {
                "supervised_finetuning": {"enabled": False},
                "preference_optimization": {"enabled": False},
                "online_learning": {"enabled": False},
            },
        }), encoding="utf-8")
        return path

    def test_training_is_disabled_by_default(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_config(directory)
            self.assertFalse(training_is_allowed("supervised_finetuning", path))

    def test_enable_one_mode_and_global_disable(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.make_config(directory)
            set_training(enabled=True, mode="supervised_finetuning", path=path)
            self.assertTrue(training_is_allowed("supervised_finetuning", path))
            self.assertFalse(training_is_allowed("online_learning", path))
            set_training(enabled=False, path=path)
            self.assertFalse(training_is_allowed("supervised_finetuning", path))
            self.assertFalse(load_config(path)["master_enabled"])

    def test_unknown_mode_rejected(self):
        with self.assertRaises(ValueError):
            training_is_allowed("unknown", "unused.json")

    def test_examples_are_valid_but_not_approved_for_training(self):
        report = dataset_report()
        self.assertEqual(report["examples"], 3)
        self.assertEqual(report["trainable_examples"], 0)
        self.assertFalse(report["training_ready"])
        self.assertEqual(len(load_dataset()), 3)


if __name__ == "__main__":
    unittest.main()
