import pytest  
from jarvis_v6.core.kernel import Kernel  
  
@pytest.fixture  
def kernel():  
    k = Kernel()          
    k.boot()              
    yield k             
    k.shutdown()  