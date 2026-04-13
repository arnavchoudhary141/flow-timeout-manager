from pox.core import core
import pox.openflow.libopenflow_01 as of
import time

log = core.getLogger()

flow_table = {}

IDLE_TIMEOUT = 10
HARD_TIMEOUT = 30

BLOCKED_IP = "10.0.0.2"   # h2


def install_flow(event, packet, out_port):
    msg = of.ofp_flow_mod()

    msg.match = of.ofp_match.from_packet(packet)

    msg.idle_timeout = IDLE_TIMEOUT
    msg.hard_timeout = HARD_TIMEOUT

    msg.actions.append(of.ofp_action_output(port=out_port))

    # Enable flow removed event
    msg.flags = of.OFPFF_SEND_FLOW_REM

    msg.data = event.ofp

    event.connection.send(msg)

    flow_id = str(msg.match)
    flow_table[flow_id] = time.time()

    log.info(f"Flow installed: {flow_id}")


def _handle_PacketIn(event):
    packet = event.parsed

    if not packet.parsed:
        return

    ip_packet = packet.find('ipv4')

    # BLOCK traffic from h2
    if ip_packet and ip_packet.srcip.toStr() == BLOCKED_IP:
        log.info(f"Blocked traffic from {BLOCKED_IP}")

        msg = of.ofp_flow_mod()
        msg.match.dl_type = 0x0800
        msg.match.nw_src = ip_packet.srcip

        msg.idle_timeout = IDLE_TIMEOUT
        msg.hard_timeout = HARD_TIMEOUT
        msg.flags = of.OFPFF_SEND_FLOW_REM

        event.connection.send(msg)
        return

    dst = packet.dst
    src = packet.src
    dpid = event.dpid

    if not hasattr(core, 'mac_to_port'):
        core.mac_to_port = {}

    if dpid not in core.mac_to_port:
        core.mac_to_port[dpid] = {}

    core.mac_to_port[dpid][src] = event.port

    if dst not in core.mac_to_port[dpid]:
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg)
        return

    out_port = core.mac_to_port[dpid][dst]

    install_flow(event, packet, out_port)


def _handle_FlowRemoved(event):
    flow_id = str(event.ofp.match)

    if flow_id in flow_table:
        duration = time.time() - flow_table[flow_id]
        log.info(f"Flow expired: {flow_id}, lived {duration:.2f}s")
        del flow_table[flow_id]


def launch():
    def start_switch(event):
        log.info("Switch connected")

    core.openflow.addListenerByName("ConnectionUp", start_switch)
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    core.openflow.addListenerByName("FlowRemoved", _handle_FlowRemoved)

    log.info("Flow Timeout Manager Controller Running")
