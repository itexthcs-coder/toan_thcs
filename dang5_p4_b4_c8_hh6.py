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


def bt_dang5_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E'], 5)
    pA, pD, pC, pE, pB = pts
    cd_10 = random.choice([15, 20, 25, 30, 35])
    cd = Decimal(str(cd_10)) / Decimal('10')
    ac = 2 * cd
    ab = 4 * cd
    db = 3 * cd
    ae = 3 * cd
    s_cd = _fmt_dec(cd)
    s_ac = _fmt_dec(ac)
    s_ab = _fmt_dec(ab)
    s_db = _fmt_dec(db)
    s_ae = _fmt_dec(ae)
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
    noidungcauhoi = (
        'Cho hình vẽ dưới đây, biết $%s$ là trung điểm của đoạn thẳng $%s%s$, $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s%s = %s\\text{ cm}$.\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$, $%s%s$ và $%s%s$.\n'
        '\\item Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Chứng tỏ rằng $%s$ cũng là trung điểm của đoạn thẳng $%s%s$ và tính độ dài đoạn thẳng $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pC, pA, pB, pD, pA, pC, pC, pD, s_cd, tikz, pA, pC, pA, pB, pD, pB, pE, pC, pB, pC, pD, pE, pA, pE)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ là trung điểm của đoạn thẳng $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\n'
        'Vì $%s$ là trung điểm của đoạn thẳng $%s%s$ nên $%s%s = %s%s = %s\\text{ cm}$ và $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\n'
        '\\item Vì $%s$ là trung điểm của đoạn thẳng $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\n'
        'Trên đoạn thẳng $%s%s$, điểm $%s$ nằm giữa $%s$ và $%s$ (vì $%s$ thuộc $%s%s$, $%s$ thuộc $%s%s$) và $%s%s = %s%s = %s\\text{ cm}$.\\\n'
        'Do đó $%s$ cũng là trung điểm của đoạn thẳng $%s%s$.\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pD, pA, pC, pA, pC, pC, pD, s_cd, s_ac, pC, pA, pB, pC, pB, pA, pC, s_ac, pA, pB, pA, pC, s_ac, s_ab, pC, pD, pB, pD, pB, pD, pC, pC, pB, s_cd, s_ac, s_db, pE, pC, pB, pC, pE, pC, pB, s_ac, s_cd, pA, pB, pC, pD, pE, pD, pA, pC, pE, pC, pB, pC, pD, pC, pE, s_cd, pC, pD, pE, pC, pA, pE, pA, pE, pA, pC, pC, pE, s_ac, s_cd, s_ae)
    return _p4_wrap(noidungcauhoi, loigiai)
