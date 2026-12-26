import Pyro4

@Pyro4.expose
class Chain:
    def __init__(self, name, next_server):
        self.name = str(name)
        self.next_serverName = str(next_server)
        self.next_server = None

    def process(self, message):
        if self.next_server is None:
            uri = "PYRONAME:example.chainTopology." + self.next_serverName
            self.next_server = Pyro4.Proxy(uri)

        if self.name in message:
            print("Back at %s; the chain is closed!" % self.name)
            return ["complete at " + self.name]

        print("%s forwarding the message to the object %s" %
              (self.name, self.next_serverName))
        message.append(self.name)
        result = self.next_server.process(message)
        result.insert(0, "passed on from " + self.name)
        return result
