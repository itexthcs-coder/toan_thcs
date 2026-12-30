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


def bt_dang1_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 3)
    pA, pB, pM = pts
    oa = random.choice([3, 4, 5, 6])
    ob = 2 * oa
    ab = ob - oa
    mb = Decimal(str(ab)) / Decimal('2')
    om = Decimal(str(oa)) + mb
    s_mb = _fmt_dec(mb)
    s_om = _fmt_dec(om)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (2.2,0);\n'
        '\\coordinate (M) at (3.3,0);\n'
        '\\coordinate (B) at (4.4,0);\n'
        '\\draw[line width=1pt, ->] (O)--(5.6,0);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\node[right] at (5.6,0) {$x$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pM, pB)
    noidungcauhoi = (
        'Trên tia $Ox$, lấy hai điểm $%s$ và $%s$ sao cho $O%s = %d\\text{ cm}$ và $O%s = %d\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ hình theo mô tả và chứng tỏ điểm $%s$ là trung điểm của đoạn thẳng $O%s$.\n'
        '\\item Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Tính độ dài đoạn thẳng $O%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, oa, pB, ob, pA, pB, pM, pA, pB, pM)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình vẽ minh họa:\n%s\n'
        'Trên tia $Ox$, vì $O%s < O%s$ ($%d\\text{ cm} < %d\\text{ cm}$) nên điểm $%s$ nằm giữa hai điểm $O$ và $%s$.\\\n'
        'Do đó $O%s + %s%s = O%s$, suy ra $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.\\\n'
        'Vì điểm $%s$ nằm giữa $O, %s$ và $O%s = %s%s = %d\\text{ cm}$ nên $%s$ là trung điểm của đoạn thẳng $O%s$.\n'
        '\\item Vì $%s$ là trung điểm của đoạn thẳng $%s%s$ nên $%s%s = %s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\n'
        'Vì $%s$ nằm giữa $O, %s$ và $%s$ nằm giữa $%s, %s$ nên $%s$ nằm giữa $O$ và $%s$.\\\n'
        'Vậy $O%s = O%s + %s%s = %d + %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (tikz, pA, pB, oa, ob, pA, pB, pA, pA, pB, pB, pA, pB, pB, pA, ob, oa, ab, pA, pB, pA, pA, pB, oa, pA, pB, pM, pA, pB, pA, pM, pM, pB, ab, s_mb, pA, pB, pM, pA, pB, pA, pM, pM, pA, pA, pM, oa, s_mb, s_om)
    return _p4_wrap(noidungcauhoi, loigiai)
