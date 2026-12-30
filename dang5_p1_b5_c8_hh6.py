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


def bt_dang5_p1_b5_c8_hh6(self):
    pts = random.sample(['D', 'E', 'F', 'M', 'N', 'P'], 3)
    pD, pE, pF = pts
    mark = random.choice(['D', 'E', 'F'])
    if mark == 'D':
        mark_pt = pD
        arc_cmd = '\\draw[line width=1pt] (1.03,2.10) arc (-116:-39:0.5);'
        da = '$\\widehat{%s%s%s}$ (hoặc $\\widehat{%s}$)' % (pE, pD, pF, pD)
        ds = [
            '$\\widehat{%s%s%s}$' % (pD, pE, pF),
            '$\\widehat{%s%s%s}$' % (pD, pF, pE),
            '$\\widehat{%s%s%s}$' % (pE, pF, pD),
        ]
        lg_detail = 'vòng cung nối hai cạnh xuất phát từ đỉnh $%s$ là $%s%s$ và $%s%s$ nên đó là góc $%s%s%s$' % (pD, pD, pE, pD, pF, pE, pD, pF)
    elif mark == 'E':
        mark_pt = pE
        arc_cmd = '\\draw[line width=1pt] (0.5,0) arc (0:64:0.5);'
        da = '$\\widehat{%s%s%s}$ (hoặc $\\widehat{%s}$)' % (pD, pE, pF, pE)
        ds = [
            '$\\widehat{%s%s%s}$' % (pE, pD, pF),
            '$\\widehat{%s%s%s}$' % (pD, pF, pE),
            '$\\widehat{%s%s%s}$' % (pE, pF, pD),
        ]
        lg_detail = 'vòng cung nối hai cạnh xuất phát từ đỉnh $%s$ là $%s%s$ và $%s%s$ nên đó là góc $%s%s%s$' % (pE, pE, pD, pE, pF, pD, pE, pF)
    else:
        mark_pt = pF
        arc_cmd = '\\draw[line width=1pt] (3.9,0) arc (180:141:0.5);'
        da = '$\\widehat{%s%s%s}$ (hoặc $\\widehat{%s}$)' % (pD, pF, pE, pF)
        ds = [
            '$\\widehat{%s%s%s}$' % (pE, pD, pF),
            '$\\widehat{%s%s%s}$' % (pD, pE, pF),
            '$\\widehat{%s%s%s}$' % (pF, pD, pE),
        ]
        lg_detail = 'vòng cung nối hai cạnh xuất phát từ đỉnh $%s$ là $%s%s$ và $%s%s$ nên đó là góc $%s%s%s$' % (pF, pF, pD, pF, pE, pD, pF, pE)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (E) at (0,0);\n'
        '\\coordinate (F) at (4.4,0);\n'
        '\\coordinate (D) at (1.25,2.55);\n'
        '\\draw[line width=1pt] (E)--(F)--(D)--cycle;\n'
        '%s\n'
        '\\fill (D) circle (1pt) node[above] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (F) circle (1pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (arc_cmd, pD, pE, pF)
    noidungcauhoi = ('Quan sát hình vẽ dưới đây. Góc được đánh dấu bằng vòng cung nhỏ là góc nào?\\\\\n%s' % tikz)
    loigiai = ('Trên hình vẽ, %s (viết kí hiệu là $\\widehat{%s}$, hay góc $%s$).' % (lg_detail, mark_pt, mark_pt))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
