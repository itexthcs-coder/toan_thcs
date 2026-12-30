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


def bt_dang15_p1_b6_c8_hh6(self):
    v = random.choice(['O', 'A', 'M', 'K'])
    mode = random.choice(['vuong_nhon', 'vuong_tu', 'bet'])
    if mode == 'vuong_nhon':
        deg = random.choice([25, 32, 45, 58, 64, 72])
        diff = 90 - deg
        noidungcauhoi = ('Cho $\\widehat{%s} = %d^\\circ$. Số đo góc $\\widehat{%s}$ nhỏ hơn số đo góc vuông bao nhiêu độ?' % (v, deg, v))
        da = '$%d^\\circ$' % diff
        w3 = diff + 20 if deg == diff else deg
        ds = ['$%d^\\circ$' % (180 - deg), '$%d^\\circ$' % (diff + 10), '$%d^\\circ$' % w3]
        loigiai = ('Góc vuông có số đo bằng $90^\\circ$. Vậy góc $\\widehat{%s}$ nhỏ hơn góc vuông là: $90^\\circ - %d^\\circ = %d^\\circ$.' % (v, deg, diff))
    elif mode == 'vuong_tu':
        deg = random.choice([105, 118, 125, 140, 155, 162])
        diff = deg - 90
        noidungcauhoi = ('Cho $\\widehat{%s} = %d^\\circ$. Số đo góc $\\widehat{%s}$ lớn hơn số đo góc vuông bao nhiêu độ?' % (v, deg, v))
        da = '$%d^\\circ$' % diff
        w1 = (diff + 15) if (180 - deg == diff) else (180 - deg)
        ds = ['$%d^\\circ$' % w1, '$%d^\\circ$' % (diff + 10), '$%d^\\circ$' % deg]
        loigiai = ('Góc vuông có số đo bằng $90^\\circ$. Vậy góc $\\widehat{%s}$ lớn hơn góc vuông là: $%d^\\circ - 90^\\circ = %d^\\circ$.' % (v, deg, diff))
    else:
        deg = random.choice([100, 115, 128, 135, 145, 160])
        diff = 180 - deg
        noidungcauhoi = ('Cho $\\widehat{%s} = %d^\\circ$. Số đo góc $\\widehat{%s}$ nhỏ hơn số đo góc bẹt bao nhiêu độ?' % (v, deg, v))
        da = '$%d^\\circ$' % diff
        w1 = (diff + 20) if (deg - 90 == diff) else (deg - 90)
        ds = ['$%d^\\circ$' % w1, '$%d^\\circ$' % (diff + 15), '$%d^\\circ$' % deg]
        loigiai = ('Góc bẹt có số đo bằng $180^\\circ$. Vậy góc $\\widehat{%s}$ nhỏ hơn góc bẹt là: $180^\\circ - %d^\\circ = %d^\\circ$.' % (v, deg, diff))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
