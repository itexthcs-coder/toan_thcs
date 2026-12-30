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


def bt_dang18_p1_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 2)
    pA, pB = pts
    r1, r2 = random.choice([('x', 'y'), ('m', 'n')])
    noidungcauhoi = ('Vẽ đường thẳng $%s%s$, lấy điểm $%s$ thuộc đường thẳng $%s%s$ và điểm $%s$ không thuộc đường thẳng $%s%s$, rồi nối $%s$ với $%s$. Có tất cả bao nhiêu góc có đỉnh là điểm $%s$ (kể cả góc bẹt)?' % (r1, r2, pA, r1, r2, pB, r1, r2, pA, pB, pA))
    da = '$3$ góc (trong đó có $1$ góc bẹt)'
    ds = [
        '$2$ góc (không có góc bẹt nào)',
        '$3$ góc (trong đó có $2$ góc bẹt)',
        '$4$ góc (trong đó có $1$ góc bẹt)',
    ]
    loigiai = ('Từ đỉnh $%s$ có $3$ tia phân biệt là $%s%s, %s%s, %s%s$. Các tia này tạo thành $3$ góc có đỉnh $%s$ là $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và góc bẹt $\\widehat{%s%s%s}$.' % (pA, pA, r1, pA, r2, pA, pB, pA, r1, pA, pB, pB, pA, r2, r1, pA, r2))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
