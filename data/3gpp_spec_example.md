# 3GPP TS 38.331 - Section 5.3.5: RRC Reconfiguration
The purpose of this procedure is to modify an RRC connection, e.g. to establish/modify/release RBs, to perform handover, to setup/modify/release measurements.

## 5.3.5.1 General
The network initiates the RRC reconnection procedure to a UE in RRC_CONNECTED.

## 5.3.5.2 Initiation
The network initiates the RRC reconfiguration procedure by sending the RRCReconfiguration message.
- If the procedure is for handover, the network sends the RRCReconfiguration message with a syncWithNextUpperLayer.
