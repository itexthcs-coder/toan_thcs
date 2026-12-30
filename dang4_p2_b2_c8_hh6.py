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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang4_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 4)
    pA, pB, pC, pD = pts
    pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n')])
    lx, ly = pair
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.9,1.0);\n'
        '\\coordinate (B) at (2.1,1.0);\n'
        '\\coordinate (C) at (3.3,1.0);\n'
        '\\coordinate (D) at (4.5,1.0);\n'
        '\\draw[line width=1pt] (0.1,1.0)--(5.3,1.0);\n'
        '\\node[left] at (0.1,1.0) {$%s$};\n'
        '\\node[right] at (5.3,1.0) {$%s$};\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (lx, ly, pA, pB, pC, pD)
    noidungcauhoi = ('Quan sát bốn điểm $%s, %s, %s, %s$ cùng thuộc đường thẳng $%s%s$ như hình vẽ dưới đây.\\\\\n%s' % (pA, pB, pC, pD, lx, ly, tikz))
    pair1 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pB, pA, pB, pC),
         'Đúng. Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, nên tia $%s%s$ và tia $%s%s$ chung gốc $%s$ và tạo thành đường thẳng $%s%s$, tức là hai tia đối nhau.' % (pB, pA, pC, pB, pA, pB, pC, pB, lx, ly)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pB, pD, pC, pA),
         'Sai. Hai tia $%s%s$ và $%s%s$ có hai gốc khác nhau ($%s \\ne %s$) nên không phải hai tia đối nhau.' % (pB, pD, pC, pA, pB, pC)),
    )
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pB, pC, pB, pD),
         'Đúng. Cả hai điểm $%s$ và $%s$ nằm về cùng một phía bên phải của $%s$, nên tia $%s%s$ và tia $%s%s$ trùng nhau (cùng là tia $%s%s$).' % (pC, pD, pB, pB, pC, pB, pD, pB, ly)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pA, pD, pB, pD),
         'Sai. Tia $%s%s$ có gốc $%s$ còn tia $%s%s$ có gốc $%s$, khác gốc nên chúng không trùng nhau.' % (pA, pD, pA, pB, pD, pB)),
    )
    pair3 = (
        ('\\True Điểm $%s$ thuộc cả hai tia $%s%s$ và $%s%s$' % (pB, pA, pD, pD, pC),
         'Đúng. Tia $%s%s$ đi từ $%s$ qua $%s, %s, %s$ và tia $%s%s$ đi từ $%s$ qua $%s, %s, %s$, nên điểm $%s$ thuộc cả hai tia đó.' % (pA, pD, pA, pB, pC, pD, pD, pC, pD, pC, pB, pA, pB)),
        ('Điểm $%s$ thuộc tia $%s%s$' % (pD, pC, pA),
         'Sai. Tia $%s%s$ hướng từ $%s$ về phía $%s$ (bên trái), còn $%s$ nằm ở bên phải của $%s$ nên $%s$ không thuộc tia $%s%s$.' % (pC, pA, pC, pA, pD, pC, pD, pC, pA)),
    )
    pair4 = (
        ('\\True Trên hình vẽ có tất cả $8$ tia phân biệt có gốc là một trong bốn điểm $%s, %s, %s, %s$' % (pA, pB, pC, pD),
         'Đúng. Mỗi điểm trong $4$ điểm $%s, %s, %s, %s$ là gốc của $2$ tia đối nhau hướng về phía $%s$ và phía $%s$, tổng cộng có $2 \\cdot 4 = 8$ tia phân biệt.' % (pA, pB, pC, pD, lx, ly)),
        ('Trên hình vẽ chỉ có $4$ tia phân biệt có gốc là một trong bốn điểm $%s, %s, %s, %s$' % (pA, pB, pC, pD),
         'Sai. Có $4$ điểm, mỗi điểm tạo ra $2$ tia đối nhau nên có $4 \\cdot 2 = 8$ tia phân biệt.' % ()),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
