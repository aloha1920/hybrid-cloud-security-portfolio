import importlib.util
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("network-cidr-validation.py")
SPEC = importlib.util.spec_from_file_location("network_cidr_validation", SCRIPT)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class NetworkCIDRValidationTests(unittest.TestCase):
    def test_m02_proposals_are_inside_recorded_vpc(self):
        results, _ = VALIDATOR.validate_m02_proposals()
        self.assertTrue(
            all(item["inside_recorded_vpc"] for item in results.values())
        )

    def test_m02_proposals_do_not_overlap_recorded_subnets(self):
        results, _ = VALIDATOR.validate_m02_proposals()
        self.assertTrue(
            all(not item["overlaps_recorded_subnets"] for item in results.values())
        )

    def test_m02_proposals_do_not_overlap_each_other(self):
        _, proposed_pairs = VALIDATOR.validate_m02_proposals()
        self.assertEqual(proposed_pairs, [])

    def test_overlap_detection_finds_partial_overlap(self):
        networks = {
            "large": "10.0.0.0/24",
            "small": "10.0.0.128/25",
        }
        self.assertEqual(
            VALIDATOR.find_overlaps(networks),
            [("large", "small")],
        )

    def test_non_overlapping_networks_are_accepted(self):
        networks = {
            "network_a": "10.0.0.0/24",
            "network_b": "10.0.1.0/24",
        }
        self.assertEqual(VALIDATOR.find_overlaps(networks), [])

    def test_invalid_noncanonical_cidr_is_rejected(self):
        with self.assertRaises(ValueError):
            VALIDATOR.network("10.0.0.1/24")


class CrossNetworkValidationTests(unittest.TestCase):
    def test_all_known_leaf_networks_have_no_overlaps(self):
        overlaps = VALIDATOR.validate_all_known_leaf_networks()
        self.assertEqual(overlaps, [])

    def test_parent_vpc_is_not_in_flat_leaf_inventory(self):
        networks = VALIDATOR.all_known_leaf_networks()
        self.assertNotIn("m02-vpc", networks)
        self.assertNotIn(VALIDATOR.M02_VPC, networks.values())

    def test_stored_service_cidr_is_included(self):
        networks = VALIDATOR.all_known_leaf_networks()
        self.assertIn(
            "local:minikube_stored_service_cidr",
            networks,
        )
        self.assertEqual(
            networks["local:minikube_stored_service_cidr"],
            "10.96.0.0/12",
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)
