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


def bt_dang4_p1_b6_c8_hh6(self):
    kind = random.choice(['nhon', 'vuong', 'tu', 'bet'])
    v = random.choice(['O', 'A', 'B', 'M'])
    if kind == 'vuong':
        noidungcauhoi = ('Góc $\\widehat{%s}$ là góc vuông khi và chỉ khi:' % v)
        da = '$\\widehat{%s} = 90^\\circ$' % v
        ds = [
            '$0^\\circ < \\widehat{%s} < 90^\\circ$' % v,
            '$90^\\circ < \\widehat{%s} < 180^\\circ$' % v,
            '$\\widehat{%s} = 180^\\circ$' % v,
        ]
        loigiai = ('Theo định nghĩa, góc có số đo bằng $90^\\circ$ là góc vuông, tức là $\\widehat{%s} = 90^\\circ$.' % v)
    elif kind == 'bet':
        noidungcauhoi = ('Góc $\\widehat{%s}$ là góc bẹt khi có số đo bằng:' % v)
        da = '$180^\\circ$'
        ds = ['$90^\\circ$', '$45^\\circ$', '$120^\\circ$']
        loigiai = 'Theo định nghĩa, góc bẹt có số đo bằng $180^\\circ$.'
    elif kind == 'nhon':
        noidungcauhoi = ('Góc $\\widehat{%s}$ là góc nhọn khi thỏa mãn điều kiện nào sau đây?' % v)
        da = '$0^\\circ < \\widehat{%s} < 90^\\circ$' % v
        ds = [
            '$\\widehat{%s} = 90^\\circ$' % v,
            '$90^\\circ < \\widehat{%s} < 180^\\circ$' % v,
            '$0^\\circ < \\widehat{%s} \\le 90^\\circ$' % v,
        ]
        loigiai = ('Góc nhỏ hơn góc vuông (và lớn hơn góc không) là góc nhọn, tức là $0^\\circ < \\widehat{%s} < 90^\\circ$.' % v)
    else:
        noidungcauhoi = ('Góc $\\widehat{%s}$ là góc tù khi thỏa mãn điều kiện nào sau đây?' % v)
        da = '$90^\\circ < \\widehat{%s} < 180^\\circ$' % v
        ds = [
            '$0^\\circ < \\widehat{%s} < 90^\\circ$' % v,
            '$\\widehat{%s} = 90^\\circ$' % v,
            '$90^\\circ \\le \\widehat{%s} \\le 180^\\circ$' % v,
        ]
        loigiai = ('Góc lớn hơn góc vuông và nhỏ hơn góc bẹt là góc tù, tức là $90^\\circ < \\widehat{%s} < 180^\\circ$.' % v)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
