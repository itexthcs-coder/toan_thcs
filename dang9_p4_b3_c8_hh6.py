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
def bt_dang9_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pM, pN = pts
    r_10 = random.choice([35, 40, 45, 50])
    n_in = random.choice([True, False])
    r_d = Decimal(str(r_10)) / Decimal('10')
    diam_d = Decimal('2') * r_d
    if n_in:
        on_10 = r_10 - random.choice([12, 15])
        on_d = Decimal(str(on_10)) / Decimal('10')
        mn_d = r_d - on_d
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (2.0,1.6);\n'
            '\\coordinate (A) at (0.6,1.6);\n'
            '\\coordinate (B) at (3.4,1.6);\n'
            '\\coordinate (M) at (3.0,2.58);\n'
            '\\coordinate (N) at (2.55,2.14);\n'
            '\\draw[line width=1pt] (O) circle (1.4);\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\draw[line width=1pt] (O)--(M);\n'
            '\\fill (O) circle (1pt) node[below] {$O$};\n'
            '\\fill (A) circle (1pt) node[left] {$%s$};\n'
            '\\fill (B) circle (1pt) node[right] {$%s$};\n'
            '\\fill (M) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (N) circle (1pt) node[above left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pA, pB, pM, pN)
        pos_desc = 'nằm trên tia $O%s$ với $O%s = %s\\text{ cm}$' % (pM, pN, _fmt_dec(on_d))
        b_proof = 'Trên tia $O%s$, vì $O%s < O%s$ ($%s < %s$) nên điểm $%s$ nằm giữa $O$ và $%s$.\\\\\nSuy ra $%s%s = O%s - O%s = %s - %s = %s\\text{ (cm)}$.\\\\\nVì $%s < %s$ nên $%s%s < O%s$.' % (pM, pN, pM, _fmt_dec(on_d), _fmt_dec(r_d), pN, pM, pM, pN, pM, pN, _fmt_dec(r_d), _fmt_dec(on_d), _fmt_dec(mn_d), _fmt_dec(mn_d), _fmt_dec(r_d), pM, pN, pA)
    else:
        on_10 = r_10 + random.choice([15, 22])
        on_d = Decimal(str(on_10)) / Decimal('10')
        mn_d = on_d - r_d
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (2.0,1.6);\n'
            '\\coordinate (A) at (0.6,1.6);\n'
            '\\coordinate (B) at (3.4,1.6);\n'
            '\\coordinate (M) at (3.0,2.58);\n'
            '\\coordinate (N) at (3.65,3.22);\n'
            '\\draw[line width=1pt] (O) circle (1.4);\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\draw[line width=1pt] (O)--(N);\n'
            '\\fill (O) circle (1pt) node[below] {$O$};\n'
            '\\fill (A) circle (1pt) node[left] {$%s$};\n'
            '\\fill (B) circle (1pt) node[right] {$%s$};\n'
            '\\fill (M) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (N) circle (1pt) node[above right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % (pA, pB, pM, pN)
        pos_desc = 'nằm trên tia $O%s$ với $O%s = %s\\text{ cm}$' % (pM, pN, _fmt_dec(on_d))
        b_proof = 'Trên tia $O%s$, vì $O%s < O%s$ ($%s < %s$) nên điểm $%s$ nằm giữa $O$ và $%s$.\\\\\nSuy ra $%s%s = O%s - O%s = %s - %s = %s\\text{ (cm)}$.\\\\\nVì $%s < %s$ nên $%s%s < O%s$.' % (pM, pM, pN, _fmt_dec(r_d), _fmt_dec(on_d), pM, pN, pM, pN, pN, pM, _fmt_dec(on_d), _fmt_dec(r_d), _fmt_dec(mn_d), _fmt_dec(mn_d), _fmt_dec(r_d), pM, pN, pA)
    noidungcauhoi = (
        'Cho đường tròn tâm $O$ bán kính $%s\\text{ cm}$. Một đường thẳng đi qua $O$ cắt đường tròn tại hai điểm $%s$ và $%s$; '
        'lấy điểm $%s$ nằm trên đường tròn (không thuộc đường thẳng $%s%s$) và lấy điểm $%s$ %s (như hình vẽ).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao $O%s = O%s = O%s$ và tính độ dài đoạn thẳng $%s%s$.\n'
        '\\item Xác định điểm nằm giữa trong ba điểm $O, %s, %s$, từ đó tính độ dài đoạn thẳng $%s%s$ và so sánh $%s%s$ với $O%s$.\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(r_d), pA, pB, pM, pA, pB, pN, pos_desc, tikz, pA, pB, pM, pA, pB, pM, pN, pM, pN, pM, pN, pA)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì ba điểm $%s, %s, %s$ cùng nằm trên đường tròn tâm $O$ bán kính $%s\\text{ cm}$ nên độ dài các bán kính bằng nhau: $O%s = O%s = O%s = %s\\text{ cm}$.\\\\\n'
        'Vì $O$ nằm giữa $%s$ và $%s$ nên $%s%s = O%s + O%s = %s + %s = %s\\text{ (cm)}$.\n'
        '\\item %s\n'
        '\\end{enumEX}'
    ) % (pA, pB, pM, _fmt_dec(r_d), pA, pB, pM, _fmt_dec(r_d), pA, pB, pA, pB, pA, pB, _fmt_dec(r_d), _fmt_dec(r_d), _fmt_dec(diam_d), b_proof)
    return _p4_wrap(noidungcauhoi, loigiai)
