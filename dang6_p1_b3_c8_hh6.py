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
def bt_dang6_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'M', 'N'], 4)
    pA, pB, pC, pD = pts
    a = random.choice([3, 4, 5, 6, 7])
    rel = random.choice(['lt', 'gt', 'eq'])
    if rel == 'lt':
        b = a + random.choice([2, 3, 4])
        da = '$%s%s < %s%s$' % (pA, pB, pC, pD)
        ds = [
            '$%s%s > %s%s$' % (pA, pB, pC, pD),
            '$%s%s = %s%s$' % (pA, pB, pC, pD),
            '$%s%s$ dài hơn $%s%s$' % (pA, pB, pC, pD),
        ]
        loigiai = ('Vì $%d < %d$ nên độ dài đoạn thẳng $%s%s$ nhỏ hơn độ dài đoạn thẳng $%s%s$, viết là $%s%s < %s%s$.' % (a, b, pA, pB, pC, pD, pA, pB, pC, pD))
    elif rel == 'gt':
        b = a - random.choice([1, 2])
        da = '$%s%s > %s%s$' % (pA, pB, pC, pD)
        ds = [
            '$%s%s < %s%s$' % (pA, pB, pC, pD),
            '$%s%s = %s%s$' % (pA, pB, pC, pD),
            'Đoạn thẳng $%s%s$ ngắn hơn đoạn thẳng $%s%s$' % (pA, pB, pC, pD),
        ]
        loigiai = ('Vì $%d > %d$ nên độ dài đoạn thẳng $%s%s$ lớn hơn độ dài đoạn thẳng $%s%s$, viết là $%s%s > %s%s$.' % (a, b, pA, pB, pC, pD, pA, pB, pC, pD))
    else:
        b = a
        da = '$%s%s = %s%s$' % (pA, pB, pC, pD)
        ds = [
            '$%s%s < %s%s$' % (pA, pB, pC, pD),
            '$%s%s > %s%s$' % (pA, pB, pC, pD),
            'Đoạn thẳng $%s%s$ ngắn hơn đoạn thẳng $%s%s$' % (pA, pB, pC, pD),
        ]
        loigiai = ('Vì hai đoạn thẳng $%s%s$ và $%s%s$ đều có độ dài bằng $%d\\text{ cm}$ nên $%s%s = %s%s$.' % (pA, pB, pC, pD, a, pA, pB, pC, pD))
    noidungcauhoi = ('Cho hai đoạn thẳng $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$. Khẳng định nào sau đây đúng?' % (pA, pB, a, pC, pD, b))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
