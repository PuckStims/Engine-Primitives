"""Desired contracts currently violated by executable components.

Expected failures are audit evidence. Convert them to ordinary assertions
when the corresponding hardening work is implemented.
"""

import unittest

from engine_primitives.agent import AgentEvent, AgentState, apply_event
from engine_primitives.core import MethodologyProfile, Provenance, ValidationError
from engine_primitives.evidence import Observation, synthesize
from engine_primitives.governance import ClaimPolicy, evaluate_claim


P = Provenance("synthetic", "audit", "1", "case")


class KnownDefectContracts(unittest.TestCase):
    @unittest.expectedFailure
    def test_zero_strength_support_is_ineligible(self):
        observations = [
            Observation("a", "claim", "group-a", 1, 0, .9, 1, P),
            Observation("b", "claim", "group-b", 1, 0, .9, 1, P),
        ]
        evidence = synthesize(observations, "claim")
        policy = ClaimPolicy(MethodologyProfile("audit", "1"), 2, .8, 0)
        self.assertFalse(evaluate_claim(evidence, "claim", policy).allowed)

    @unittest.expectedFailure
    def test_profile_parameters_are_snapshot_immutable(self):
        parameters = {"threshold": .3}
        profile = MethodologyProfile("audit", "1", parameters)
        parameters["threshold"] = .7
        self.assertEqual(profile.parameters["threshold"], .3)

    @unittest.expectedFailure
    def test_conflicting_repeated_event_id_fails(self):
        state = AgentState("agent", .2, "REST", (), "1")
        state = apply_event(state, AgentEvent("event", .5, P))
        with self.assertRaises(ValidationError):
            apply_event(state, AgentEvent("event", -.5, P))


if __name__ == "__main__":
    unittest.main()
