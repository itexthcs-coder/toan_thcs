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


def bt_dang4_p1_b2_c9_ds6(self):
    vals_a = random.sample(range(12, 35), 4)
    vals_b = random.sample(range(40, 85), 4)
    names = ['$H_1$', '$H_2$', '$H_3$', '$H_4$']
    mode = random.choice(['max_a', 'min_b', 'unit'])
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm đối tượng & $H_1$ & $H_2$ & $H_3$ & $H_4$ \\\\\n'
        '\\hline\n'
        'Chu vi ($\\text{cm}$) & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        'Diện tích ($\\text{cm}^2$) & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (vals_a[0], vals_a[1], vals_a[2], vals_a[3], vals_b[0], vals_b[1], vals_b[2], vals_b[3])
    if mode == 'max_a':
        idx = vals_a.index(max(vals_a))
        noidungcauhoi = 'Cho bảng thống kê sau đây:\\\\\n%s\nTheo bảng trên, nhóm đối tượng nào có chu vi lớn nhất?' % tbl
        da = names[idx]
        ds = [names[i] for i in range(4) if i != idx]
        loigiai = 'So sánh các số đo chu vi ($%s\\text{ cm}$), giá trị lớn nhất là $%d\\text{ cm}$, ứng với nhóm %s.' % (', '.join(str(v) for v in vals_a), vals_a[idx], da)
    elif mode == 'min_b':
        idx = vals_b.index(min(vals_b))
        noidungcauhoi = 'Cho bảng thống kê sau đây:\\\\\n%s\nTheo bảng trên, nhóm đối tượng nào có diện tích nhỏ nhất?' % tbl
        da = names[idx]
        ds = [names[i] for i in range(4) if i != idx]
        loigiai = 'So sánh các số đo diện tích ($%s\\text{ cm}^2$), giá trị nhỏ nhất là $%d\\text{ cm}^2$, ứng với nhóm %s.' % (', '.join(str(v) for v in vals_b), vals_b[idx], da)
    else:
        noidungcauhoi = 'Cho bảng thống kê sau đây:\\\\\n%s\nĐơn vị đo diện tích được dùng trong bảng thống kê trên là gì?' % tbl
        da = '$\\text{cm}^2$'
        ds = ['$\\text{cm}$', '$\\text{m}^2$', '$\\text{dm}^2$']
        loigiai = 'Nhìn vào tiêu đề hàng thứ ba của bảng thống kê, đơn vị đo diện tích là $\\text{cm}^2$.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
