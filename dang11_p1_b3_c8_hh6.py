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
def bt_dang11_p1_b3_c8_hh6(self):
    n = random.choice([4, 5, 6, 7, 8, 9])
    ans = int(sp.binomial(n, 2))
    mode = random.choice(['collinear', 'general'])
    if mode == 'collinear':
        noidungcauhoi = ('Trên đường thẳng $xy$ lấy $%d$ điểm phân biệt. Hỏi có tất cả bao nhiêu đoạn thẳng có hai đầu mút là hai trong $%d$ điểm đã cho?' % (n, n))
        extra = 'Dù các điểm thẳng hàng, hai đầu mút khác nhau luôn tạo ra các đoạn thẳng phân biệt.'
    else:
        noidungcauhoi = ('Cho $%d$ điểm phân biệt bất kì (trong đó không có ba điểm nào thẳng hàng). Hỏi vẽ được tất cả bao nhiêu đoạn thẳng đi qua hai điểm trong $%d$ điểm đã cho?' % (n, n))
        extra = 'Cứ $2$ điểm phân biệt tạo thành đúng $1$ đoạn thẳng.'
    da = '$%d$ đoạn thẳng' % ans
    ds = [
        '$%d$ đoạn thẳng' % n,
        '$%d$ đoạn thẳng' % (n * (n - 1)),
        '$%d$ đoạn thẳng' % (n + 1),
    ]
    loigiai = ('%s\\\\\nSố đoạn thẳng tạo thành từ $%d$ điểm phân biệt là: $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).' % (extra, n, n, n - 1, ans))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
