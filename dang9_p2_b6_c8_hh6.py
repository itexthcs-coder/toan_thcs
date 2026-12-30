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


def bt_dang9_p2_b6_c8_hh6(self):
    pts = random.choice([('A', 'B', 'C', 'D'), ('M', 'N', 'P', 'K')])
    pA, pB, pC, pD = pts
    ang_dbc = random.choice([15, 20, 25])
    ang_abd = 60 - ang_dbc
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (A) at (1.8,3.12);\n'
        '\\coordinate (D) at (1.8,0.65);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D)--(B);\n'
        '\\draw[line width=1pt] (D)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Cho tam giác đều $%s%s%s$ có ba góc bằng nhau và đều bằng $60^\\circ$. Điểm $%s$ nằm hoàn toàn bên trong tam giác như hình vẽ, biết $\\widehat{%s%s%s} = %d^\\circ$ và $\\widehat{%s%s%s} = %d^\\circ$.\\\\\n%s' % (pA, pB, pC, pD, pD, pB, pC, ang_dbc, pA, pB, pD, ang_abd, tikz))
    p1 = (
        ('\\True Cả ba góc $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ của tam giác đều đều là góc nhọn' % (pA, pB, pC, pB, pC, pA, pC, pA, pB),
         'Đúng. Ba góc đều có số đo bằng $60^\\circ < 90^\\circ$ nên đều là góc nhọn.'),
        ('Tam giác đều $%s%s%s$ có một góc vuông bằng $90^\\circ$' % (pA, pB, pC),
         'Sai. Ba góc của tam giác đều đều bằng $60^\\circ$.'),
    )
    p2 = (
        ('\\True Điểm $%s$ là điểm trong của góc $\\widehat{%s%s%s}$' % (pD, pA, pB, pC),
         'Đúng. Điểm $%s$ nằm bên trong tam giác $%s%s%s$ nên nằm trong góc $\\widehat{%s%s%s}$.' % (pD, pA, pB, pC, pA, pB, pC)),
        ('Điểm $%s$ nằm trong góc $\\widehat{%s%s%s}$' % (pC, pA, pD, pB),
         'Sai. Kéo dài hai cạnh $%s%s, %s%s$ của góc $\\widehat{%s%s%s}$, điểm $%s$ nằm phía ngoài miền góc đó.' % (pD, pA, pD, pB, pA, pD, pB, pC)),
    )
    p3 = (
        ('\\True Số đo góc $\\widehat{%s%s%s}$ lớn hơn số đo góc $\\widehat{%s%s%s}$' % (pA, pB, pD, pD, pB, pC),
         'Đúng. Vì $\\widehat{%s%s%s} = %d^\\circ > %d^\\circ = \\widehat{%s%s%s}$.' % (pA, pB, pD, ang_abd, ang_dbc, pD, pB, pC)),
        ('Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ có số đo bằng nhau' % (pA, pB, pD, pD, pB, pC),
         'Sai. $\\widehat{%s%s%s} = %d^\\circ$ còn $\\widehat{%s%s%s} = %d^\\circ$.' % (pA, pB, pD, ang_abd, pD, pB, pC, ang_dbc)),
    )
    p4 = (
        ('\\True Trong ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$, góc nhỏ nhất là $\\widehat{%s%s%s}$' % (pA, pB, pC, pA, pB, pD, pD, pB, pC, pD, pB, pC),
         'Đúng. Vì $%d^\\circ < %d^\\circ < 60^\\circ$ nên $\\widehat{%s%s%s}$ nhỏ nhất.' % (ang_dbc, ang_abd, pD, pB, pC)),
        ('Góc $\\widehat{%s%s%s}$ lớn hơn góc $\\widehat{%s%s%s}$' % (pA, pB, pD, pA, pB, pC),
         'Sai. $\\widehat{%s%s%s} = %d^\\circ < 60^\\circ = \\widehat{%s%s%s}$.' % (pA, pB, pD, ang_abd, pA, pB, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
