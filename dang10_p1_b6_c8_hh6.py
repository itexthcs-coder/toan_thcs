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


def bt_dang10_p1_b6_c8_hh6(self):
    names = random.sample(['xAy', 'EOF', 'mHn', 'pIq', 'aOb'], 3)
    degs = sorted(random.sample([25, 35, 50, 65, 80, 95, 110, 130, 155], 3))
    pairs = list(zip(names, degs))
    shown = pairs[:]
    random.shuffle(shown)
    order = random.choice(['tang', 'giam'])
    if order == 'tang':
        ordered = pairs
        noidungcauhoi = ('Cho ba góc $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$. Sắp xếp các góc trên theo thứ tự tăng dần của số đo góc là:' % (shown[0][0], shown[0][1], shown[1][0], shown[1][1], shown[2][0], shown[2][1]))
        da = '$\\widehat{%s} < \\widehat{%s} < \\widehat{%s}$' % (ordered[0][0], ordered[1][0], ordered[2][0])
        ds = [
            '$\\widehat{%s} < \\widehat{%s} < \\widehat{%s}$' % (ordered[2][0], ordered[1][0], ordered[0][0]),
            '$\\widehat{%s} < \\widehat{%s} < \\widehat{%s}$' % (ordered[1][0], ordered[0][0], ordered[2][0]),
            '$\\widehat{%s} < \\widehat{%s} < \\widehat{%s}$' % (ordered[0][0], ordered[2][0], ordered[1][0]),
        ]
        loigiai = ('Ta có $%d^\\circ < %d^\\circ < %d^\\circ$, suy ra $\\widehat{%s} < \\widehat{%s} < \\widehat{%s}$.' % (ordered[0][1], ordered[1][1], ordered[2][1], ordered[0][0], ordered[1][0], ordered[2][0]))
    else:
        ordered = list(reversed(pairs))
        noidungcauhoi = ('Cho ba góc $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$, $\\widehat{%s} = %d^\\circ$. Sắp xếp các góc trên theo thứ tự giảm dần của số đo góc là:' % (shown[0][0], shown[0][1], shown[1][0], shown[1][1], shown[2][0], shown[2][1]))
        da = '$\\widehat{%s} > \\widehat{%s} > \\widehat{%s}$' % (ordered[0][0], ordered[1][0], ordered[2][0])
        ds = [
            '$\\widehat{%s} > \\widehat{%s} > \\widehat{%s}$' % (ordered[2][0], ordered[1][0], ordered[0][0]),
            '$\\widehat{%s} > \\widehat{%s} > \\widehat{%s}$' % (ordered[1][0], ordered[0][0], ordered[2][0]),
            '$\\widehat{%s} > \\widehat{%s} > \\widehat{%s}$' % (ordered[0][0], ordered[2][0], ordered[1][0]),
        ]
        loigiai = ('Ta có $%d^\\circ > %d^\\circ > %d^\\circ$, suy ra $\\widehat{%s} > \\widehat{%s} > \\widehat{%s}$.' % (ordered[0][1], ordered[1][1], ordered[2][1], ordered[0][0], ordered[1][0], ordered[2][0]))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
