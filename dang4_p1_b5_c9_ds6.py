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

def bt_dang4_p1_b5_c9_ds6(self):
    distinct_vals = sorted(random.sample(range(1, 10), random.choice([3, 4])))
    counts = [random.randint(2, 5) for _ in distinct_vals]
    total_cards = sum(counts)
    desc_parts = ['%d thẻ ghi số $%d$' % (c, v) for c, v in zip(counts, distinct_vals)]
    n_dist = len(distinct_vals)
    noidungcauhoi = 'Trong một hộp kín có tổng cộng $%d$ tấm thẻ giống nhau gồm %s. Rút ngẫu nhiên một thẻ và quan sát số ghi trên thẻ đó. Có bao nhiêu kết quả có thể khác nhau về số ghi trên thẻ?' % (total_cards, ', '.join(desc_parts))
    da = '$%d$ kết quả' % n_dist
    cands = [total_cards, n_dist + 1, max(1, n_dist - 1), sum(distinct_vals)]
    ds_v = []
    for z in cands:
        if z != n_dist and z not in ds_v:
            ds_v.append(z)
    while len(ds_v) < 3:
        cand = total_cards + len(ds_v) + 1
        if cand != n_dist and cand not in ds_v:
            ds_v.append(cand)
    ds = ['$%d$ kết quả' % z for z in ds_v[:3]]
    loigiai = 'Dù có $%d$ tấm thẻ nhưng các số ghi trên thẻ chỉ gồm $%d$ giá trị phân biệt là $%s$, nên có $%d$ kết quả có thể.' % (total_cards, n_dist, '; '.join(str(v) for v in distinct_vals), n_dist)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
