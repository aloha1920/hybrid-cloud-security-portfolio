#!/usr/bin/env python3
"""Validate documented M02/M11 CIDR proposals without touching infrastructure."""

from ipaddress import ip_network


EXISTING_M02_SUBNETS = {
    "existing-1": "172.31.0.0/20",
    "existing-2": "172.31.16.0/20",
    "existing-3": "172.31.32.0/20",
}

PROPOSED_M02_SUBNETS = {
    "app_a": "172.31.48.0/24",
    "app_b": "172.31.49.0/24",
    "data_a": "172.31.50.0/24",
    "data_b": "172.31.51.0/24",
}

M02_VPC = "172.31.0.0/16"

M11_PROPOSED_CLOUD_SUBNETS = {
    "public_a": "10.20.10.0/24",
    "application_a": "10.20.20.0/24",
    "management_a": "10.20.30.0/24",
    "data_a": "10.20.40.0/24",
}

M11_PROPOSED_ON_PREMISES = {
    "enterprise_services": "10.10.10.0/24",
    "management": "10.10.20.0/24",
    "kubernetes_workloads": "10.10.30.0/24",
    "observability": "10.10.40.0/24",
    "iot_ot_simulation": "10.10.50.0/24",
    "vpn_transit": "10.10.254.0/30",
}


def network(value):
    """Parse a CIDR strictly; reject host bits and malformed values."""
    return ip_network(value, strict=True)


def find_overlaps(named_networks):
    """Return all overlapping pairs in mapping order."""
    items = list(named_networks.items())
    overlaps = []

    for index, (name_a, cidr_a) in enumerate(items):
        net_a = network(cidr_a)

        for name_b, cidr_b in items[index + 1:]:
            net_b = network(cidr_b)

            if net_a.version == net_b.version and net_a.overlaps(net_b):
                overlaps.append((name_a, name_b))

    return overlaps


def validate_m02_proposals():
    """Check M02 proposed subnets against the recorded VPC and subnets."""
    vpc = network(M02_VPC)
    existing = {
        name: network(cidr)
        for name, cidr in EXISTING_M02_SUBNETS.items()
    }
    proposed = {
        name: network(cidr)
        for name, cidr in PROPOSED_M02_SUBNETS.items()
    }

    results = {}

    for name, candidate in proposed.items():
        inside_vpc = candidate.subnet_of(vpc)
        overlaps_existing = [
            existing_name
            for existing_name, existing_net in existing.items()
            if candidate.overlaps(existing_net)
        ]

        results[name] = {
            "inside_recorded_vpc": inside_vpc,
            "overlaps_recorded_subnets": overlaps_existing,
        }

    proposed_pairs = find_overlaps(PROPOSED_M02_SUBNETS)

    return results, proposed_pairs


def main():
    results, proposed_pairs = validate_m02_proposals()

    print("M02 CIDR validation (recorded assessment data only)")
    for name, result in results.items():
        print(
            f"{name}: inside_vpc={result['inside_recorded_vpc']}, "
            f"overlaps_existing={result['overlaps_recorded_subnets']}"
        )

    print(f"Proposed M02 subnet pair overlaps: {proposed_pairs}")
    print(
        "M11 cloud proposal overlaps internally: "
        f"{find_overlaps(M11_PROPOSED_CLOUD_SUBNETS)}"
    )
    print(
        "M11 on-prem/VPN proposal overlaps internally: "
        f"{find_overlaps(M11_PROPOSED_ON_PREMISES)}"
    )
    print(
        "All known leaf-network cross-overlaps: "
        f"{validate_all_known_leaf_networks()}"
    )
    print("LIMITATION: no live AWS, Kubernetes, on-premises or VPN state was queried.")
    print("STATUS: planning validation only; NOT deployment approval.")


# Observed local networks and stored Kubernetes Service CIDR metadata.
LOCAL_NETWORKS = {
    "wsl_host": "172.25.96.0/20",
    "docker_bridge": "172.17.0.0/16",
    "docker_mqtt_lab": "172.18.0.0/16",
    "minikube_docker_network": "192.168.49.0/24",
    "m08_netpol_test_docker_network": "192.168.58.0/24",
    "minikube_stored_service_cidr": "10.96.0.0/12",
}


def all_known_leaf_networks():
    """Combine known leaf networks; exclude the M02 parent VPC intentionally."""
    networks = {}
    networks.update({f"local:{k}": v for k, v in LOCAL_NETWORKS.items()})
    networks.update({f"m02-existing:{k}": v for k, v in EXISTING_M02_SUBNETS.items()})
    networks.update({f"m02-proposed:{k}": v for k, v in PROPOSED_M02_SUBNETS.items()})
    networks.update({f"m11-cloud:{k}": v for k, v in M11_PROPOSED_CLOUD_SUBNETS.items()})
    networks.update({f"m11-onprem-vpn:{k}": v for k, v in M11_PROPOSED_ON_PREMISES.items()})
    return networks


def validate_all_known_leaf_networks():
    """Find overlaps among known networks, excluding intentional VPC containment."""
    return find_overlaps(all_known_leaf_networks())


if __name__ == "__main__":
    main()
