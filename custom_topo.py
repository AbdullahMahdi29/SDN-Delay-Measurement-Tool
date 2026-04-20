from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import RemoteController
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel

class DelayTopo(Topo):
    def build(self):
        # Add hosts
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')

        # Add switches
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')
        s3 = self.addSwitch('s3')

        # Path 1: Direct but high delay (100ms)
        self.addLink(h1, s1)
        self.addLink(s1, s2, cls=TCLink, delay='100ms') 
        self.addLink(s2, h2)

        # Path 2: Via s3, low delay (10ms)
        self.addLink(s1, s3, cls=TCLink, delay='5ms')
        self.addLink(s3, s2, cls=TCLink, delay='5ms')

if __name__ == '__main__':
    setLogLevel('info')
    topo = DelayTopo()
    # Ensure correct Mininet topology creation and setup Ryu/POX controller
    net = Mininet(topo=topo, controller=RemoteController, link=TCLink)
    net.start()
    CLI(net)
    net.stop()
