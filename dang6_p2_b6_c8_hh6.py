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


def bt_dang6_p2_b6_c8_hh6(self):
    v = random.choice(['O', 'A'])
    pt = random.choice(['B', 'M', 'K'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(-2.6,0) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.6,0) node[right] {$y$};\n'
        '\\draw[line width=1pt, ->] (O)--(0,2.2) node[above] {$z$};\n'
        '\\draw[line width=1pt] (0.3,0)--(0.3,0.3)--(0,0.3);\n'
        '\\coordinate (B) at (1.5,1.3);\n'
        '\\draw[line width=1pt, dashed, ->] (O)--(2.25,1.95);\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (v, pt)
    noidungcauhoi = ('Cho đường thẳng chứa hai tia đối nhau $%sx, %sy$, tia $%sz$ sao cho $\\widehat{y%sz} = 90^\\circ$ và điểm $%s$ nằm trong góc $\\widehat{y%sz}$ (như hình vẽ). Xét các khẳng định sau về các góc khi vẽ thêm tia $%s%s$: \\\\\n%s' % (v, v, v, v, pt, v, v, pt, tikz))
    p1 = (
        ('\\True Góc $\\widehat{x%s%s}$ là góc tù' % (v, pt),
         'Đúng. Do $%s$ nằm trong góc $\\widehat{y%sz}$ nên $\\widehat{x%s%s}$ lớn hơn góc vuông $\\widehat{x%sz} = 90^\\circ$ và nhỏ hơn góc bẹt $\\widehat{x%sy} = 180^\\circ$, vậy là góc tù.' % (pt, v, v, pt, v, v)),
        ('Góc $\\widehat{x%s%s}$ là góc nhọn' % (v, pt),
         'Sai. $\\widehat{x%s%s} > \\widehat{x%sz} = 90^\\circ$ nên là góc tù, không thể là góc nhọn.' % (v, pt, v)),
    )
    p2 = (
        ('\\True Góc $\\widehat{y%s%s}$ là góc nhọn' % (v, pt),
         'Đúng. Điểm $%s$ nằm trong góc vuông $\\widehat{y%sz}$ nên $0^\\circ < \\widehat{y%s%s} < 90^\\circ$.' % (pt, v, v, pt)),
        ('Góc $\\widehat{y%s%s}$ là góc tù' % (v, pt),
         'Sai. Tia $%s%s$ nằm bên trong góc vuông $\\widehat{y%sz}$ nên $\\widehat{y%s%s}$ nhỏ hơn $90^\\circ$, là góc nhọn.' % (v, pt, v, v, pt)),
    )
    p3 = (
        ('\\True Góc $\\widehat{z%s%s}$ nhỏ hơn góc vuông $\\widehat{x%sz}$' % (v, pt, v),
         'Đúng. Vì tia $%s%s$ nằm trong góc vuông $\\widehat{y%sz}$ nên $\\widehat{z%s%s} < 90^\\circ = \\widehat{x%sz}$.' % (v, pt, v, v, pt, v)),
        ('Góc $\\widehat{z%s%s}$ lớn hơn góc $\\widehat{x%s%s}$' % (v, pt, v, pt),
         'Sai. $\\widehat{z%s%s} < 90^\\circ < \\widehat{x%s%s}$ nên $\\widehat{z%s%s} < \\widehat{x%s%s}$.' % (v, pt, v, pt, v, pt, v, pt)),
    )
    p4 = (
        ('\\True Trong các tia trên hình, có tất cả $4$ tia phân biệt chung gốc $%s$ tạo thành $6$ góc' % v,
         'Đúng. Có $4$ tia $%sx, %sy, %sz, %s%s$ không trùng nhau chung gốc $%s$, tạo thành $\\dfrac{4 \\cdot 3}{2} = 6$ góc.' % (v, v, v, v, pt, v)),
        ('Số đo góc $\\widehat{x%sy}$ nhỏ hơn số đo góc $\\widehat{x%s%s}$' % (v, v, pt),
         'Sai. $\\widehat{x%sy} = 180^\\circ$ là góc bẹt, luôn lớn hơn góc tù $\\widehat{x%s%s}$.' % (v, v, pt)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
