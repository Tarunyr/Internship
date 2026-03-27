from mininet.topo import Topo

class AutoEthTopo(Topo):
    def build(self):
        # Create switch
        s1 = self.addSwitch('s1')

        # Create hosts (ECUs)
        h1 = self.addHost('h1')  # AVTP ECU
        h2 = self.addHost('h2')  # gPTP ECU
        h3 = self.addHost('h3')  # UDP ECU
        attacker = self.addHost('attacker')  # Attack node

        # Add links
        self.addLink(h1, s1)
        self.addLink(h2, s1)
        self.addLink(h3, s1)
        self.addLink(attacker, s1)

topos = {'autoeth': (lambda: AutoEthTopo())}
