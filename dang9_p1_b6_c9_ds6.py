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
    assert len(unique_ds) == 3, 'Need 3 distinct distractors, got ' + str(unique_ds)
    opts = ['\\True ' + str(da), str(unique_ds[0]), str(unique_ds[1]), str(unique_ds[2])]
    random.shuffle(opts)
    dapan = '\\choice \n{' + opts[0] + '}\n{' + opts[1] + '}\n{' + opts[2] + '}\n{' + opts[3] + '}\n'
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang9_p1_b6_c9_ds6(self):
    n = random.choice([20, 30, 50, 100])
    mode = random.choice([0, 1])
    if mode == 0:
        ev = 'Số chấm xuất hiện lớn hơn $6$'
        k = 0
        ans_s = '$0$'
        ds = ['$1$', '$\\dfrac{1}{6}$', '$\\dfrac{1}{%d}$' % n]
        why = 'Trên con xúc xắc $6$ mặt chỉ có từ $1$ đến $6$ chấm nên sự kiện “%s” không bao giờ xảy ra ($0$ lần trong $%d$ lần).' % (ev, n)
    else:
        ev = 'Số chấm xuất hiện nhỏ hơn $7$'
        k = n
        ans_s = '$1$'
        ds = ['$0$', '$\\dfrac{5}{6}$', '$\\dfrac{%d}{%d}$' % (n - 1, n)]
        why = 'Mọi mặt của con xúc xắc đều có từ $1$ đến $6$ chấm (luôn nhỏ hơn $7$) nên sự kiện này xảy ra ở cả $%d$ lần gieo.' % n
    noidungcauhoi = 'Gieo một con xúc xắc cân đối $6$ mặt liên tiếp $%d$ lần. Xác suất thực nghiệm của sự kiện “%s” bằng bao nhiêu?' % (n, ev)
    loigiai = '%s\\\\\nDo đó xác suất thực nghiệm là $\\dfrac{%d}{%d} = %s$.' % (why, k, n, ans_s.strip('$'))
    return _p1_wrap(noidungcauhoi, ans_s, ds, loigiai)
