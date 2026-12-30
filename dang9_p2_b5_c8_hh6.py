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


def bt_dang9_p2_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P', 'Q'], 7)
    pA, pB, pC, pM, pN, pP, pQ = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.8,2.8);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (2.0,1.0) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (2.4,0) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (2.1,-0.8) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (-0.6,1.6) circle (1.2pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pM, pN, pP, pQ)
    noidungcauhoi = ('Quan sát tam giác $%s%s%s$ và bốn điểm $%s, %s, %s, %s$ như hình vẽ dưới đây:\\\\\n%s' % (pA, pB, pC, pM, pN, pP, pQ, tikz))
    pair1 = (
        ('\\True Điểm $%s$ là điểm trong của cả ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pM, pB, pA, pC, pA, pC, pB, pC, pB, pA),
         'Đúng. Điểm $%s$ nằm hoàn toàn bên trong tam giác $%s%s%s$ nên thuộc phần trong của cả ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$.' % (pM, pA, pB, pC, pB, pA, pC, pA, pC, pB, pC, pB, pA)),
        ('Điểm $%s$ chỉ nằm trong góc $\\widehat{%s%s%s}$ mà không nằm trong góc $\\widehat{%s%s%s}$' % (pM, pB, pA, pC, pA, pC, pB),
         'Sai. Phần bên trong tam giác $%s%s%s$ là phần giao các điểm trong của cả ba góc tam giác đó.' % (pA, pB, pC)),
    )
    pair2 = (
        ('\\True Điểm $%s$ nằm trong góc $\\widehat{%s%s%s}$ nhưng không nằm trong góc $\\widehat{%s%s%s}$' % (pN, pB, pA, pC, pC, pB, pA),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ thuộc hai cạnh $%s%s, %s%s$ nên $%s$ nằm trong $\\widehat{%s%s%s}$; nhưng $%s$ nằm trên cạnh $%s%s$ của $\\widehat{%s%s%s}$ nên không là điểm trong $\\widehat{%s%s%s}$.' % (pN, pB, pC, pA, pB, pA, pC, pN, pB, pA, pC, pN, pB, pC, pC, pB, pA, pC, pB, pA)),
        ('Điểm $%s$ là điểm trong của cả ba góc tam giác $%s%s%s$' % (pN, pA, pB, pC),
         'Sai. $%s$ nằm trên cạnh $%s%s$ nên không phải điểm trong của $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (pN, pB, pC, pC, pB, pA, pA, pC, pB)),
    )
    pair3 = (
        ('\\True Điểm $%s$ nằm trong góc $\\widehat{%s%s%s}$ nhưng không nằm trong góc $\\widehat{%s%s%s}$ và góc $\\widehat{%s%s%s}$' % (pP, pB, pA, pC, pC, pB, pA, pA, pC, pB),
         'Đúng. Điểm $%s$ nằm giữa hai tia $%s%s, %s%s$ kéo dài (nên nằm trong $\\widehat{%s%s%s}$), nhưng nằm dưới đường thẳng $%s%s$ nên nằm ngoài $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.' % (pP, pA, pB, pA, pC, pB, pA, pC, pB, pC, pC, pB, pA, pA, pC, pB)),
        ('Điểm $%s$ không nằm trong góc nào trong ba góc của tam giác $%s%s%s$' % (pP, pA, pB, pC),
         'Sai. Hai cạnh của góc $\\widehat{%s%s%s}$ là hai tia $%s%s, %s%s$ kéo dài qua $%s, %s$ nên $%s$ vẫn nằm trong góc $\\widehat{%s%s%s}$.' % (pB, pA, pC, pA, pB, pA, pC, pB, pC, pP, pB, pA, pC)),
    )
    pair4 = (
        ('\\True Điểm $%s$ nằm ngoài cả ba góc $\\widehat{%s%s%s}, \\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$' % (pQ, pB, pA, pC, pC, pB, pA, pA, pC, pB),
         'Đúng. Điểm $%s$ nằm phía bên trái cạnh $%s%s$ nên nằm hoàn toàn bên ngoài cả ba góc của tam giác $%s%s%s$.' % (pQ, pA, pB, pA, pB, pC)),
        ('Tất cả các điểm nằm trong góc $\\widehat{%s%s%s}$ đều nằm trong tam giác $%s%s%s$' % (pB, pA, pC, pA, pB, pC),
         'Sai. Chẳng hạn điểm $%s$ nằm trong góc $\\widehat{%s%s%s}$ nhưng nằm ngoài tam giác $%s%s%s$.' % (pP, pB, pA, pC, pA, pB, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
