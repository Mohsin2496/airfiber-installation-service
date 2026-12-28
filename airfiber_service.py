"""Synthetic fixed wireless order, installation and maintenance checklist. Python 3."""
def next_action(order_confirmed, installed, rf_stable, activated, wan_ip,
                wired_ok, wifi_ok, customer_retest):
    checks = [
        (order_confirmed, "Confirm customer plan and serviceability before installation"),
        (installed, "Schedule installation and check equipment placement"),
        (rf_stable, "Investigate radio link quality and placement"),
        (activated, "Verify activation and provisioning records"),
        (wan_ip, "Check WAN addressing and DHCP"),
        (wired_ok, "Test gateway reachability, DNS and upstream service"),
        (wifi_ok, "Check local Wi-Fi coverage and interference"),
        (customer_retest, "Repeat the original customer task before closing"),
    ]
    return next((action for passed, action in checks if not passed),
                "Service verified: document results and hand over")


if __name__ == "__main__":
    # Exercise each stage independently, then test a successful handover.
    expected = ["Confirm", "Schedule", "Investigate", "Verify", "Check WAN",
                "Test gateway", "Check local", "Repeat", "Service verified"]
    for stage, prefix in enumerate(expected):
        inputs = [i != stage for i in range(8)]
        result = next_action(*inputs)
        assert result.startswith(prefix)
        print(stage + 1, result)
    assert next_action(True, True, False, True, False, False, False, False).startswith("Investigate")
