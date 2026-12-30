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
def bt_dang2_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'N', 'P'], 4)
    pA, pB, pC, pD = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.8cm, line width=0.5pt] (0,0) grid (4.8,2.4);\n'
        '\\coordinate (A) at (0.8,2.4);\n'
        '\\coordinate (B) at (1.6,2.4);\n'
        '\\coordinate (C) at (4.0,2.4);\n'
        '\\coordinate (D) at (1.6,0.8);\n'
        '\\fill (A) circle (1.4pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1.4pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1.4pt) node[above] {$%s$};\n'
        '\\fill (D) circle (1.4pt) node[below right=1pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Cho bốn điểm $%s, %s, %s, %s$ trên lưới ô vuông như hình vẽ dưới đây (trong đó ba điểm $%s, %s, %s$ thẳng hàng và điểm $%s$ nằm ngoài đường thẳng $%s%s$):\\\\\n%s' % (pA, pB, pC, pD, pA, pB, pC, pD, pA, pC, tikz))
    pair1 = (
        ('\\True Có tất cả $3$ đoạn thẳng có hai đầu mút là hai trong ba điểm $%s, %s, %s$' % (pA, pB, pC),
         'Đúng. Ba đoạn thẳng có hai đầu mút thuộc $\\{%s, %s, %s\\}$ là: $%s%s, %s%s$ và $%s%s$.' % (pA, pB, pC, pA, pB, pB, pC, pA, pC)),
        ('Chỉ có $1$ đoạn thẳng duy nhất đi qua các điểm $%s, %s, %s$ là đoạn thẳng $%s%s$' % (pA, pB, pC, pA, pC),
         'Sai. Chỉ có $1$ đường thẳng đi qua $%s, %s, %s$, nhưng có tới $3$ đoạn thẳng khác nhau là $%s%s, %s%s, %s%s$.' % (pA, pB, pC, pA, pB, pB, pC, pA, pC)),
    )
    pair2 = (
        ('\\True Có tất cả $6$ đoạn thẳng có hai đầu mút là hai trong bốn điểm $%s, %s, %s, %s$' % (pA, pB, pC, pD),
         'Đúng. Sáu đoạn thẳng đó là: $%s%s, %s%s, %s%s, %s%s, %s%s, %s%s$.' % (pA, pB, pB, pC, pA, pC, pA, pD, pB, pD, pC, pD)),
        ('Có tất cả $5$ đoạn thẳng có hai đầu mút là hai trong bốn điểm $%s, %s, %s, %s$' % (pA, pB, pC, pD),
         'Sai. Ngoài $3$ đoạn nối với $%s$ là $%s%s, %s%s, %s%s$, trên hàng ngang còn $3$ đoạn nữa là $%s%s, %s%s, %s%s$, tổng cộng có $6$ đoạn thẳng.' % (pD, pA, pD, pB, pD, pC, pD, pA, pB, pB, pC, pA, pC)),
    )
    pair3 = (
        ('\\True Điểm $%s$ nằm trên đoạn thẳng $%s%s$ nhưng không nằm trên đoạn thẳng $%s%s$' % (pB, pA, pC, pA, pD),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ nên $%s$ thuộc $%s%s$; còn $%s$ không thẳng hàng với $%s, %s$ nên $%s$ không thuộc $%s%s$.' % (pB, pA, pC, pB, pA, pC, pB, pA, pD, pB, pA, pD)),
        ('Điểm $%s$ nằm trên cả hai đoạn thẳng $%s%s$ và $%s%s$' % (pB, pA, pD, pC, pD),
         'Sai. Điểm $%s$ không nằm trên hai đường thẳng $%s%s$ và $%s%s$ nên không thuộc hai đoạn thẳng đó.' % (pB, pA, pD, pC, pD)),
    )
    pair4 = (
        ('\\True Có đúng $3$ đoạn thẳng trong các đoạn nói trên nhận điểm $%s$ làm một đầu mút' % pD,
         'Đúng. Ba đoạn thẳng có đầu mút là $%s$ gồm $%s%s, %s%s$ và $%s%s$.' % (pD, pD, pA, pD, pB, pD, pC)),
        ('Hai đoạn thẳng $%s%s$ và $%s%s$ có đúng hai điểm chung' % (pA, pB, pB, pD),
         'Sai. Hai đoạn thẳng $%s%s$ và $%s%s$ nằm trên hai đường thẳng cắt nhau tại $%s$ nên chỉ có đúng $1$ điểm chung là $%s$.' % (pA, pB, pB, pD, pB, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
