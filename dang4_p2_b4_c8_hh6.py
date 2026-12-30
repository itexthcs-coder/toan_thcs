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


def bt_dang4_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pM, pC, pN, pB = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (M) at (1.1,0);\n'
        '\\coordinate (C) at (2.2,0);\n'
        '\\coordinate (N) at (3.9,0);\n'
        '\\coordinate (B) at (5.6,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (M) circle (1pt) node[above] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pM, pC, pN, pB)
    noidungcauhoi = ('Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Gọi $%s, %s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$ (như hình vẽ).\\\n%s' % (pC, pA, pB, pM, pN, pA, pC, pC, pB, tikz))
    pair1 = (
        ('\\True Các điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pN, pB, pM),
         'Đúng. Theo thứ tự $%s, %s, %s, %s, %s$ trên đoạn thẳng $%s%s$, các điểm $%s, %s$ đều nằm về bên phải điểm $%s$ nên chúng nằm cùng phía đối với điểm $%s$.' % (pA, pM, pC, pN, pB, pA, pB, pN, pB, pM, pM)),
        ('Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pA, pB, pC),
         'Sai. Điểm $%s$ nằm giữa $%s$ và $%s$ nên $%s$ và $%s$ nằm khác phía đối với điểm $%s$.' % (pC, pA, pB, pA, pB, pC)),
    )
    pair2 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pC, pM, pN),
         'Đúng. Vì $%s$ thuộc đoạn $%s%s$, $%s$ thuộc đoạn $%s%s$ và $%s$ nằm giữa $%s, %s$ nên $%s$ cũng nằm giữa $%s$ và $%s$.' % (pM, pA, pC, pN, pC, pB, pC, pA, pB, pC, pM, pN)),
        ('Điểm $%s$ là mút chung của hai đoạn thẳng $%s%s$ và $%s%s$' % (pC, pA, pM, pN, pB),
         'Sai. Hai đoạn thẳng $%s%s$ và $%s%s$ không có điểm chung nào, chúng không có mút chung là $%s$.' % (pA, pM, pN, pB, pC)),
    )
    pair3 = (
        ('\\True Tia đối của tia $%s%s$ là tia $%s%s$' % (pC, pN, pC, pM),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ chung gốc $%s$ và đối nhau.' % (pC, pM, pN, pC, pN, pC, pM, pC)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pM, pC, pN, pB),
         'Sai. Hai tia $%s%s$ và $%s%s$ không chung gốc ($%s \\neq %s$) nên không phải hai tia đối nhau.' % (pM, pC, pN, pB, pM, pN)),
    )
    pair4 = (
        ('\\True Điểm $%s$ là mút chung của cả bốn đoạn thẳng $%s%s, %s%s, %s%s, %s%s$' % (pC, pC, pA, pC, pM, pC, pN, pC, pB),
         'Đúng. Tất cả bốn đoạn thẳng $%s%s, %s%s, %s%s, %s%s$ đều có một đầu mút là điểm $%s$.' % (pC, pA, pC, pM, pC, pN, pC, pB, pC)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pC, pA, pC, pN),
         'Sai. Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau, không trùng nhau.' % (pC, pA, pC, pN)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
