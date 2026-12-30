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
def bt_dang5_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 2)
    pA, pB = pts
    conv_type = random.choice(['cm_to_mm', 'mm_to_cm', 'dm_to_cm', 'm_to_cm'])
    if conv_type == 'cm_to_mm':
        val_dec = Decimal(str(random.choice([12, 15, 23, 25, 34, 45, 58]))) / Decimal('10')
        ans_val = int((val_dec * Decimal('10')).to_integral_value())
        q_str = '$%s\\text{ cm}$' % _fmt_dec(val_dec)
        unit_target = 'mi-li-mét'
        da = '$%d\\text{ mm}$' % ans_val
        ds = ['$%s\\text{ mm}$' % _fmt_dec(val_dec), '$%d\\text{ mm}$' % (ans_val * 10), '$%s\\text{ mm}$' % _fmt_dec(val_dec / Decimal('10'))]
        loigiai = ('Vì $1\\text{ cm} = 10\\text{ mm}$ nên $%s\\text{ cm} = %s \\cdot 10 = %d\\text{ mm}$.' % (_fmt_dec(val_dec), _fmt_dec(val_dec), ans_val))
    elif conv_type == 'mm_to_cm':
        val_mm = random.choice([15, 23, 35, 42, 56, 65, 78])
        ans_dec = Decimal(str(val_mm)) / Decimal('10')
        q_str = '$%d\\text{ mm}$' % val_mm
        unit_target = 'xăng-ti-mét'
        da = '$%s\\text{ cm}$' % _fmt_dec(ans_dec)
        ds = ['$%d\\text{ cm}$' % val_mm, '$%d\\text{ cm}$' % (val_mm * 10), '$%s\\text{ cm}$' % _fmt_dec(ans_dec / Decimal('10'))]
        loigiai = ('Vì $1\\text{ cm} = 10\\text{ mm}$ nên $%d\\text{ mm} = %d : 10 = %s\\text{ cm}$.' % (val_mm, val_mm, _fmt_dec(ans_dec)))
    elif conv_type == 'dm_to_cm':
        val_dec = Decimal(str(random.choice([15, 24, 35, 42, 55, 68]))) / Decimal('10')
        ans_val = int((val_dec * Decimal('10')).to_integral_value())
        q_str = '$%s\\text{ dm}$' % _fmt_dec(val_dec)
        unit_target = 'xăng-ti-mét'
        da = '$%d\\text{ cm}$' % ans_val
        ds = ['$%s\\text{ cm}$' % _fmt_dec(val_dec), '$%d\\text{ cm}$' % (ans_val * 10), '$%s\\text{ cm}$' % _fmt_dec(val_dec / Decimal('10'))]
        loigiai = ('Vì $1\\text{ dm} = 10\\text{ cm}$ nên $%s\\text{ dm} = %s \\cdot 10 = %d\\text{ cm}$.' % (_fmt_dec(val_dec), _fmt_dec(val_dec), ans_val))
    else:
        val_dec = Decimal(str(random.choice([12, 15, 24, 25, 32, 35]))) / Decimal('10')
        ans_val = int((val_dec * Decimal('100')).to_integral_value())
        q_str = '$%s\\text{ m}$' % _fmt_dec(val_dec)
        unit_target = 'xăng-ti-mét'
        da = '$%d\\text{ cm}$' % ans_val
        ds = ['$%d\\text{ cm}$' % (ans_val // 10), '$%d\\text{ cm}$' % (ans_val * 10), '$%s\\text{ cm}$' % _fmt_dec(val_dec)]
        loigiai = ('Vì $1\\text{ m} = 100\\text{ cm}$ nên $%s\\text{ m} = %s \\cdot 100 = %d\\text{ cm}$.' % (_fmt_dec(val_dec), _fmt_dec(val_dec), ans_val))
    noidungcauhoi = ('Cho đoạn thẳng $%s%s$ có độ dài bằng %s. Đổi độ dài đoạn thẳng $%s%s$ sang đơn vị %s ta được kết quả là' % (pA, pB, q_str, pA, pB, unit_target))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
