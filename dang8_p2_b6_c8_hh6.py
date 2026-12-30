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


def bt_dang8_p2_b6_c8_hh6(self):
    pts = random.choice([('M', 'N', 'P', 'Q'), ('A', 'B', 'C', 'D')])
    pM, pN, pP, pQ = pts
    a1 = random.choice([12, 15, 18, 20])
    a2 = random.choice([25, 30, 35])
    mid = 90 - a1 - a2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M) at (0,0);\n'
        '\\coordinate (Q) at (2.8,0);\n'
        '\\coordinate (P) at (2.8,2.8);\n'
        '\\coordinate (N) at (0,2.8);\n'
        '\\coordinate (A) at (0.75,2.8);\n'
        '\\coordinate (C) at (2.8,1.5);\n'
        '\\draw[line width=1pt] (M)--(Q)--(P)--(N)--cycle;\n'
        '\\draw[line width=1pt] (M)--(A);\n'
        '\\draw[line width=1pt] (M)--(C);\n'
        '\\fill (M) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (P) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (Q) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above] {$K$};\n'
        '\\fill (C) circle (1pt) node[right] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pM, pN, pP, pQ)
    noidungcauhoi = ('Cho hình vuông $%s%s%s%s$ như hình vẽ dưới đây, lấy $K$ nằm giữa $%s, %s$ và $H$ nằm giữa $%s, %s$ sao cho $\\widehat{%s%sK} = %d^\\circ$, $\\widehat{H%s%s} = %d^\\circ$ và $\\widehat{K%sH} = %d^\\circ$.\\\\\n%s' % (pM, pN, pP, pQ, pN, pP, pP, pQ, pN, pM, a1, pM, pQ, a2, pM, mid, tikz))
    p1 = (
        ('\\True Góc $\\widehat{%s%s%s}$ là góc vuông có số đo bằng $90^\\circ$' % (pN, pM, pQ),
         'Đúng. Vì $%s%s%s%s$ là hình vuông nên góc tại mỗi đỉnh đều bằng $90^\\circ$.' % (pM, pN, pP, pQ)),
        ('Góc $\\widehat{%s%s%s}$ là góc tù' % (pN, pM, pQ),
         'Sai. $%s%s%s%s$ là hình vuông nên $\\widehat{%s%s%s} = 90^\\circ$ là góc vuông.' % (pM, pN, pP, pQ, pN, pM, pQ)),
    )
    p2 = (
        ('\\True Cả ba góc $\\widehat{%s%sK}$, $\\widehat{K%sH}$ và $\\widehat{H%s%s}$ đều là góc nhọn' % (pN, pM, pM, pM, pQ),
         'Đúng. Vì các số đo $%d^\\circ, %d^\\circ, %d^\\circ$ đều lớn hơn $0^\\circ$ và nhỏ hơn $90^\\circ$.' % (a1, mid, a2)),
        ('Góc $\\widehat{K%sH}$ lớn hơn góc $\\widehat{%s%s%s}$' % (pM, pM, pN, pP),
         'Sai. $\\widehat{K%sH} = %d^\\circ < 90^\\circ = \\widehat{%s%s%s}$.' % (pM, mid, pM, pN, pP)),
    )
    p3 = (
        ('\\True Thứ tự tăng dần của ba góc tại đỉnh $%s$ là $\\widehat{%s%sK} < \\widehat{H%s%s} < \\widehat{K%sH}$' % (pM, pN, pM, pM, pQ, pM),
         'Đúng. Vì $%d^\\circ < %d^\\circ < %d^\\circ$ nên $\\widehat{%s%sK} < \\widehat{H%s%s} < \\widehat{K%sH}$.' % (a1, a2, mid, pN, pM, pM, pQ, pM)),
        ('Góc $\\widehat{H%s%s}$ nhỏ hơn góc $\\widehat{%s%sK}$' % (pM, pQ, pN, pM),
         'Sai. Vì $%d^\\circ > %d^\\circ$ nên $\\widehat{H%s%s} > \\widehat{%s%sK}$.' % (a2, a1, pM, pQ, pN, pM)),
    )
    p4 = (
        ('\\True Số đo góc $\\widehat{K%sH}$ lớn hơn số đo góc $\\widehat{%s%sK}$ đúng $%d^\\circ$' % (pM, pN, pM, mid - a1),
         'Đúng. Hiệu số đo là $\\widehat{K%sH} - \\widehat{%s%sK} = %d^\\circ - %d^\\circ = %d^\\circ$.' % (pM, pN, pM, mid, a1, mid - a1)),
        ('Điểm $K$ là điểm trong của góc $\\widehat{H%s%s}$' % (pM, pQ),
         'Sai. Điểm $K$ nằm phía ngoài tia $%sH$ của góc $\\widehat{H%s%s}$ nên không nằm trong góc đó.' % (pM, pM, pQ)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
