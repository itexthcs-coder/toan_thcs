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
def bt_dang1_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    oa = random.choice([3, 4, 5])
    oc = random.choice([2, 3])
    cb = random.choice([2, 3, 4])
    ob = oc + cb
    ab = oa + ob
    ac = oa + oc
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.8,0);\n'
        '\\coordinate (O) at (2.6,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (B) at (5.4,0);\n'
        '\\draw[line width=1pt] (0,0)--(6.2,0);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,0) {$x$};\n'
        '\\node[right] at (6.2,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pC, pB)
    noidungcauhoi = (
        'Thực hiện các yêu cầu sau:\\\\\n'
        'Vẽ hai tia đối nhau $Ox$ và $Oy$. Lấy điểm $%s$ thuộc tia $Ox$ sao cho $O%s = %d\\text{ cm}$; lấy điểm $%s$ thuộc tia $Oy$ sao cho $O%s = %d\\text{ cm}$. '
        'Trên tia $Oy$, lấy thêm điểm $%s$ sao cho $O%s = %d\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ hình theo đúng mô tả trên và kể tên tất cả các đoạn thẳng có hai đầu mút là hai trong bốn điểm $%s, O, %s, %s$.\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$, $%s%s$, $%s%s$ và so sánh độ dài $%s%s$ với $O%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pA, oa, pB, pB, ob, pC, pC, oc, pA, pC, pB, pA, pB, pC, pB, pA, pC, pA, pC, pB)
    if ac > ob:
        cmp_str = 'Vì $%d > %d$ nên $%s%s > O%s$' % (ac, ob, pA, pC, pB)
    elif ac == ob:
        cmp_str = 'Vì $%d = %d$ nên $%s%s = O%s$' % (ac, ob, pA, pC, pB)
    else:
        cmp_str = 'Vì $%d < %d$ nên $%s%s < O%s$' % (ac, ob, pA, pC, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình vẽ minh họa:\n%s\n'
        'Có tất cả $\\dfrac{4 \\cdot 3}{2} = 6$ đoạn thẳng có hai đầu mút là hai trong bốn điểm đã cho, gồm: $%sO, %s%s, %s%s, O%s, O%s, %s%s$.\n'
        '\\item Tính và so sánh độ dài các đoạn thẳng:\n'
        '\\begin{itemize}\n'
        '\\item Vì $%s \\in Ox$ ($%s \\ne O$) và $%s \\in Oy$ ($%s \\ne O$) nên điểm $O$ nằm giữa hai điểm $%s$ và $%s$, suy ra: $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.\n'
        '\\item Trên tia $Oy$, vì $O%s < O%s$ ($%d < %d$) nên điểm $%s$ nằm giữa $O$ và $%s$, suy ra: $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.\n'
        '\\item Vì $O$ nằm giữa $%s$ và $%s$ nên $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.\n'
        '\\end{itemize}\n'
        '%s.\n'
        '\\end{enumEX}'
    ) % (tikz, pA, pA, pC, pA, pB, pC, pB, pC, pB, pA, pA, pB, pB, pA, pB, pA, pB, pA, pB, oa, ob, ab, pC, pB, oc, ob, pC, pB, pC, pB, pB, pC, ob, oc, cb, pA, pC, pA, pC, pA, pC, oa, oc, ac, cmp_str)
    return _p4_wrap(noidungcauhoi, loigiai)
