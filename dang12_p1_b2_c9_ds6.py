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


def bt_dang12_p1_b2_c9_ds6(self):
    k = random.choice([3, 4, 5, 6, 7, 8, 9])
    mults = random.choice([(1, 3, 4), (2, 3, 5), (1, 2, 5), (2, 5, 7), (3, 4, 5)])
    a, b, c = k * mults[0], k * mults[1], k * mults[2]
    g = math.gcd(a, math.gcd(b, c))
    noidungcauhoi = (
        'Cho bảng thống kê số liệu của ba nhóm:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $X$ & $Y$ & $Z$ \\\\\n'
        '\\hline\n'
        'Số lượng & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Để vẽ biểu đồ tranh biểu diễn bảng trên bằng ít biểu tượng nguyên nhất mà mỗi hàng đều có số biểu tượng là số tự nhiên (không dùng nửa biểu tượng), ta nên chọn mỗi biểu tượng ứng với bao nhiêu đơn vị?'
    ) % (a, b, c)
    da = '$%d$' % g
    wrongs = []
    for cand in [1, 2, g + 1, g * 2, max(2, g - 1)]:
        if cand != g and cand not in wrongs:
            wrongs.append(cand)
    ds = ['$%d$' % w for w in wrongs[:3]]
    loigiai = 'Số lượng mỗi biểu tượng ứng với là ước chung lớn nhất của $%d, %d, %d$ để số biểu tượng nguyên ít nhất. Ta có $\\text{ƯCLN}(%d, %d, %d) = %d$. Vậy mỗi biểu tượng nên ứng với $%d$ đơn vị.' % (a, b, c, a, b, c, g, g)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
