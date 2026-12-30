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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang6_p3_b1_c9_ds6(self):
    n_tot = random.choice([60, 80, 100, 120])
    a = random.choice([12, 16, 18, 20])
    b = random.choice([14, 15, 22])
    rem = n_tot - a - b
    # chon d va k sao cho rem = (k+1)*d
    found = False
    for kv in [2, 3, 4]:
        if rem % (kv + 1) == 0:
            k = kv
            d = rem // (k + 1)
            c = k * d
            found = True
            break
    while not found:
        b += 1
        rem = n_tot - a - b
        for kv in [2, 3, 4]:
            if rem % (kv + 1) == 0:
                k = kv
                d = rem // (k + 1)
                c = k * d
                found = True
                break
    ask = random.choice(['C', 'diff'])
    if ask == 'C':
        ans = c
        ask_txt = 'số lần của đối tượng $C$ bằng bao nhiêu'
        end_txt = 'Vậy số lần của đối tượng $C$ là $%d$.' % c
    else:
        ans = c - d
        ask_txt = 'đối tượng $C$ nhiều hơn đối tượng $D$ bao nhiêu lần'
        end_txt = 'Hiệu số lần là $%d - %d = %d$.' % (c, d, c - d)
    kq_str = str(ans)
    noidungcauhoi = (
        'Tổng số lần xuất hiện của bốn đối tượng $A, B, C, D$ trong $%d$ lần quan sát được ghi ở bảng dưới đây, biết số lần của $C$ gấp $%d$ lần số lần của $D$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Đối tượng & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số lần & $%d$ & $%d$ & $?$ & $?$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Hỏi %s?'
    ) % (n_tot, k, a, b, ask_txt)
    loigiai = ('Tổng số lần của $C$ và $D$ là: $%d - (%d + %d) = %d$.\\\\\nVì số lần của $C$ gấp $%d$ lần của $D$ nên tổng đó ứng với $%d + 1 = %d$ phần bằng nhau.\\\\\nSố lần của $D$ là: $%d : %d = %d$; số lần của $C$ là: $%d \\cdot %d = %d$.\\\\\n%s' % (n_tot, a, b, rem, k, k, k + 1, rem, k + 1, d, k, d, c, end_txt))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
