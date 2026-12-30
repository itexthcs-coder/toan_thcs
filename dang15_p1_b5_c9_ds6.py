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

def bt_dang15_p1_b5_c9_ds6(self):
    n_a = random.choice([2, 3])
    n_b = random.choice([3, 4])
    if n_a == n_b:
        n_b += 1
    set_a = random.sample(range(1, 8), n_a)
    set_b = random.sample(['A', 'B', 'C', 'D', 'E'], n_b)
    set_a.sort()
    set_b.sort()
    ans = n_a * n_b
    cands = [n_a + n_b, ans + 2, max(2, ans - 2), ans + 4]
    ds_v = []
    for z in cands:
        if z != ans and z not in ds_v:
            ds_v.append(z)
    da = '$%d$ cặp' % ans
    ds = ['$%d$ cặp' % z for z in ds_v[:3]]
    noidungcauhoi = 'Chọn ngẫu nhiên một số từ tập hợp $X = \\{%s\\}$ rồi chọn tiếp một chữ cái từ tập hợp $Y = \\{%s\\}$ để tạo thành một cặp $(\\text{số}; \\text{chữ cái})$. Có tất cả bao nhiêu cặp kết quả có thể tạo thành?' % ('; '.join(str(x) for x in set_a), '; '.join(set_b))
    loigiai = 'Với mỗi trong $%d$ cách chọn phần tử ở $X$, có $%d$ cách chọn phần tử ở $Y$. Tổng số cặp có thể là $%d \\cdot %d = %d$.' % (n_a, n_b, n_a, n_b, ans)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
