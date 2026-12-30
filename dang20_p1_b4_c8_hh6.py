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
def bt_dang20_p1_b4_c8_hh6(self):
    pts = random.sample(['M', 'N', 'K', 'A', 'B', 'I'], 3)
    pM, pN, pK = pts
    a = random.choice([4, 5, 6, 7])
    b = random.choice([6, 8, 9, 10])
    while a == b:
        b += 2
    mn = a + b
    mk = Decimal(str(mn)) / Decimal('2')
    noidungcauhoi = ('Trên đường thẳng $xy$ lấy điểm $O$. Lấy điểm $%s$ thuộc tia $Ox$ sao cho $O%s = %d\\text{ cm}$ và điểm $%s$ thuộc tia $Oy$ sao cho $O%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Điểm $%s$ thuộc tia nào trong các tia sau?' % (pM, pM, a, pN, pN, b, pK, pM, pN, pK))
    if b > a:
        da = 'Tia $O%s$ (tức tia $Oy$)' % pN
        ds = ['Tia $O%s$ (tức tia $Ox$)' % pM, 'Tia đối của tia $O%s$' % pN, 'Cả hai tia $O%s$ và $O%s$' % (pM, pN)]
        loigiai = ('Ta có $%s%s = O%s + O%s = %d + %d = %d\\text{ cm}$, suy ra $%s%s = %s%s = %s\\text{ cm}$.\\\\\nVì $%s%s = %s\\text{ cm} < %d\\text{ cm} = O%s$ nên $%s$ nằm giữa $O$ và $%s$, tức là $%s$ thuộc tia $O%s$ (tia $Oy$).' % (pM, pN, pM, pN, a, b, mn, pK, pM, pK, pN, _fmt_dec(mk), pK, pN, _fmt_dec(mk), b, pN, pK, pN, pK, pN))
    else:
        da = 'Tia $O%s$ (tức tia $Ox$)' % pM
        ds = ['Tia $O%s$ (tức tia $Oy$)' % pN, 'Tia đối của tia $O%s$' % pM, 'Cả hai tia $O%s$ và $O%s$' % (pM, pN)]
        loigiai = ('Ta có $%s%s = O%s + O%s = %d + %d = %d\\text{ cm}$, suy ra $%s%s = %s%s = %s\\text{ cm}$.\\\\\nVì $%s%s = %s\\text{ cm} < %d\\text{ cm} = O%s$ nên $%s$ nằm giữa $O$ và $%s$, tức là $%s$ thuộc tia $O%s$ (tia $Ox$).' % (pM, pN, pM, pN, a, b, mn, pK, pM, pK, pN, _fmt_dec(mk), pK, pM, _fmt_dec(mk), a, pM, pK, pM, pK, pM))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
