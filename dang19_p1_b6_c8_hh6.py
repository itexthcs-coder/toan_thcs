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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang19_p1_b6_c8_hh6(self):
    g1, g2 = random.sample(['xOy', 'mAn', 'pIq', 'aOb'], 2)
    mode = random.choice(['mul', 'div'])
    if mode == 'mul':
        a = random.choice([20, 25, 30, 35, 45, 50, 60])
        if a in (20, 25, 35, 45):
            k = random.choice([2, 3, 4])
        elif a == 30:
            k = random.choice([2, 3, 4, 5])
        else:
            k = random.choice([2, 3])
        val = a * k
        noidungcauhoi = ('Cho $\\widehat{%s} = %d^\\circ$ và số đo góc $\\widehat{%s}$ gấp $%d$ lần số đo góc $\\widehat{%s}$. Khi đó góc $\\widehat{%s}$ có số đo bằng bao nhiêu và là loại góc nào?' % (g1, a, g2, k, g1, g2))
        calc_str = '$%d^\\circ \\cdot %d = %d^\\circ$' % (a, k, val)
    else:
        val, k = random.choice([(45, 2), (30, 3), (45, 3), (60, 2), (40, 3), (36, 5), (60, 3)])
        a = val * k
        noidungcauhoi = ('Cho $\\widehat{%s} = %d^\\circ$ và số đo góc $\\widehat{%s}$ bằng $\\dfrac{1}{%d}$ số đo góc $\\widehat{%s}$. Khi đó góc $\\widehat{%s}$ có số đo bằng bao nhiêu và là loại góc nào?' % (g1, a, g2, k, g1, g2))
        calc_str = '$%d^\\circ : %d = %d^\\circ$' % (a, k, val)
    if val < 90:
        tp = 'góc nhọn'
        cond_txt = '$0^\\circ < %d^\\circ < 90^\\circ$' % val
    elif val == 90:
        tp = 'góc vuông'
        cond_txt = 'góc này bằng $90^\\circ$'
    elif val < 180:
        tp = 'góc tù'
        cond_txt = '$90^\\circ < %d^\\circ < 180^\\circ$' % val
    else:
        tp = 'góc bẹt'
        cond_txt = 'góc này bằng $180^\\circ$'
    da = '$%d^\\circ$ và là %s' % (val, tp)
    all_tps = ['góc nhọn', 'góc vuông', 'góc tù', 'góc bẹt']
    other_tps = [t for t in all_tps if t != tp]
    w_val = val + 15 if val <= 165 else val - 15
    if w_val == 90:
        w_val += 5
    ds = [
        '$%d^\\circ$ và là %s' % (val, other_tps[0]),
        '$%d^\\circ$ và là %s' % (w_val, tp),
        '$%d^\\circ$ và là %s' % (w_val, other_tps[1]),
    ]
    loigiai = ('Số đo góc $\\widehat{%s}$ là %s. Vì %s nên $\\widehat{%s}$ là %s.' % (g2, calc_str, cond_txt, g2, tp))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
