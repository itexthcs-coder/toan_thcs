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


def bt_dang4_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'H', 'D', 'E'], 4)
    pA, pB, pH, pC = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.6,2.5);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (2.1,0);\n'
        '\\coordinate (C) at (4.6,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(H);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (H) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pH, pC)
    noidungcauhoi = ('Quan sát tam giác $%s%s%s$ với điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ như hình vẽ dưới đây:\\\\\n%s' % (pA, pB, pC, pH, pB, pC, tikz))
    pair1 = (
        ('\\True Có tất cả $3$ góc có đỉnh $%s$ trên hình vẽ là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pA, pB, pA, pH, pH, pA, pC, pB, pA, pC),
         'Đúng. Từ đỉnh $%s$ có $3$ tia $%s%s, %s%s, %s%s$ tạo thành $3$ góc là $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (pA, pA, pB, pA, pH, pA, pC, pB, pA, pH, pH, pA, pC, pB, pA, pC)),
        ('Chỉ có $2$ góc có đỉnh $%s$ trên hình vẽ là $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pA, pB, pA, pH, pH, pA, pC),
         'Sai. Ngoài hai góc đó còn có góc $\\widehat{%s%s%s}$ cũng có đỉnh $%s$.' % (pB, pA, pC, pA)),
    )
    pair2 = (
        ('\\True Kể cả góc bẹt, có tất cả $3$ góc có đỉnh $%s$ trên hình vẽ (trong đó có góc bẹt $\\widehat{%s%s%s}$)' % (pH, pB, pH, pC),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s, %s%s$ đối nhau tạo góc bẹt $\\widehat{%s%s%s}$, cùng hai góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ thành $3$ góc đỉnh $%s$.' % (pH, pB, pC, pH, pB, pH, pC, pB, pH, pC, pB, pH, pA, pA, pH, pC, pH)),
        ('Tại đỉnh $%s$ chỉ có $2$ góc và không có góc bẹt nào' % pH,
         'Sai. Do $%s$ nằm giữa $%s$ và $%s$ nên $\\widehat{%s%s%s}$ là góc bẹt đỉnh $%s$.' % (pH, pB, pC, pB, pH, pC, pH)),
    )
    pair3 = (
        ('\\True Điểm $%s$ là điểm trong của góc $%s%s%s$' % (pH, pB, pA, pC),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ thuộc hai cạnh $%s%s, %s%s$ nên $%s$ là điểm trong của góc $\\widehat{%s%s%s}$.' % (pH, pB, pC, pA, pB, pA, pC, pH, pB, pA, pC)),
        ('Điểm $%s$ là điểm trong của góc $%s%s%s$' % (pB, pH, pA, pC),
         'Sai. Điểm $%s$ nằm bên ngoài góc $\\widehat{%s%s%s}$ nên không phải điểm trong.' % (pB, pH, pA, pC)),
    )
    pair4 = (
        ('\\True Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là cùng một góc có đỉnh $%s$' % (pA, pB, pH, pA, pB, pC, pB),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ trùng nhau, suy ra $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là cùng một góc.' % (pH, pB, pC, pB, pH, pB, pC, pA, pB, pH, pA, pB, pC)),
        ('Hai góc $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là hai góc khác nhau' % (pA, pB, pH, pA, pB, pC),
         'Sai. Hai tia $%s%s$ và $%s%s$ trùng nhau nên $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ là một góc.' % (pB, pH, pB, pC, pA, pB, pH, pA, pB, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
