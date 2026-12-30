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


def bt_dang15_p1_b2_c9_ds6(self):
    b1 = random.choice([15, 20])
    b2 = b1 + 10
    b3 = b2 + 10
    raw = random.sample(range(b1, b3 + 12), 10)
    g1 = [v for v in raw if b1 <= v < b2]
    g2 = [v for v in raw if b2 <= v < b3]
    g3 = [v for v in raw if v >= b3]
    while min(len(g1), len(g2), len(g3)) == 0:
        raw = random.sample(range(b1, b3 + 12), 10)
        g1 = [v for v in raw if b1 <= v < b2]
        g2 = [v for v in raw if b2 <= v < b3]
        g3 = [v for v in raw if v >= b3]
    grp = random.choice([1, 2, 3])
    if grp == 1:
        g_name = 'Mức $I$ (từ $%d$ đến dưới $%d$)' % (b1, b2)
        ans = len(g1)
        matched = g1
    elif grp == 2:
        g_name = 'Mức $II$ (từ $%d$ đến dưới $%d$)' % (b2, b3)
        ans = len(g2)
        matched = g2
    else:
        g_name = 'Mức $III$ (từ $%d$ trở lên)' % b3
        ans = len(g3)
        matched = g3
    raw_txt = '; '.join('$%d$' % x for x in raw)
    noidungcauhoi = (
        'Cho dãy gồm $10$ số tự nhiên:\\\\\n%s.\\\\\n'
        'Người ta phân loại các số trên vào bảng thống kê theo ba nhóm: từ $%d$ đến dưới $%d$ (Mức $I$), từ $%d$ đến dưới $%d$ (Mức $II$), từ $%d$ trở lên (Mức $III$). '
        'Số lượng các số thuộc %s là bao nhiêu?'
    ) % (raw_txt, b1, b2, b2, b3, b3, g_name)
    da = '$%d$' % ans
    pool = [v for v in [ans + 1, ans - 1, ans + 2, 10 - ans] if v > 0 and v != ans]
    ds = ['$%d$' % v for v in pool[:3]]
    loigiai = 'Các số thuộc %s trong dãy trên gồm: $%s$, gồm $%d$ số.' % (g_name, ', '.join(str(x) for x in matched), ans)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
