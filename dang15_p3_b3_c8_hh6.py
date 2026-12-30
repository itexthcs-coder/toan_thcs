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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang15_p3_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    ab_10 = random.choice([15, 22, 24, 28, 35])
    bc_10 = ab_10 + random.choice([12, 16, 20, 24])
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    bc_d = Decimal(str(bc_10)) / Decimal('10')
    diff_d = bc_d - ab_d
    perim_d = Decimal('2') * (ab_d + bc_d)
    half_p = ab_d + bc_d
    kq_str = _fmt_dec(ab_d)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.4,1.2);\n'
        '\\coordinate (B) at (2.0,2.3);\n'
        '\\coordinate (C) at (4.6,1.2);\n'
        '\\coordinate (D) at (2.0,0.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt] (1.13,1.84)--(1.27,1.66);\n'
        '\\draw[line width=0.9pt] (1.13,0.56)--(1.27,0.74);\n'
        '\\draw[line width=0.9pt] (3.22,1.86)--(3.32,1.68);\n'
        '\\draw[line width=0.9pt] (3.30,1.82)--(3.40,1.64);\n'
        '\\draw[line width=0.9pt] (3.22,0.54)--(3.32,0.72);\n'
        '\\draw[line width=0.9pt] (3.30,0.58)--(3.40,0.76);\n'
        '\\fill (A) circle (1pt) node[left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = (
        'Cho tứ giác $%s%s%s%s$ có các cặp cạnh bằng nhau được đánh dấu như hình vẽ dưới đây. '
        'Biết tổng độ dài bốn cạnh $%s%s + %s%s + %s%s + %s%s = %s\\text{ cm}$ và cạnh $%s%s$ dài hơn cạnh $%s%s$ là $%s\\text{ cm}$. '
        'Tính độ dài cạnh $%s%s$ (đơn vị: $\\text{cm}$).\\\\\n%s'
    ) % (pA, pB, pC, pD, pA, pB, pB, pC, pC, pD, pD, pA, _fmt_dec(perim_d), pB, pC, pA, pB, _fmt_dec(diff_d), pA, pB, tikz)
    loigiai = (
        'Theo kí hiệu trên hình vẽ ta có $%s%s = %s%s$ và $%s%s = %s%s$.\\\\\n'
        'Do đó tổng độ dài hai cạnh $%s%s + %s%s$ là: $\\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\\n'
        'Mà $%s%s - %s%s = %s\\text{ cm}$, nên độ dài cạnh $%s%s$ là: $\\dfrac{%s - %s}{2} = %s\\text{ (cm)}$.'
    ) % (pA, pB, pA, pD, pB, pC, pC, pD, pA, pB, pB, pC, _fmt_dec(perim_d), _fmt_dec(half_p), pB, pC, pA, pB, _fmt_dec(diff_d), pA, pB, _fmt_dec(half_p), _fmt_dec(diff_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
