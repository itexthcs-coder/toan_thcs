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


def bt_dang9_p4_b6_c8_hh6(self):
    pts = random.choice([('A', 'B', 'C', 'D'), ('M', 'N', 'P', 'Q')])
    pA, pB, pC, pD = pts
    a = random.choice([110, 115, 120])
    b = random.choice([105, 112, 118])
    d = random.choice([60, 65, 70])
    c = 360 - a - b - d
    # Check 0 < c < 90: max a+b+d = 120+118+70=308 => c>=52; min = 110+105+60=275 => c<=85
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (A) at (0.8,1.5);\n'
        '\\coordinate (B) at (3.2,1.5);\n'
        '\\draw[line width=1pt] (D)--(C)--(B)--(A)--cycle;\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = (
        'Cho hình thang $%s%s%s%s$ như hình vẽ dưới đây. Biết khi đo ba góc của hình thang ta được $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$ và tổng số đo bốn góc của tứ giác bằng $360^\\circ$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo góc $\\widehat{%s}$ còn lại của hình thang.\n'
        '\\item Kể tên các góc nhọn, các góc tù trong bốn góc của hình thang $%s%s%s%s$, sau đó tính tổng số đo các góc nhọn và tổng số đo các góc tù.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pA, a, pB, b, pD, d, tikz, pC, pA, pB, pC, pD)
    sum_nhon = c + d
    sum_tu = a + b
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số đo góc $\\widehat{%s}$ là: $360^\\circ - (%d^\\circ + %d^\\circ + %d^\\circ) = 360^\\circ - %d^\\circ = %d^\\circ$.\n'
        '\\item Trong bốn góc của hình thang:\\\\\n'
        '- Hai góc nhọn (nhỏ hơn $90^\\circ$) là $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$; tổng của chúng bằng: $%d^\\circ + %d^\\circ = %d^\\circ$.\\\\\n'
        '- Hai góc tù (lớn hơn $90^\\circ$ và nhỏ hơn $180^\\circ$) là $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$; tổng của chúng bằng: $%d^\\circ + %d^\\circ = %d^\\circ$.\n'
        '\\end{enumEX}'
    ) % (pC, a, b, d, a + b + d, c, pC, c, pD, d, c, d, sum_nhon, pA, a, pB, b, a, b, sum_tu)
    return _p4_wrap(noidungcauhoi, loigiai)
