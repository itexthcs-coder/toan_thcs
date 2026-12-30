import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang11_p4_b6_c8_hh6(self):
    # Goc A = (a*x + b)^o la goc nhon (0 < ax+b < 90), Goc B = (c*x + d)^o la goc tu (90 < cx+d < 180)
    a, b, c, d = random.choice([
        (5, 55, 5, 70),   # ax+b<90 => x<7; cx+d>90 => x>4 => x in {5, 6}
        (4, 62, 6, 66),   # 4x+62<90 => x<7; 6x+66>90 => x>4 => x in {5, 6}
        (3, 72, 5, 75),   # 3x+72<90 => x<6; 5x+75>90 => x>3 => x in {4, 5}
        (5, 60, 4, 78),   # 5x+60<90 => x<6; 4x+78>90 => x>3 => x in {4, 5}
    ])
    sols = [xv for xv in range(0, 40) if 0 < a * xv + b < 90 and 90 < c * xv + d < 180]
    noidungcauhoi = (
        'Cho hai góc có số đo tính theo số tự nhiên $x$ lần lượt là $\\widehat{M} = (%dx + %d)^\\circ$ và $\\widehat{N} = (%dx + %d)^\\circ$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tất cả các số tự nhiên $x$ sao cho $\\widehat{M}$ là góc nhọn và $\\widehat{N}$ là góc tù đồng thời.\n'
        '\\item Với mỗi giá trị $x$ tìm được ở câu a), hãy tính số đo cụ thể của $\\widehat{M}$ và $\\widehat{N}$.\n'
        '\\end{enumEX}'
    ) % (a, b, c, d)
    max_x_m = (90 - b) / a
    min_x_n = (90 - d) / c
    # Hien thi dang phan so hoac so nguyen sach se
    m_bound = str(int(max_x_m)) if max_x_m == int(max_x_m) else '\\dfrac{%d}{%d}' % (90 - b, a)
    n_bound = str(int(min_x_n)) if min_x_n == int(min_x_n) else '\\dfrac{%d}{%d}' % (90 - d, c)
    case_lines = '\\\\\n'.join(['- Với $x = %d$: $\\widehat{M} = %d^\\circ$ (góc nhọn), $\\widehat{N} = %d^\\circ$ (góc tù).' % (xv, a * xv + b, c * xv + d) for xv in sols])
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để $\\widehat{M}$ là góc nhọn thì $0 < %dx + %d < 90 \\Rightarrow %dx < %d \\Rightarrow x < %s$.\\\\\n'
        'Để $\\widehat{N}$ là góc tù thì $90 < %dx + %d < 180 \\Rightarrow %d < %dx < %d \\Rightarrow %s < x < \\dfrac{%d}{%d}$.\\\\\n'
        'Kết hợp hai điều kiện trên và vì $x$ là số tự nhiên nên $x \\in \\{%s\\}$.\n'
        '\\item Thay từng giá trị của $x$ ta có:\\\\\n%s\n'
        '\\end{enumEX}'
    ) % (a, b, a, 90 - b, m_bound, c, d, 90 - d, c, 180 - d, n_bound, 180 - d, c, ', '.join(str(xv) for xv in sols), case_lines)
    return _p4_wrap(noidungcauhoi, loigiai)
