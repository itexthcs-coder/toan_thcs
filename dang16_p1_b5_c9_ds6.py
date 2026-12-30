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

def bt_dang16_p1_b5_c9_ds6(self):
    pool = [2, 3, 4, 5, 6, 8, 9]
    seq = [random.choice(pool) for _ in range(12)]
    d = random.choice([2, 3])
    cnt = sum(1 for z in seq if z % d == 0)
    while cnt < 2 or cnt > 10:
        seq = [random.choice(pool) for _ in range(12)]
        cnt = sum(1 for z in seq if z % d == 0)
    da = '$%d$ lần' % cnt
    cands = [cnt + 1, cnt - 1, 12 - cnt, cnt + 2]
    ds_v = []
    for z in cands:
        if z != cnt and z not in ds_v and z >= 0:
            ds_v.append(z)
    ds = ['$%d$ lần' % z for z in ds_v[:3]]
    noidungcauhoi = 'Rút ngẫu nhiên một thẻ từ hộp (rồi trả lại thẻ vào hộp) liên tiếp $12$ lần, ghi lại được dãy số sau:\\\\\n$%s$.\\\\\nTrong $12$ lần rút đó, sự kiện ``Rút được thẻ ghi số chia hết cho $%d$\'\' xảy ra bao nhiêu lần?' % ('; '.join(str(x) for x in seq), d)
    hits = [z for z in seq if z % d == 0]
    loigiai = 'Các lần rút được số chia hết cho $%d$ là: $%s$, gồm $%d$ lần.' % (d, '; '.join(str(x) for x in hits), cnt)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
