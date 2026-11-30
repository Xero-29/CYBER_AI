import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import training_engine
from training_engine import _split_examples


class TrainingEngineTests(unittest.TestCase):
    def test_split_has_disjoint_train_validation_and_test(self):
        examples = [{"id": f"example-{index}"} for index in range(20)]
        train, validation, test = _split_examples(examples)
        groups = [{item["id"] for item in group} for group in (train, validation, test)]
        self.assertFalse(groups[0] & groups[1])
        self.assertFalse(groups[0] & groups[2])
        self.assertFalse(groups[1] & groups[2])
        self.assertEqual(set.union(*groups), {item["id"] for item in examples})

    def test_training_engine_refuses_when_disabled(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(training_engine, "TRAINING_RUN_LOG", Path(directory) / "runs.jsonl"):
                with self.assertRaises(PermissionError):
                    training_engine.train(
                        model_path="missing-model",
                        config_path="config/training.json",
                    )


if __name__ == "__main__":
    unittest.main()
