"""Estonia's lake levels: same fetch as the rivers, level half.
usage: python3 levels/EE/fetch.py level DAYS.csv"""
import os, runpy, sys
sys.argv = [sys.argv[0], 'level', sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]]
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../rivers/EE/fetch.py'), run_name='__main__')
