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

def bt_dang17_p1_b5_c9_ds6(self):
    target = random.randint(1, 6)
    seq = [random.randint(1, 6) for _ in range(6)]
    n_hit = sum(1 for z in seq if z == target)
    while n_hit == 0 or n_hit == 6:
        seq = [random.randint(1, 6) for _ in range(6)]
        n_hit = sum(1 for z in seq if z == target)
    n_miss = 6 - n_hit
    pts = 10 * n_hit - 5 * n_miss
    da = '$%d$ điểm' % pts
    cands = [pts + 15, pts - 15, 10 * n_hit, pts + 10]
    ds_v = []
    for z in cands:
        if z != pts and z not in ds_v:
            ds_v.append(z)
    ds = ['$%d$ điểm' % z for z in ds_v[:3]]
    noidungcauhoi = 'Gieo một con xúc xắc cân đối $6$ lần liên tiếp với quy ước: mỗi lần xuất hiện mặt $%d$ chấm được cộng $10$ điểm, mỗi lần xuất hiện mặt khác bị trừ $5$ điểm. Kết quả $6$ lần gieo lần lượt là $%s$. Tổng số điểm thu được là bao nhiêu?' % (target, '; '.join(str(x) for x in seq))
    loigiai = 'Có $%d$ lần ra mặt $%d$ chấm và $%d$ lần ra mặt khác. Tổng điểm là $%d \\cdot 10 - %d \\cdot 5 = %d$ điểm.' % (n_hit, target, n_miss, n_hit, n_miss, pts)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
