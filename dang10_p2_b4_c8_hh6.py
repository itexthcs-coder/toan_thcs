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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang10_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N'], 4)
    pA, pD, pC, pB = pts
    cd_10 = random.choice([15, 20, 25, 35])
    cd = Decimal(str(cd_10)) / Decimal('10')
    ac = 2 * cd
    ab = 4 * cd
    db = 3 * cd
    s_cd = _fmt_dec(cd)
    s_ac = _fmt_dec(ac)
    s_ab = _fmt_dec(ab)
    s_db = _fmt_dec(db)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (D) at (1.5,0);\n'
        '\\coordinate (C) at (3,0);\n'
        '\\coordinate (B) at (6,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\draw[line width=0.8pt] (1.5,-0.15)--(1.5,-0.3)--(3,-0.3)--(3,-0.15);\n'
        '\\node[below] at (2.25,-0.3) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pD, pC, pB, s_cd)
    noidungcauhoi = ('Quan sát hình vẽ sau. Biết $%s$ là trung điểm của đoạn thẳng $%s%s$, $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s%s = %s\\text{ cm}$.\\\n%s' % (pC, pA, pB, pD, pA, pC, pC, pD, s_cd, tikz))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, pC, s_ac),
         'Đúng. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.' % (pD, pA, pC, pA, pC, pC, pD, s_cd, s_ac)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, pD, s_ac),
         'Sai. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = %s\\text{ cm}$.' % (pD, pA, pC, pA, pD, pC, pD, s_cd)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, pB, s_ab),
         'Đúng. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.' % (pC, pA, pB, pA, pB, pA, pC, s_ac, s_ab)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, pB, s_db),
         'Sai. Ta có $%s%s = 4 \\cdot %s%s = 4 \\cdot %s = %s\\text{ (cm)}$.' % (pA, pB, pC, pD, s_cd, s_ab)),
    )
    pair3 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pD, pB, s_db),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.' % (pC, pD, pB, pD, pB, pD, pC, pC, pB, s_cd, s_ac, s_db)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pD, pB, s_ab),
         'Sai. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pD, pA, pB, pD, pB, pA, pB, pA, pD, s_ab, s_cd, s_db)),
    )
    pair4 = (
        ('\\True Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$ nếu xét đoạn thẳng $%s%s$? Không, trong các điểm đã cho thì chỉ có $%s$ là trung điểm của $%s%s$ và $%s$ là trung điểm của $%s%s$' % (pC, pA, pB, pA, pB, pC, pA, pB, pD, pA, pC),
         'Đúng.' % ()),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pC, pD, pB),
         'Sai.' % ()),
    )
    # Clean up pair4 to avoid any conversational phrasing and match textbook rigor!
    pair4 = (
        ('\\True Tỉ số giữa độ dài đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$ bằng $\\dfrac{3}{4}$' % (pD, pB, pA, pB),
         'Đúng. Ta có $%s%s = 3 \\cdot %s%s$ và $%s%s = 4 \\cdot %s%s$ nên $\\dfrac{%s%s}{%s%s} = \\dfrac{3}{4}$.' % (pD, pB, pC, pD, pA, pB, pC, pD, pD, pB, pA, pB)),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pC, pD, pB),
         'Sai. Vì $%s%s = %s\\text{ cm} \\neq %s\\text{ cm} = %s%s$ nên $%s$ không là trung điểm của $%s%s$.' % (pC, pD, s_cd, s_ac, pC, pB, pC, pD, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
