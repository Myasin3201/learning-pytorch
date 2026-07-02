import torch

z = torch.zeros(5)
z1 = torch.zeros(4,6)
z2 = torch.zeros(4,5,6)

a = torch.ones(5)
a2 = torch.ones(5,6)
a3 = torch.ones(5,8,9)

s = torch.eye(6)

w = torch.rand(5)
q= torch.rand(5,6)
w = torch.randn(6,5)
q = torch.randn(5)

p = torch.randperm(6)
e = torch.range(0,50,step=2)

l = torch.linspace(5,6,40)
# l = torch.linspace(5,6) # step = 100
print(l)

p = torch.logspace(-10,10,50)
print(p)
print(p.size(1))
print(p.size(0))
print(p.size())
print(p.numel())
print(p.type(torch.ByteTensor()))