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


def bt_dang3_p1_b5_c8_hh6(self):
    style = random.choice(['point', 'ray'])
    if style == 'point':
        pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'M', 'N', 'P'], 3)
        pA, pV, pB = pts
        ang = '%s%s%s' % (pA, pV, pB)
        c1, c2 = '%s%s' % (pV, pA), '%s%s' % (pV, pB)
        w1, w2 = '%s%s' % (pA, pV), '%s%s' % (pB, pV)
    else:
        v = random.choice(['O', 'M', 'I', 'K'])
        r1, r2 = random.choice([('x', 'y'), ('m', 'n'), ('a', 'b')])
        pA, pV, pB = r1, v, r2
        ang = '%s%s%s' % (r1, v, r2)
        c1, c2 = '%s%s' % (v, r1), '%s%s' % (v, r2)
        w1, w2 = '%s%s' % (r1, v), '%s%s' % (r2, v)
    noidungcauhoi = ('Cho góc có kí hiệu là $\\widehat{%s}$. Đỉnh và hai cạnh của góc đó lần lượt là:' % ang)
    da = 'Đỉnh $%s$, hai cạnh là hai tia $%s$ và $%s$' % (pV, c1, c2)
    ds = [
        'Đỉnh $%s$, hai cạnh là hai tia $%s$ và $%s$' % (pA, w1, c2),
        'Đỉnh $%s$, hai cạnh là hai tia $%s$ và $%s$' % (pB, c1, w2),
        'Đỉnh $%s$, hai cạnh là hai tia $%s$ và $%s$' % (pV, w1, w2),
    ]
    loigiai = ('Trong kí hiệu $\\widehat{%s}$, chữ cái ở giữa chỉ đỉnh góc là $%s$, còn hai cạnh của góc là hai tia xuất phát từ đỉnh $%s$, tức là tia $%s$ và tia $%s$.' % (ang, pV, pV, c1, c2))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
