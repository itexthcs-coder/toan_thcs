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


def bt_dang10_p1_b1_c9_ds6(self):
    mode = random.choice(['angle', 'percent'])
    if mode == 'angle':
        goods = sorted(random.sample([25, 45, 60, 90, 120, 145, 175, 180], 4))
        bad = random.choice([185, 195, 210, 240])
        items = goods + [bad]
        random.shuffle(items)
        seq_txt = '; '.join('$%d^\\circ$' % v for v in items)
        noidungcauhoi = ('Một bạn học sinh ghi lại số đo của năm góc khác nhau thu được dãy số liệu: %s. Số liệu nào sau đây là \\textbf{không hợp lí}?' % seq_txt)
        da = '$%d^\\circ$' % bad
        ds = ['$%d^\\circ$' % g for g in goods[:3]]
        loigiai = ('Theo kiến thức đã học, số đo của một góc không vượt quá $180^\\circ$. Do đó số liệu $%d^\\circ$ là không hợp lí.' % bad)
    else:
        goods = sorted(random.sample([12, 25, 40, 68, 85, 95], 4))
        bad = random.choice([105, 112, 125])
        items = goods + [bad]
        random.shuffle(items)
        seq_txt = '; '.join('$%d\\%%$' % v for v in items)
        noidungcauhoi = ('Bảng dữ liệu thống kê tỉ lệ phần trăm số phần tử thỏa mãn điều kiện $P$ của năm tập hợp con (không vượt quá $100\\%%$) cho kết quả: %s. Số liệu nào \\textbf{không hợp lí}?' % seq_txt)
        da = '$%d\\%%$' % bad
        ds = ['$%d\\%%$' % g for g in goods[:3]]
        loigiai = ('Tỉ lệ phần trăm của một bộ phận so với toàn thể không thể vượt quá $100\\%%$, nên $%d\\%%$ là dữ liệu không hợp lí.' % bad)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
