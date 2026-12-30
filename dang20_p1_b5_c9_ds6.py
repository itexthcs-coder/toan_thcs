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

def bt_dang20_p1_b5_c9_ds6(self):
    while True:
        r1 = [random.choice([0, 1]) for _ in range(8)]
        r2 = [random.choice([0, 1]) for _ in range(8)]
        s1, s2 = sum(r1), sum(r2)
        if s1 != s2 and 2 <= s1 <= 6 and 2 <= s2 <= 6:
            break
    if s1 > s2:
        da = 'Sự kiện $A$ xảy ra, sự kiện $B$ không xảy ra'
        ds = [
            'Sự kiện $B$ xảy ra, sự kiện $A$ không xảy ra',
            'Cả hai sự kiện $A$ và $B$ đều xảy ra',
            'Cả hai sự kiện $A$ và $B$ đều không xảy ra',
        ]
        lg = 'Tổng điểm dãy $I$ là $%d$, tổng điểm dãy $II$ là $%d$. Vì $%d > %d$ nên sự kiện $A$ xảy ra và sự kiện $B$ không xảy ra.' % (s1, s2, s1, s2)
    else:
        da = 'Sự kiện $B$ xảy ra, sự kiện $A$ không xảy ra'
        ds = [
            'Sự kiện $A$ xảy ra, sự kiện $B$ không xảy ra',
            'Cả hai sự kiện $A$ và $B$ đều xảy ra',
            'Cả hai sự kiện $A$ và $B$ đều không xảy ra',
        ]
        lg = 'Tổng điểm dãy $I$ là $%d$, tổng điểm dãy $II$ là $%d$. Vì $%d > %d$ nên sự kiện $B$ xảy ra và sự kiện $A$ không xảy ra.' % (s1, s2, s2, s1)
    noidungcauhoi = (
        'Thực hiện $8$ lượt thử độc lập cho hai dãy $I$ và $II$, ghi lại điểm số ($0$ hoặc $1$) ở mỗi lượt như bảng sau:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|}\n'
        '\\hline\n'
        'Lượt & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ & $7$ & $8$ \\\\\n'
        '\\hline\n'
        'Dãy $I$ & $%s$ \\\\\n'
        '\\hline\n'
        'Dãy $II$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Gọi $A$ là sự kiện ``Tổng điểm dãy $I$ lớn hơn tổng điểm dãy $II$\'\' và $B$ là sự kiện ``Tổng điểm dãy $II$ lớn hơn tổng điểm dãy $I$\'\'. Khẳng định nào sau đây đúng?'
    ) % ('$ & $'.join(str(x) for x in r1), '$ & $'.join(str(x) for x in r2))
    return _p1_wrap(noidungcauhoi, da, ds, lg)
