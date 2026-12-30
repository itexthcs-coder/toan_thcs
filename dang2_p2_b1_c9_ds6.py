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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang2_p2_b1_c9_ds6(self):
    ang_bad = random.choice([185, 195, 210])
    prime_bad = random.choice([9, 15, 21])
    neg_bad = random.choice([-2, -4, -7])
    k = random.choice([3, 4, 5])
    noidungcauhoi = 'Xét tính hợp lí của bốn dãy dữ liệu toán học dưới đây:'
    p1 = (
        ('\\True Dãy số đo các góc "$30^\\circ; 90^\\circ; 145^\\circ; %d^\\circ$" có dữ liệu không hợp lí là $%d^\\circ$' % (ang_bad, ang_bad),
         'Đúng. Số đo một góc không vượt quá $180^\\circ$, nên $%d^\\circ$ không hợp lí.' % ang_bad),
        ('Dãy số đo các góc "$30^\\circ; 90^\\circ; 145^\\circ; %d^\\circ$" hoàn toàn hợp lí' % ang_bad,
         'Sai. Giá trị $%d^\\circ > 180^\\circ$ là số liệu không hợp lí.' % ang_bad),
    )
    p2 = (
        ('\\True Dãy các số nguyên tố "$2; 3; 5; %d; 11$" có phần tử không hợp lí là $%d$' % (prime_bad, prime_bad),
         'Đúng. Số $%d$ là hợp số nên không thuộc dãy các số nguyên tố.' % prime_bad),
        ('Trong dãy các số nguyên tố "$2; 3; 5; %d; 11$", phần tử không hợp lí là $2$' % prime_bad,
         'Sai. $2$ là số nguyên tố chẵn duy nhất; phần tử không hợp lí là hợp số $%d$.' % prime_bad),
    )
    p3 = (
        ('\\True Dãy số điểm phân biệt trên các đường thẳng "$4; 7; %d; 10$" chứa số liệu không hợp lí là $%d$' % (neg_bad, neg_bad),
         'Đúng. Số điểm đếm được phải là số tự nhiên nên số âm $%d$ không hợp lí.' % neg_bad),
        ('Dãy số các bội của $%d$ gồm "$%d; %d; %d; %d$" không có số liệu nào sai' % (k, k, 2 * k, 3 * k, 4 * k + 1),
         'Sai. Số $%d$ không chia hết cho $%d$ nên không hợp lí.' % (4 * k + 1, k)),
    )
    p4 = (
        ('\\True Dãy bốn ước tự nhiên của $24$ gồm "$1; 3; 6; 12$" là hoàn toàn hợp lí',
         'Đúng. Cả bốn số $1, 3, 6, 12$ đều là ước tự nhiên của $24$.'),
        ('Dãy bốn ước tự nhiên của $24$ gồm "$1; 3; 6; 12$" có một dữ liệu không hợp lí là $1$',
         'Sai. $1$ là ước của mọi số tự nhiên, nên cả dãy đều hợp lí.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
