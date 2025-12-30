import sys
import os

# Add src to python path to allow imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from optimizer.optimizer import run_optimization

if __name__ == "__main__":
    run_optimization()
