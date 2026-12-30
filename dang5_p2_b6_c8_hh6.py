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


def bt_dang5_p2_b6_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    r1, r2, r3 = random.choice([('x', 'y', 'z'), ('m', 'n', 'p'), ('a', 'b', 'c')])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(-2.6,0) node[left] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.6,0) node[right] {$%s$};\n'
        '\\draw[line width=1pt, ->] (O)--(0,2.2) node[above] {$%s$};\n'
        '\\draw[line width=1pt] (0.3,0)--(0.3,0.3)--(0,0.3);\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (r1, r2, r3, v)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây, biết hai tia $%s%s$ và $%s%s$ đối nhau và góc $\\widehat{%s%s%s}$ là góc vuông.\\\\\n%s' % (v, r1, v, r2, r2, v, r3, tikz))
    p1 = (
        ('\\True Trên hình vẽ có $2$ góc vuông là $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (r2, v, r3, r1, v, r3),
         'Đúng. Do hai tia $%s%s, %s%s$ đối nhau và $\\widehat{%s%s%s} = 90^\\circ$ nên $\\widehat{%s%s%s} = 90^\\circ$.' % (v, r1, v, r2, r2, v, r3, r1, v, r3)),
        ('Trên hình vẽ chỉ có duy nhất $1$ góc vuông là $\\widehat{%s%s%s}$' % (r2, v, r3),
         'Sai. Ngoài $\\widehat{%s%s%s}$, góc $\\widehat{%s%s%s}$ cũng là góc vuông.' % (r2, v, r3, r1, v, r3)),
    )
    p2 = (
        ('\\True Góc $\\widehat{%s%s%s}$ là góc bẹt có số đo bằng $180^\\circ$' % (r1, v, r2),
         'Đúng. Vì $%s%s$ và $%s%s$ là hai tia đối nhau nên $\\widehat{%s%s%s}$ là góc bẹt bằng $180^\\circ$.' % (v, r1, v, r2, r1, v, r2)),
        ('Góc $\\widehat{%s%s%s}$ là góc tù có số đo nhỏ hơn $180^\\circ$' % (r1, v, r2),
         'Sai. Hai tia đối nhau $%s%s, %s%s$ tạo thành góc bẹt bằng $180^\\circ$.' % (v, r1, v, r2)),
    )
    p3 = (
        ('\\True Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ có số đo bằng nhau' % (r1, v, r3, r2, v, r3),
         'Đúng. Cả hai góc đều là góc vuông bằng $90^\\circ$ nên bằng nhau.'),
        ('Góc $\\widehat{%s%s%s}$ lớn hơn góc $\\widehat{%s%s%s}$' % (r1, v, r3, r2, v, r3),
         'Sai. Cả hai góc đều bằng $90^\\circ$ nên $\\widehat{%s%s%s} = \\widehat{%s%s%s}$.' % (r1, v, r3, r2, v, r3)),
    )
    p4 = (
        ('\\True Trên hình không có góc nhọn nào và cũng không có góc tù nào' % (),
         'Đúng. $3$ tia chung gốc $%s$ chỉ tạo ra $3$ góc là hai góc vuông ($90^\\circ$) và một góc bẹt ($180^\\circ$).' % v),
        ('Trên hình có $1$ góc nhọn và $1$ góc tù' % (),
         'Sai. Ba góc tạo thành gồm $2$ góc vuông ($90^\\circ$) và $1$ góc bẹt ($180^\\circ$), không có góc nhọn hay góc tù.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
