# WinContainers runtime test: Zigbee2MQTT

- Template: `Zigbee2MQTT` (`koenkk/zigbee2mqtt:latest` + `eclipse-mosquitto:2`)
- Tested: 2026-12-11
- Runtime: `wslc 3.0.5.0` (Linux containers under WSLC)
- Host: Windows 11 26H2 (10.0.26340)
- Change under test: the template now bundles an Mosquitto broker and
  documents the coordinator requirement.

## Procedure

1. Pulled `koenkk/zigbee2mqtt:latest` and `eclipse-mosquitto:2`.
2. Created network `z2m-test`, volumes `z2m_test_data` and `z2m_test_mq`.
3. Started Mosquitto as `z2m-mqtt` on the test network. Verified a publish /
   subscribe roundtrip from inside the broker container: the subscriber
   received the published message `hello`.
4. Started Zigbee2MQTT with a minimal `configuration.yaml` pointing at
   `mqtt://z2m-mqtt:1883`, frontend on 8080, and a TCP serial endpoint used as a
   stand-in for a coordinator.
5. Zigbee2MQTT exited with code 1 because no Zigbee coordinator is reachable at
   the configured serial endpoint. This is expected: WSLC does not support USB
   passthrough, so the adapter must be exposed over TCP (for example ser2net).
6. The broker dependency itself works; the bridge cannot complete startup
   without a coordinator.

## Result

BLOCKED - dependency fixed and verified, but a full run requires real Zigbee
hardware. The template note documents the TCP serial requirement.

## Cleanup

Removed containers `z2m-app` and `z2m-mqtt`, volumes `z2m_test_data`,
`z2m_test_mq`, the anonymous Mosquitto log volume, and network `z2m-test`.
