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


def bt_dang11_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N'], 6)
    pA, pM, pB, pC, pN, pD = pts
    bc = random.choice([2, 3, 4])
    ab_cd = random.choice([6, 8, 9, 10])
    ad = bc + ab_cd
    mn = Decimal(str(ad + bc)) / Decimal('2')
    kq_str = _fmt_dec(mn)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (1.8,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (D) at (6.0,0);\n'
        '\\draw[line width=1pt] (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Cho bốn điểm $%s, %s, %s, %s$ theo thứ tự cùng nằm trên một đường thẳng (như hình vẽ) sao cho $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$.\\\n%sGọi $%s$ và $%s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$. Tính độ dài đoạn thẳng $%s%s$ (đơn vị: $\\text{cm}$).' % (pA, pB, pC, pD, pA, pD, ad, pB, pC, bc, tikz, pM, pN, pA, pB, pC, pD, pM, pN))
    half_sum = Decimal(str(ab_cd)) / Decimal('2')
    loigiai = ('Theo thứ tự trên đường thẳng, ta có $%s%s + %s%s + %s%s = %s%s$, suy ra $%s%s + %s%s = %s%s - %s%s = %d - %d = %d\\text{ (cm)}$.\\\nVì $%s, %s$ lần lượt là trung điểm của $%s%s$ và $%s%s$ nên $%s%s = \\dfrac{%s%s}{2}$ và $%s%s = \\dfrac{%s%s}{2}$.\\\nDo đó $%s%s + %s%s = \\dfrac{%s%s + %s%s}{2} = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\nVì $%s, %s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s + %s%s = %s + %d = %s\\text{ (cm)}$.' % (pA, pB, pB, pC, pC, pD, pA, pD, pA, pB, pC, pD, pA, pD, pB, pC, ad, bc, ab_cd, pM, pN, pA, pB, pC, pD, pM, pB, pA, pB, pC, pN, pC, pD, pM, pB, pC, pN, pA, pB, pC, pD, ab_cd, _fmt_dec(half_sum), pB, pC, pM, pN, pM, pN, pM, pB, pB, pC, pC, pN, _fmt_dec(half_sum), bc, kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
