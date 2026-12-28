"""Gregos corridos de Baruc (ver lm-gregos-corridos.py). Uso: python3 -I -X utf8 pesquisa/ferramentas/base/br-gregos-corridos.py"""
import os, runpy, sys
sys.argv = [__file__, 'br']
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lm-gregos-corridos.py'), run_name='__main__')
