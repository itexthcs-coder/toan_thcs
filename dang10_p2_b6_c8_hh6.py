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


def bt_dang10_p2_b6_c8_hh6(self):
    pts = random.choice([('A', 'B', 'C', 'D'), ('M', 'N', 'P', 'Q')])
    pA, pB, pC, pD = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (0,2.2);\n'
        '\\coordinate (C) at (2.2,2.2);\n'
        '\\coordinate (D) at (4.4,0);\n'
        '\\coordinate (E) at (1.1,1.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\draw[line width=1pt] (B)--(E);\n'
        '\\draw[line width=1pt] (0.28,0)--(0.28,0.28)--(0,0.28);\n'
        '\\draw[line width=1pt] (0.28,2.2)--(0.28,1.92)--(0,1.92);\n'
        '\\draw[line width=1pt] (1.3,1.3)--(1.1,1.5)--(0.9,1.3);\n'
        '\\fill (A) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây gồm tứ giác $%s%s%s%s$ có góc vuông tại $%s, %s$, đoạn thẳng $%s%s$ và tia $%sE$ vuông góc với $%s%s$ tại $E$ ($E$ nằm giữa $%s$ và $%s$).\\\\\n%s' % (pA, pB, pC, pD, pA, pB, pA, pC, pB, pA, pC, pA, pC, tikz))
    p1 = (
        ('\\True Trên hình có góc bẹt là $\\widehat{%sE%s}$' % (pA, pC),
         'Đúng. Vì điểm $E$ nằm giữa $%s$ và $%s$ nên hai tia $E%s$ và $E%s$ đối nhau, tạo thành góc bẹt $\\widehat{%sE%s}$.' % (pA, pC, pA, pC, pA, pC)),
        ('Góc $\\widehat{%sE%s}$ là góc vuông' % (pA, pC),
         'Sai. $E$ nằm giữa $%s, %s$ nên $\\widehat{%sE%s}$ là góc bẹt bằng $180^\\circ$.' % (pA, pC, pA, pC)),
    )
    p2 = (
        ('\\True Hai góc $\\widehat{%sE%s}$ và $\\widehat{%sE%s}$ đều là góc vuông' % (pA, pB, pB, pC),
         'Đúng. Do $%sE$ vuông góc với đường thẳng $%s%s$ tại $E$ nên cả hai góc $\\widehat{%sE%s}$ và $\\widehat{%sE%s}$ đều bằng $90^\\circ$.' % (pB, pA, pC, pA, pB, pB, pC)),
        ('Tại điểm $E$ chỉ có đúng $1$ góc vuông là $\\widehat{%sE%s}$' % (pA, pB),
         'Sai. Cả $\\widehat{%sE%s}$ và $\\widehat{%sE%s}$ đều là góc vuông.' % (pA, pB, pB, pC)),
    )
    p3 = (
        ('\\True Góc $\\widehat{%s%s%s}$ của tứ giác là góc tù' % (pB, pC, pD),
         'Đúng. Quan sát hình vẽ, $\\widehat{%s%s%s}$ lớn hơn góc vuông và nhỏ hơn góc bẹt nên là góc tù.' % (pB, pC, pD)),
        ('Góc $\\widehat{%s%s%s}$ là góc tù' % (pC, pD, pA),
         'Sai. Góc $\\widehat{%s%s%s}$ nhỏ hơn góc vuông nên là góc nhọn.' % (pC, pD, pA)),
    )
    p4 = (
        ('\\True Hai góc $\\widehat{E%s%s}$ và $\\widehat{E%s%s}$ đều là góc nhọn' % (pA, pD, pB, pC),
         'Đúng. $\\widehat{E%s%s}$ nhỏ hơn góc vuông $\\widehat{%s%s%s}$, và $\\widehat{E%s%s}$ nhỏ hơn góc vuông $\\widehat{%s%s%s}$, nên cả hai đều là góc nhọn.' % (pA, pD, pB, pA, pD, pB, pC, pA, pB, pC)),
        ('Góc $\\widehat{E%s%s}$ là góc vuông' % (pA, pD),
         'Sai. $\\widehat{%s%s%s} = 90^\\circ$ và tia $%sE$ nằm trong góc đó nên $\\widehat{E%s%s}$ là góc nhọn.' % (pB, pA, pD, pA, pA, pD)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
