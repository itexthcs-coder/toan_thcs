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


def bt_dang14_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'C'], 4)
    pA, pC, pM, pB = pts
    a_val = random.choice([1, 2])
    length = random.choice([6, 8])
    b_val = a_val + length
    m_val = a_val + length // 2
    c_val = a_val + 2
    ac = 2
    cm = m_val - c_val
    new_a = a_val - m_val
    new_b = b_val - m_val
    xA = round(a_val * 0.65, 2)
    xC = round(c_val * 0.65, 2)
    xB = round(b_val * 0.65, 2)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (-0.3,-0.55) rectangle (7.45,0);\n'
        '\\foreach \\k in {0,1,2,3,4,5,6,7,8,9,10} {\n'
        '  \\draw[line width=1pt] (\\k*0.65, 0)--(\\k*0.65, -0.18);\n'
        '  \\node[below] at (\\k*0.65, -0.16) {\\k};\n'
        '}\n'
        '\\node at (7.05,-0.33) {cm};\n'
        '\\coordinate (A) at (%s,0.55);\n'
        '\\coordinate (C) at (%s,0.55);\n'
        '\\coordinate (B) at (%s,0.55);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\draw[line width=1pt, dashed] (A)--(%s,0);\n'
        '\\draw[line width=1pt, dashed] (C)--(%s,0);\n'
        '\\draw[line width=1pt, dashed] (B)--(%s,0);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(xA), str(xC), str(xB), str(xA), str(xC), str(xB), pA, pC, pB)
    if ac == cm:
        cmp_c = 'Vì $%s%s = %s%s = %d\\text{ cm}$ và $%s$ nằm giữa $%s, %s$ nên $%s$ là trung điểm của đoạn thẳng $%s%s$.' % (pA, pC, pC, pM, ac, pC, pA, pM, pC, pA, pM)
    else:
        cmp_c = 'Vì $%s%s = %d\\text{ cm} \\neq %d\\text{ cm} = %s%s$ nên $%s$ không phải là trung điểm của đoạn thẳng $%s%s$.' % (pA, pC, ac, cm, pC, pM, pC, pA, pM)
    noidungcauhoi = (
        'Quan sát đoạn thẳng $%s%s$ và điểm $%s$ đặt dọc theo thước thẳng chia vạch xăng-ti-mét như hình vẽ dưới đây:\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài đoạn thẳng $%s%s$ và xác định trung điểm $%s$ của đoạn thẳng $%s%s$ trùng với vạch nào trên thước.\n'
        '\\item Điểm $%s$ có phải là trung điểm của đoạn thẳng $%s%s$ không? Vì sao?\n'
        '\\item Nếu trượt giữ nguyên hướng của đoạn thẳng $%s%s$ dọc theo thước sao cho điểm $%s$ trùng với vạch $0\\text{ cm}$ thì đầu $%s$ sẽ trùng với vạch nào trên thước?\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, tikz, pA, pB, pM, pA, pB, pC, pA, pM, pA, pB, pA, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đầu $%s$ ở vạch $%d\\text{ cm}$, đầu $%s$ ở vạch $%d\\text{ cm}$ nên $%s%s = %d - %d = %d\\text{ (cm)}$.\\\n'
        'Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$, do đó điểm $%s$ trùng với vạch $%d + %d = %d\\text{ cm}$ trên thước.\n'
        '\\item Điểm $%s$ ở vạch $%d\\text{ cm}$ nên $%s%s = %d - %d = %d\\text{ cm}$ và $%s%s = %d - %d = %d\\text{ cm}$.\\\n'
        '%s\n'
        '\\item Khi đặt điểm $%s$ trùng với vạch $0\\text{ cm}$ thì đầu $%s$ sẽ trùng với vạch $%d\\text{ cm}$ (vì $%s%s = %d\\text{ cm}$).\n'
        '\\end{enumEX}' % (pA, a_val, pB, b_val, pA, pB, b_val, a_val, length, pM, pA, pB, pA, pM, length, length // 2, pM, a_val, length // 2, m_val, pC, c_val, pA, pC, c_val, a_val, ac, pC, pM, m_val, c_val, cm, cmp_c, pA, pB, length, pA, pB, length)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
