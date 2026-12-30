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


def bt_dang14_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P'], 5)
    pA, pB, p1, p2, p3 = pts
    x = random.choice([2, 3, 4, 5])
    m3b = Decimal(str(x)) / Decimal('2')
    m2b = 2 * m3b
    m1b = 4 * m3b
    ab = 8 * m3b
    m1m2 = m2b
    m1m3 = m2b + m3b
    am2 = 6 * m3b
    s_ab = _fmt_dec(ab)
    s_m1b = _fmt_dec(m1b)
    s_m2b = _fmt_dec(m2b)
    s_m3b = _fmt_dec(m3b)
    s_m1m3 = _fmt_dec(m1m3)
    s_am2 = _fmt_dec(am2)
    noidungcauhoi = ('Cho đoạn thẳng $%s%s = %s\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$, $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s$ là trung điểm của đoạn thẳng $%s%s$.' % (pA, pB, s_ab, p1, pA, pB, p2, p1, pB, p3, p2, pB))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (p2, pB, s_m2b),
         'Đúng. Ta có $%s%s = \\dfrac{%s%s}{2} = %s\\text{ cm}$, suy ra $%s%s = \\dfrac{%s%s}{2} = %s\\text{ (cm)}$.' % (p1, pB, pA, pB, s_m1b, p2, pB, p1, pB, s_m2b)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (p2, pB, s_m1b),
         'Sai. $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%s}{4} = %s\\text{ (cm)}$.' % (p2, p1, pB, p2, pB, s_ab, s_m2b)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (p3, pB, s_m3b),
         'Đúng. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.' % (p3, p2, pB, p3, pB, p2, pB, s_m2b, s_m3b)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $\\dfrac{1}{6}$ độ dài đoạn thẳng $%s%s$' % (p3, pB, pA, pB),
         'Sai. Sau ba lần chia đôi liên tiếp, $%s%s = \\dfrac{1}{2^3}%s%s = \\dfrac{1}{8}%s%s$.' % (p3, pB, pA, pB, pA, pB)),
    )
    pair3 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (p1, p3, s_m1m3),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.' % (p2, p1, p3, p1, p3, p1, p2, p2, p3, s_m2b, s_m3b, s_m1m3)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pA, p2, s_m1b),
         'Sai. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.' % (p1, pA, p2, pA, p2, pA, p1, p1, p2, s_m1b, s_m2b, s_am2)),
    )
    pair4 = (
        ('\\True Đoạn thẳng $%s%s$ dài gấp $%d$ lần đoạn thẳng $%s%s$' % (pA, p2, 6, p3, pB),
         'Đúng. Ta có $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$ mà $%s = 6 \\cdot %s$.' % (pA, p2, s_am2, p3, pB, s_m3b, s_am2, s_m3b)),
        ('Điểm $%s$ là trung điểm của đoạn thẳng $%s%s$' % (p2, pA, pB),
         'Sai. Trung điểm của $%s%s$ là $%s$, còn $%s$ cách $%s$ một khoảng $%s\\text{ cm} > %s\\text{ cm} = %s%s$.' % (pA, pB, p1, p2, pA, s_am2, s_m2b, p2, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
