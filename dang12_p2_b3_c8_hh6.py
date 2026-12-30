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
def bt_dang12_p2_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    ab_10 = random.choice([15, 25, 35])
    bc_10 = random.choice([30, 40, 50])
    cd_10 = random.choice([25, 35, 45])
    ac_10 = ab_10 + bc_10
    bd_10 = bc_10 + cd_10
    ad_10 = ab_10 + bc_10 + cd_10
    ab_dec = Decimal(str(ab_10)) / Decimal('10')
    bc_dec = Decimal(str(bc_10)) / Decimal('10')
    cd_dec = Decimal(str(cd_10)) / Decimal('10')
    ac_dec = Decimal(str(ac_10)) / Decimal('10')
    bd_dec = Decimal(str(bd_10)) / Decimal('10')
    ad_dec = Decimal(str(ad_10)) / Decimal('10')
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.6,0);\n'
        '\\coordinate (B) at (1.9,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (D) at (5.2,0);\n'
        '\\draw[line width=1pt] (0,0)--(5.8,0);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Cho bốn điểm $%s, %s, %s, %s$ thẳng hàng theo thứ tự như hình vẽ dưới đây. Biết $%s%s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$:\\\\\n%s' % (pA, pB, pC, pD, pA, pD, _fmt_dec(ad_dec), pA, pC, _fmt_dec(ac_dec), pB, pD, _fmt_dec(bd_dec), tikz))
    pair1 = (
        ('\\True $%s%s = %s\\text{ cm}$' % (pC, pD, _fmt_dec(cd_dec)),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pC, pA, pD, pC, pD, pA, pD, pA, pC, _fmt_dec(ad_dec), _fmt_dec(ac_dec), _fmt_dec(cd_dec))),
        ('$%s%s = %s\\text{ cm}$' % (pC, pD, _fmt_dec(cd_dec + Decimal('1'))),
         'Sai. Ta có $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pC, pD, pA, pD, pA, pC, _fmt_dec(ad_dec), _fmt_dec(ac_dec), _fmt_dec(cd_dec))),
    )
    pair2 = (
        ('\\True $%s%s = %s\\text{ cm}$' % (pB, pC, _fmt_dec(bc_dec)),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pC, pB, pD, pB, pC, pB, pD, pC, pD, _fmt_dec(bd_dec), _fmt_dec(cd_dec), _fmt_dec(bc_dec))),
        ('$%s%s = %s\\text{ cm}$' % (pB, pC, _fmt_dec(ad_dec - ac_dec)),
         'Sai. $%s - %s = %s\\text{ cm}$ là độ dài đoạn $%s%s$; còn $%s%s = %s%s - %s%s = %s\\text{ (cm)}$.' % (_fmt_dec(ad_dec), _fmt_dec(ac_dec), _fmt_dec(cd_dec), pC, pD, pB, pC, pB, pD, pC, pD, _fmt_dec(bc_dec))),
    )
    pair3 = (
        ('\\True $%s%s + %s%s = %s%s + %s%s$' % (pA, pC, pB, pD, pA, pD, pB, pC),
         'Đúng. Ta có $%s%s + %s%s = %s + %s = %s\\text{ cm}$ và $%s%s + %s%s = %s + %s = %s\\text{ cm}$.' % (pA, pC, pB, pD, _fmt_dec(ac_dec), _fmt_dec(bd_dec), _fmt_dec(ac_dec + bd_dec), pA, pD, pB, pC, _fmt_dec(ad_dec), _fmt_dec(bc_dec), _fmt_dec(ad_dec + bc_dec))),
        ('$%s%s = %s%s$' % (pA, pB, pB, pC),
         'Sai. Ta có $%s%s = %s%s - %s%s = %s - %s = %s\\text{ cm}$, khác với $%s%s = %s\\text{ cm}$.' % (pA, pB, pA, pC, pB, pC, _fmt_dec(ac_dec), _fmt_dec(bc_dec), _fmt_dec(ab_dec), pB, pC, _fmt_dec(bc_dec))),
    )
    pair4 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, pB, _fmt_dec(ab_dec)),
         'Đúng. Ta có $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pA, pB, pA, pD, pB, pD, _fmt_dec(ad_dec), _fmt_dec(bd_dec), _fmt_dec(ab_dec))),
        ('$%s%s < %s%s$' % (pB, pC, pA, pB),
         'Sai. Vì $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$ nên $%s%s > %s%s$.' % (pB, pC, _fmt_dec(bc_dec), pA, pB, _fmt_dec(ab_dec), pB, pC, pA, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
