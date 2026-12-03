import yaml
import matplotlib.pyplot as plt

class Oscillator:
    def __init__(self,m,k,delta,x0=0,v0=0):
        self.m = m
        self.k = k
        self.delta = delta
        self.x = x0
        self.v = v0
        self.t=0

    def acceleration(self):
        return -(self.k*self.x)/(self.m)-2*self.delta*self.v
    def energy(self):
        return 0.5*self.m*(self.v**2) + 0.5*self.k*(self.x**2)
    def step(self,dt):
        a = self.acceleration()
        self.v += a*dt
        self.x +=self.v*dt
        self.t += dt

class Simulator:
    def __init__(self,filename):
        with open(filename,'r') as f:
            data = yaml.safe_load(f)
        self.osc = Oscillator(data['m'],data['k'],data['delta'],data['x0'],data['v0'])
        self.t_max = data['t_max']
        self.dt = data['dt']
        self.t_arr = []
        self.x_arr = []
        self.v_arr = []
        self.e_arr = []

    def run(self):
        for i in range(int(self.t_max/self.dt)+1):
            self.t_arr.append(self.osc.t)
            self.x_arr.append(self.osc.x)
            self.v_arr.append(self.osc.v)
            self.e_arr.append(self.osc.energy())
            self.osc.step(self.dt)
    def plot(self):
        fig, axs = plt.subplots(2, 2, figsize=(12, 8))

        axs[0,0].plot(self.t_arr,self.x_arr)
        axs[0,0].set_xlabel('t, с')
        axs[0,0].set_ylabel('x, м')
        axs[0, 0].grid(True)

        axs[0,1].plot(self.t_arr,self.v_arr)
        axs[0,1].set_xlabel('t, с')
        axs[0,1].set_ylabel('v, м/с')
        axs[0, 1].grid(True)

        axs[1,0].plot(self.t_arr,self.e_arr)
        axs[1,0].set_xlabel('t, с')
        axs[1,0].set_ylabel('E, Дж')
        axs[1, 0].grid(True)

        axs[1,1].plot(self.v_arr,self.x_arr)
        axs[1,1].set_xlabel('v, м/с')
        axs[1,1].set_ylabel('x, м')
        axs[1, 1].grid(True)

        plt.show()

if __name__ == "__main__":
    sim = Simulator("config.yaml")
    sim.run()
    sim.plot()