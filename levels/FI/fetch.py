"""Finland's lake levels: the same service and script as the river flows. usage: python3 levels/FI/fetch.py OUT.csv [PART PARTS]     (CC BY 4.0, no key, standard library only)"""
import os, subprocess, sys
sys.exit(subprocess.call([sys.executable, os.path.dirname(os.path.abspath(__file__)) + '/../../rivers/FI/fetch.py', 'level', *sys.argv[1:]]))
