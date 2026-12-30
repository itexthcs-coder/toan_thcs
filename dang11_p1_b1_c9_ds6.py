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


def bt_dang11_p1_b1_c9_ds6(self):
    mode = random.choice(['prime', 'mult', 'div'])
    if mode == 'prime':
        goods = random.sample([2, 3, 5, 7, 11, 13, 17, 19], 4)
        bad = random.choice([4, 9, 15, 21])
        title = 'Dãy các số nguyên tố nhỏ hơn $25$'
        reason = 'là hợp số (chia hết cho số khác ngoài $1$ và chính nó), không phải số nguyên tố'
    elif mode == 'mult':
        k = random.choice([3, 4, 5, 6])
        goods = [k * i for i in random.sample([2, 3, 4, 5, 6, 7], 4)]
        bad = k * random.choice([2, 3, 4]) + 1
        title = 'Dãy các bội của $%d$' % k
        reason = 'không chia hết cho $%d$ nên không phải là bội của $%d$' % (k, k)
    else:
        n_div, goods_pool, bad_pool = random.choice([
            (24, [1, 2, 3, 4, 6, 8, 12, 24], [5, 7, 9, 10]),
            (36, [1, 2, 3, 4, 6, 9, 12, 18, 36], [5, 7, 8, 10]),
            (30, [1, 2, 3, 5, 6, 10, 15, 30], [4, 7, 8, 9]),
        ])
        goods = random.sample(goods_pool, 4)
        bad = random.choice(bad_pool)
        title = 'Dãy các ước tự nhiên của $%d$' % n_div
        reason = 'không là ước của $%d$ (vì $%d$ không chia hết cho $%d$)' % (n_div, n_div, bad)
    items = goods + [bad]
    random.shuffle(items)
    seq_txt = '; '.join('$%d$' % v for v in items)
    noidungcauhoi = ('Cho dãy số liệu ghi lại "%s": %s. Hãy chỉ ra số liệu \\textbf{không hợp lí} trong dãy trên.' % (title, seq_txt))
    da = '$%d$' % bad
    ds = ['$%d$' % g for g in goods[:3]]
    loigiai = ('Vì dãy biểu thị "%s", mà $%d$ %s nên $%d$ là dữ liệu không hợp lí.' % (title, bad, reason, bad))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
