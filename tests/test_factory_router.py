import math
import unittest
from types import SimpleNamespace

import torch

from routellm.evals.factory import derive_capability_label
from routellm.routers.factory import FactoryDifficultyRouter


class FakeTokenizer:
    def __call__(self, prompt, **kwargs):
        self.prompt = prompt
        self.kwargs = kwargs
        return {}


class FakeModel:
    def eval(self):
        return self

    def __call__(self, **kwargs):
        return SimpleNamespace(logits=torch.tensor([[0.0, 2.0]]))


class FactoryRouterTests(unittest.TestCase):
    def test_factory_router_preserves_the_routellm_score_contract(self):
        tokenizer = FakeTokenizer()
        router = FactoryDifficultyRouter(
            model=FakeModel(),
            tokenizer=tokenizer,
            calibration=lambda score: score * 0.5,
        )
        expected = math.exp(2.0) / (math.exp(0.0) + math.exp(2.0)) * 0.5
        self.assertAlmostEqual(
            router.calculate_strong_win_rate("change the parser"),
            expected,
            places=6,
        )
        self.assertTrue(tokenizer.kwargs["truncation"])

    def test_factory_labels_require_acceptance_evidence(self):
        self.assertEqual(
            derive_capability_label(
                {"acceptancePassed": False}, {"acceptancePassed": True}
            ),
            "strong_required",
        )
        with self.assertRaisesRegex(ValueError, "acceptance evidence"):
            derive_capability_label({}, {"acceptancePassed": True})


if __name__ == "__main__":
    unittest.main()
