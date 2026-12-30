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


def bt_dang5_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'C'], 4)
    pA, pM, pC, pB = pts
    a_val = random.choice([1, 2])
    half_len = random.choice([3, 4])
    m_val = a_val + half_len
    b_val = a_val + 2 * half_len
    c_off = random.choice([1, 2])
    c_val = m_val + c_off
    cb = b_val - c_val
    kq_str = str(cb)
    xA = round(a_val * 0.65, 2)
    xM = round(m_val * 0.65, 2)
    xC = round(c_val * 0.65, 2)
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
        '\\coordinate (M) at (%s,0.55);\n'
        '\\coordinate (C) at (%s,0.55);\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\draw[line width=1pt, dashed] (A)--(%s,0);\n'
        '\\draw[line width=1pt, dashed] (M)--(%s,0);\n'
        '\\draw[line width=1pt, dashed] (C)--(%s,0);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (M) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(xA), str(xM), str(xC), str(xA), str(xM), str(xC), pA, pM, pC)
    noidungcauhoi = ('Một phần của đoạn thẳng $%s%s$ được đặt dọc theo thước thẳng chia vạch xăng-ti-mét (đầu $%s$ bị che khuất) như hình vẽ dưới đây, trong đó $%s$ là trung điểm của đoạn thẳng $%s%s$ và điểm $%s$ nằm giữa hai điểm $%s, %s$.\\\n%sTính độ dài đoạn thẳng $%s%s$ (đơn vị: $\\text{cm}$).' % (pA, pB, pB, pM, pA, pB, pC, pM, pB, tikz, pC, pB))
    loigiai = ('Trên thước, điểm $%s$ ở vạch $%d\\text{ cm}$ và trung điểm $%s$ ở vạch $%d\\text{ cm}$ nên $%s%s = %d - %d = %d\\text{ (cm)}$.\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = %d\\text{ cm}$.\\\nMặt khác, $%s$ ở vạch $%d\\text{ cm}$ nên $%s%s = %d - %d = %d\\text{ (cm)}$.\\\nVì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, a_val, pM, m_val, pA, pM, m_val, a_val, half_len, pM, pA, pB, pM, pB, pA, pM, half_len, pC, c_val, pM, pC, c_val, m_val, c_off, pC, pM, pB, pC, pB, pM, pB, pM, pC, half_len, c_off, cb))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
