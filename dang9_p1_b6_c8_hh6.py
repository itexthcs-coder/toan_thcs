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


def bt_dang9_p1_b6_c8_hh6(self):
    g1, g2 = random.sample(['xOy', 'mAn', 'pIq', 'aOb'], 2)
    rel = random.choice(['lt', 'gt', 'eq'])
    if rel == 'eq':
        a = random.choice([35, 50, 75, 90, 115, 140])
        b = a
        da = '$\\widehat{%s} = \\widehat{%s}$' % (g1, g2)
        ds = [
            '$\\widehat{%s} > \\widehat{%s}$' % (g1, g2),
            '$\\widehat{%s} < \\widehat{%s}$' % (g1, g2),
            'Không so sánh được vì hai góc khác đỉnh',
        ]
        loigiai = ('Vì $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$ có số đo bằng nhau nên $\\widehat{%s} = \\widehat{%s}$.' % (g1, a, g2, b, g1, g2))
    elif rel == 'lt':
        a = random.choice([25, 40, 55, 70, 85])
        b = a + random.choice([15, 25, 40])
        da = '$\\widehat{%s} < \\widehat{%s}$' % (g1, g2)
        ds = [
            '$\\widehat{%s} > \\widehat{%s}$' % (g1, g2),
            '$\\widehat{%s} = \\widehat{%s}$' % (g1, g2),
            '$\\widehat{%s} \\ge \\widehat{%s}$' % (g1, g2),
        ]
        loigiai = ('Vì $%d^\\circ < %d^\\circ$ nên $\\widehat{%s} < \\widehat{%s}$.' % (a, b, g1, g2))
    else:
        b = random.choice([30, 45, 60, 80])
        a = b + random.choice([20, 35, 50])
        da = '$\\widehat{%s} > \\widehat{%s}$' % (g1, g2)
        ds = [
            '$\\widehat{%s} < \\widehat{%s}$' % (g1, g2),
            '$\\widehat{%s} = \\widehat{%s}$' % (g1, g2),
            '$\\widehat{%s} \\le \\widehat{%s}$' % (g1, g2),
        ]
        loigiai = ('Vì $%d^\\circ > %d^\\circ$ nên $\\widehat{%s} > \\widehat{%s}$.' % (a, b, g1, g2))
    noidungcauhoi = ('Cho $\\widehat{%s} = %d^\\circ$ và $\\widehat{%s} = %d^\\circ$. Kết luận nào sau đây đúng?' % (g1, a, g2, b))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
