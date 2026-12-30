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
def bt_dang16_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N'], 3)
    pA, pM, pB = pts
    am = random.choice([12, 15, 18, 20])
    k = random.choice([2, 3])
    mb_diff = random.choice([3, 4, 5])
    mode = random.choice(['more', 'mult'])
    if mode == 'more':
        mb = am + mb_diff
        ans = am + mb
        desc = '$%s%s$ dài hơn $%s%s$ là $%d\\text{ cm}$' % (pM, pB, pA, pM, mb_diff)
        step = 'Vì $%s%s$ dài hơn $%s%s$ là $%d\\text{ cm}$ nên $%s%s = %d + %d = %d\\text{ (cm)}$.' % (pM, pB, pA, pM, mb_diff, pM, pB, am, mb_diff, mb)
    else:
        mb = k * am
        ans = am + mb
        desc = '$%s%s = %d \\cdot %s%s$' % (pM, pB, k, pA, pM)
        step = 'Ta có $%s%s = %d \\cdot %d = %d\\text{ (cm)}$.' % (pM, pB, k, am, mb)
    noidungcauhoi = ('Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Biết $%s%s = %d\\text{ cm}$ và %s. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu?' % (pM, pA, pB, pA, pM, am, desc, pA, pB))
    da = '$%d\\text{ cm}$' % ans
    ds = ['$%d\\text{ cm}$' % mb, '$%d\\text{ cm}$' % (ans - am // 2), '$%d\\text{ cm}$' % (ans + 2)]
    loigiai = ('%s\\\\\nVì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (step, pM, pA, pB, pA, pB, pA, pM, pM, pB, am, mb, ans))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
